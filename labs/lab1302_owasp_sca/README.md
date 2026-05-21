# Лабораторная 13.2: OWASP, SCA и XSS

## Структура

```text
src/
├── app.js
├── public/
│   ├── main.js
│   └── styles.css
└── views/
    └── index.ejs
scripts/
└── security-check.sh
.github/workflows/security.yml
report/answers.md
```

## Запуск

```bash
npm install
npm start
```

## Проверка

```bash
npm audit
curl -I http://localhost:3000
curl "http://localhost:3000/api/comments?sort=created_at_desc"
curl "http://localhost:3000/api/search?q=' OR '1'='1"
```

