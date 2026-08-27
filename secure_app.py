import os
import sqlite3
import getpass
from flask import Flask, request, jsonify

app = Flask(__name__)

# --------------------------------------------------
# Secure Configuration
# --------------------------------------------------

# Load the secret from an environment variable.
# The fallback value is only for local development.
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "development-only-key"
)

DATABASE = "users.db"


# --------------------------------------------------
# Database Connection
# --------------------------------------------------

def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# --------------------------------------------------
# Home Route
# --------------------------------------------------

@app.route("/")
def home():
    return jsonify({
        "message": "Secure Coding Review Application",
        "status": "Security controls enabled"
    })


# --------------------------------------------------
# Secure Login
# --------------------------------------------------

@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # Secure: parameterized SQL query
    query = """
        SELECT * FROM users
        WHERE username = ?
        AND password = ?
    """

    connection = get_db_connection()

    try:
        user = connection.execute(
            query,
            (username, password)
        ).fetchone()
    finally:
        connection.close()

    if user:
        return jsonify({
            "message": "Login successful"
        })

    return jsonify({
        "message": "Invalid username or password"
    }), 401


# --------------------------------------------------
# Secure System Information
# --------------------------------------------------

@app.route("/system-info")
def system_info():

    # Secure: use Python API instead of executing
    # an operating-system command.
    try:
        username = getpass.getuser()

        return jsonify({
            "system_user": username
        })

    except Exception:
        return jsonify({
            "error": "Unable to retrieve system information"
        }), 500


# --------------------------------------------------
# Application Entry Point
# --------------------------------------------------

if __name__ == "__main__":

    # Secure: debug mode disabled
    app.run(debug=False)