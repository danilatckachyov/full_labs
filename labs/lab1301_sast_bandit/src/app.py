import os
import shlex
import sqlite3
import subprocess
from pathlib import Path

from flask import Flask, jsonify, render_template_string, request


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "users.db"
ALLOWED_COMMANDS = {"echo", "whoami"}

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <title>User Management</title>
</head>
<body>
    <h1>User Management System</h1>
    <form action="/user" method="GET">
        <label>User ID:</label>
        <input type="text" name="id">
        <button type="submit">Get User</button>
    </form>
    <form action="/search" method="GET">
        <label>Search by username:</label>
        <input type="text" name="username">
        <button type="submit">Search</button>
    </form>
    <div id="result">{{ content }}</div>
</body>
</html>
"""


def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def init_db() -> None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                email TEXT NOT NULL,
                password TEXT NOT NULL
            )
            """
        )
        cursor.execute(
            """
            INSERT OR IGNORE INTO users (id, username, email, password)
            VALUES (?, ?, ?, ?)
            """,
            (1, "admin", "admin@example.com", "admin123"),
        )
        cursor.execute(
            """
            INSERT OR IGNORE INTO users (id, username, email, password)
            VALUES (?, ?, ?, ?)
            """,
            (2, "user", "user@example.com", "user123"),
        )


def require_api_key() -> str:
    api_key = os.environ.get("API_KEY")
    if not api_key:
        raise RuntimeError("API_KEY environment variable is not set")
    return api_key


@app.route("/")
def index():
    return render_template_string(
        HTML_TEMPLATE,
        content="Введите ID пользователя или строку поиска.",
    )


@app.route("/user")
def get_user():
    user_id = request.args.get("id", "").strip()
    if not user_id.isdigit():
        return jsonify({"error": "id must be a positive integer"}), 400

    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, email FROM users WHERE id = ?",
            (int(user_id),),
        )
        user = cursor.fetchone()

    if user:
        return jsonify({"id": user[0], "username": user[1], "email": user[2]})
    return jsonify({"error": "User not found"}), 404


@app.route("/search")
def search_users():
    username = request.args.get("username", "").strip()
    if len(username) > 64:
        return jsonify({"error": "username filter is too long"}), 400

    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, email FROM users WHERE username LIKE ?",
            (f"%{username}%",),
        )
        users = cursor.fetchall()

    return jsonify(
        [{"id": user[0], "username": user[1], "email": user[2]} for user in users]
    )


@app.route("/api/data")
def get_data():
    require_api_key()
    return jsonify({"configured": True, "message": "Secret is stored in environment"})


@app.route("/execute")
def execute_command():
    raw_command = request.args.get("cmd", "echo Hello")
    try:
        args = shlex.split(raw_command)
    except ValueError:
        return jsonify({"error": "invalid command"}), 400

    if not args or args[0] not in ALLOWED_COMMANDS:
        return jsonify({"error": "command is not allowed"}), 403

    # Команда проходит allow-list, запускается без shell и ограничена таймаутом.
    completed = subprocess.run(  # nosec B603
        args,
        check=True,
        capture_output=True,
        text=True,
        timeout=3,
    )
    return jsonify({"output": completed.stdout.strip()})


if __name__ == "__main__":
    require_api_key()
    init_db()
    app.run(debug=False, host="127.0.0.1", port=5000)
