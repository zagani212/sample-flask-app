import os

from flask import Flask
import psycopg2

app = Flask(__name__)


def db_connected():
    host = os.getenv("DB_HOST")
    if not host:
        return False

    try:
        conn = psycopg2.connect(
            host=host,
            port=int(os.getenv("DB_PORT", "5432")),
            dbname=os.getenv("DB_NAME", "postgres"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", ""),
            connect_timeout=3,
        )
        conn.close()
        return True
    except Exception:
        return False


@app.get("/")
def hello():
    connected = "yes" if db_connected() else "no"
    return f"Hello from App Service. DB connected: {connected}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8000)))