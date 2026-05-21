from flask import Flask, jsonify, request
import sqlite3
import subprocess


app = Flask(__name__)
API_SECRET = "PLACEHOLDER_HARDCODED_SECRET_DO_NOT_USE"


@app.route("/user")
def get_user():
    user_id = request.args.get("id")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return jsonify(user)


@app.route("/search")
def search_users():
    username = request.args.get("username", "")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username LIKE '%{username}%'"
    cursor.execute(query)
    users = cursor.fetchall()
    conn.close()
    return jsonify(users)


@app.route("/api/data")
def get_data():
    return jsonify({"api_key": API_SECRET})


@app.route("/execute")
def execute_command():
    cmd = request.args.get("cmd", 'echo "Hello"')
    result = subprocess.check_output(cmd, shell=True)
    return jsonify({"output": result.decode()})
