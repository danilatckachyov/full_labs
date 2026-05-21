const express = require('express');
const sqlite3 = require('sqlite3').verbose();
const axios = require('axios');
const helmet = require('helmet');
const path = require('path');
const dns = require('dns').promises;
require('dotenv').config();

const app = express();
const port = Number(process.env.PORT || 3000);
const dbPath = path.join(__dirname, 'comments.db');
const allowedSort = {
  created_at_desc: 'created_at DESC',
  created_at_asc: 'created_at ASC',
  username_asc: 'username ASC',
  username_desc: 'username DESC'
};
const allowedExternalHosts = new Set(['jsonplaceholder.typicode.com', 'api.example.com']);

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));
app.use(express.urlencoded({ extended: true, limit: '10kb' }));
app.use(express.json({ limit: '10kb' }));
app.use('/static', express.static(path.join(__dirname, 'public')));
app.use(
  helmet({
    contentSecurityPolicy: {
      directives: {
        defaultSrc: ["'self'"],
        scriptSrc: ["'self'"],
        styleSrc: ["'self'"],
        objectSrc: ["'none'"],
        baseUri: ["'self'"]
      }
    }
  })
);

const db = new sqlite3.Database(dbPath);

db.serialize(() => {
  db.run(`CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    comment TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
  )`);

  db.run(`INSERT OR IGNORE INTO comments (id, username, comment) VALUES
    (1, 'admin', 'Добро пожаловать на сайт!'),
    (2, 'user1', 'Отличный ресурс'),
    (3, 'user2', 'Очень полезная информация')`);
});

function sanitizeText(input) {
  return String(input || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#x27;')
    .slice(0, 500);
}

function queryAll(sql, params = []) {
  return new Promise((resolve, reject) => {
    db.all(sql, params, (error, rows) => {
      if (error) reject(error);
      else resolve(rows);
    });
  });
}

function runSql(sql, params = []) {
  return new Promise((resolve, reject) => {
    db.run(sql, params, function onRun(error) {
      if (error) reject(error);
      else resolve(this);
    });
  });
}

function isPrivateAddress(address) {
  return (
    address === '127.0.0.1' ||
    address === '::1' ||
    address.startsWith('10.') ||
    address.startsWith('192.168.') ||
    /^172\.(1[6-9]|2\d|3[0-1])\./.test(address) ||
    address.startsWith('169.254.')
  );
}

async function validateExternalUrl(rawUrl) {
  const parsed = new URL(rawUrl);
  if (parsed.protocol !== 'https:') {
    throw new Error('Only HTTPS URLs are allowed');
  }
  if (!allowedExternalHosts.has(parsed.hostname)) {
    throw new Error('Host is not allowed');
  }

  const addresses = await dns.lookup(parsed.hostname, { all: true });
  if (addresses.some((record) => isPrivateAddress(record.address))) {
    throw new Error('Private IP ranges are blocked');
  }
  return parsed.toString();
}

app.get('/', async (req, res) => {
  try {
    const comments = await queryAll('SELECT * FROM comments ORDER BY created_at DESC');
    res.render('index', { comments, error: null });
  } catch (error) {
    res.status(500).render('index', { comments: [], error: 'Database error' });
  }
});

app.post('/comment', async (req, res) => {
  const username = sanitizeText(req.body.username || 'Anonymous');
  const comment = sanitizeText(req.body.comment);
  if (!comment) {
    return res.status(400).send('Comment is required');
  }

  try {
    await runSql('INSERT INTO comments (username, comment) VALUES (?, ?)', [username, comment]);
    return res.redirect('/');
  } catch (error) {
    return res.status(500).send('Error saving comment');
  }
});

app.get('/api/comments', async (req, res) => {
  const sortKey = req.query.sort || 'created_at_desc';
  const sortClause = allowedSort[sortKey];
  if (!sortClause) {
    return res.status(400).json({ error: 'Invalid sort parameter' });
  }

  try {
    const comments = await queryAll(`SELECT * FROM comments ORDER BY ${sortClause}`);
    return res.json(comments);
  } catch (error) {
    return res.status(500).json({ error: 'Database error' });
  }
});

app.get('/api/search', async (req, res) => {
  const search = String(req.query.q || '').slice(0, 100);
  try {
    const comments = await queryAll(
      'SELECT * FROM comments WHERE comment LIKE ? OR username LIKE ?',
      [`%${search}%`, `%${search}%`]
    );
    return res.json(comments);
  } catch (error) {
    return res.status(500).json({ error: 'Database error' });
  }
});

app.get('/api/config', (req, res) => {
  res.json({
    environment: process.env.NODE_ENV || 'development',
    debug: false,
    apiConfigured: Boolean(process.env.EXTERNAL_API_KEY)
  });
});

app.get('/api/external', async (req, res) => {
  const url = req.query.url || 'https://jsonplaceholder.typicode.com/todos/1';
  try {
    const safeUrl = await validateExternalUrl(url);
    const response = await axios.get(safeUrl, { timeout: 3000, maxRedirects: 0 });
    return res.json(response.data);
  } catch (error) {
    return res.status(400).json({ error: error.message || 'External request failed' });
  }
});

if (require.main === module) {
  app.listen(port, () => {
    console.log(`App listening at http://localhost:${port}`);
  });
}

module.exports = app;

