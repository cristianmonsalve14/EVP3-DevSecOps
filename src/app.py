import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request

DATABASE = Path(__file__).resolve().parent / "users.db"
app = Flask(__name__)


def init_db():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE)"
        )
        connection.execute("INSERT OR IGNORE INTO users (username) VALUES (?)", ("admin",))


def get_user_info(username):
    """Consulta segura: el valor de entrada se entrega como parámetro separado."""
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT id, username FROM users WHERE username = ?", (username,))
        return cursor.fetchall()


@app.route("/")
def index():
    return jsonify({"status": "ok", "service": "SecureDev Demo"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/user")
def user():
    username = request.args.get("username", "")
    users = get_user_info(username)
    return jsonify({"users": [{"id": row[0], "username": row[1]} for row in users]})


@app.route("/metrics")
def metrics():
    return (
        "# HELP securedev_app_up Indica si la aplicación está disponible.\n"
        "# TYPE securedev_app_up gauge\n"
        "securedev_app_up 1\n",
        200,
        {"Content-Type": "text/plain; version=0.0.4"},
    )


@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
    response.headers["Cross-Origin-Embedder-Policy"] = "require-corp"
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers.pop("Server", None)
    return response


@app.route("/robots.txt")
def robots():
    return "User-agent: *\nDisallow: /\n", 200, {"Content-Type": "text/plain"}


@app.route("/sitemap.xml")
def sitemap():
    return '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>', 200, {"Content-Type": "application/xml"}


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
