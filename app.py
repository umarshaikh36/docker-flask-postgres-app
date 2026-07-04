from flask import Flask, jsonify
import socket
import os
import time
import psycopg2

app = Flask(__name__)

# Read DB connection details from environment variables (set in docker-compose.yml)
# This is the standard real-world pattern: never hardcode credentials in code.
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_NAME = os.environ.get("DB_NAME", "mydb")
DB_USER = os.environ.get("DB_USER", "postgres")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "password")


def get_connection():
    # Retry loop: Postgres container might take a few seconds to be ready
    # when both containers start at the same time.
    for attempt in range(10):
        try:
            conn = psycopg2.connect(
                host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD
            )
            return conn
        except psycopg2.OperationalError:
            print(f"DB not ready yet, retrying... (attempt {attempt + 1})")
            time.sleep(2)
    raise Exception("Could not connect to database after multiple attempts")


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS visits (
            id SERIAL PRIMARY KEY,
            visited_at TIMESTAMP DEFAULT NOW()
        )
    """)
    conn.commit()
    cur.close()
    conn.close()


@app.route("/")
def home():
    # Log a visit to the database, then return the total count
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO visits (visited_at) VALUES (NOW())")
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM visits")
    total_visits = cur.fetchone()[0]
    cur.close()
    conn.close()

    return jsonify({
        "message": "Hello from Flask + Postgres running in Docker!",
        "hostname": socket.gethostname(),
        "total_visits": total_visits
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
