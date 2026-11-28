"""
Defensive Flask/SQLite patterns for learning.
This is a reference example, not a complete production application.
"""
import os
import sqlite3
from flask import Flask, request, render_template_string, abort
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("APP_SECRET_KEY")
if not app.config["SECRET_KEY"]:
    raise RuntimeError("Set APP_SECRET_KEY in the environment before starting.")

DB_PATH = os.environ.get("APP_DB_PATH", "secure_demo.db")

def get_db():
    return sqlite3.connect(DB_PATH)

def authenticate(username: str, password: str):
    # Parameterized query: request values are data, not SQL syntax.
    with get_db() as con:
        row = con.execute(
            "SELECT username, password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()
    if row and check_password_hash(row[1], password):
        return row[0]
    return None

def add_comment(comment: str):
    # Parameterized INSERT prevents SQL syntax injection.
    with get_db() as con:
        con.execute("INSERT INTO comments (text) VALUES (?)", (comment,))

@app.get("/search")
def search():
    query = request.args.get("q", "")
    # Jinja auto-escapes variables in an HTML template.
    return render_template_string("<h2>Search results for: {{ query }}</h2>", query=query)

@app.get("/comments")
def comments():
    with get_db() as con:
        rows = con.execute("SELECT text FROM comments ORDER BY rowid DESC").fetchall()
    return render_template_string(
        "<h2>Comments</h2>{% for row in rows %}<p>{{ row[0] }}</p>{% endfor %}",
        rows=rows
    )

@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'"
    return response

if __name__ == "__main__":
    # Debug is deliberately off. Use a production WSGI server for deployment.
    app.run(host="127.0.0.1", port=5001, debug=False)
