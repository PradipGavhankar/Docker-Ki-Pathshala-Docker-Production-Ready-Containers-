import json
import logging
import os
import signal
import sqlite3
import threading
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


DATABASE_FILE = Path(os.environ.get("DATA_DIR", "/data")) / "visits.sqlite3"
MESSAGE = os.environ.get("APP_MESSAGE", "Hello from Docker Ki Pathshala!")


def connect_database():
    connection = sqlite3.connect(DATABASE_FILE, timeout=5)
    connection.execute("PRAGMA busy_timeout = 5000")
    return connection


def initialize_database():
    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with closing(connect_database()) as connection, connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS visits "
            "(id INTEGER PRIMARY KEY CHECK (id = 1), count INTEGER NOT NULL)"
        )
        connection.execute(
            "INSERT OR IGNORE INTO visits (id, count) VALUES (1, 0)"
        )


def read_visits():
    with closing(connect_database()) as connection, connection:
        row = connection.execute("SELECT count FROM visits WHERE id = 1").fetchone()
        return row[0]


def increment_visits():
    with closing(connect_database()) as connection, connection:
        connection.execute("UPDATE visits SET count = count + 1 WHERE id = 1")
        row = connection.execute("SELECT count FROM visits WHERE id = 1").fetchone()
        return row[0]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        try:
            if path == "/healthz":
                with closing(connect_database()) as connection:
                    connection.execute("SELECT 1")
                self.respond(200, {"status": "ok"})
            elif path == "/api/visits":
                self.respond(200, {"visits": read_visits()})
            elif path == "/":
                self.respond(200, {"message": MESSAGE, "visits": increment_visits()})
            else:
                self.respond(404, {"error": "not found"})
        except sqlite3.Error:
            logging.exception("Request failed while accessing the counter database")
            self.respond(503, {"error": "storage unavailable"})

    def respond(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        status = args[1] if len(args) > 1 else "-"
        path = self.path.split("?", 1)[0]
        print(f"{self.address_string()} {self.command} {path} {status}", flush=True)


if __name__ == "__main__":
    initialize_database()
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)

    def request_shutdown(_signum, _frame):
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGTERM, request_shutdown)
    signal.signal(signal.SIGINT, request_shutdown)
    print("Serving on 0.0.0.0:8000", flush=True)
    try:
        server.serve_forever()
    finally:
        server.server_close()
