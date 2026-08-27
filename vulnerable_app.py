from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)

# Hardcoded secret
SECRET_KEY = "MySecretPassword123"

# Debug mode enabled
app.config["DEBUG"] = True


def get_db_connection():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return """
    <h1>CodeAlpha Secure Coding Review</h1>
    <p>Vulnerable Flask application for security auditing.</p>

    <form action="/login" method="post">
        <input name="username" placeholder="Username">
        <input name="password" type="password" placeholder="Password">
        <button type="submit">Login</button>
    </form>
    """


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    conn = get_db_connection()

    # Vulnerable to SQL Injection
    query = f"""
        SELECT * FROM users
        WHERE username = '{username}'
        AND password = '{password}'
    """

    user = conn.execute(query).fetchone()
    conn.close()

    if user:
        return f"Welcome {user['username']}!"

    return "Invalid username or password"


@app.route("/search")
def search():
    query = request.args.get("q", "")

    # Unsafe HTML rendering
    return f"""
        <h2>Search Results</h2>
        <p>You searched for: {query}</p>
    """


@app.route("/run")
def run_command():
    command = request.args.get("command")

    # Unsafe command execution
    result = os.popen(command).read()

    return f"<pre>{result}</pre>"


@app.route("/error")
def error():
    # Intentional error for demonstrating debug information exposure
    value = 10 / 0
    return str(value)


if __name__ == "__main__":
    app.run(debug=True)