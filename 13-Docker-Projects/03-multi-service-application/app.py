import json
import logging
import os
import signal
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import psycopg


def connect_database():
    password_file = Path(os.environ["DB_PASSWORD_FILE"])
    return psycopg.connect(
        host=os.environ.get("DB_HOST", "db"),
        dbname=os.environ.get("DB_NAME", "pathshala"),
        user=os.environ.get("DB_USER", "pathshala"),
        password=password_file.read_text(encoding="utf-8").strip(),
        connect_timeout=3,
    )


def apply_migrations():
    with connect_database() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS request_counter (
                id SMALLINT PRIMARY KEY CHECK (id = 1),
                visits BIGINT NOT NULL CHECK (visits >= 0)
            )
            """
        )
        connection.execute(
            """
            INSERT INTO request_counter (id, visits)
            VALUES (1, 0)
            ON CONFLICT (id) DO NOTHING
            """
        )


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        try:
            if path == "/healthz":
                with connect_database() as connection:
                    connection.execute("SELECT 1")
                self.respond(200, {"status": "ok"})
            elif path == "/api/visits":
                with connect_database() as connection:
                    row = connection.execute(
                        "SELECT visits FROM request_counter WHERE id = 1"
                    ).fetchone()
                self.respond(200, {"visits": row[0]})
            elif path == "/":
                with connect_database() as connection:
                    row = connection.execute(
                        """
                        UPDATE request_counter
                        SET visits = visits + 1
                        WHERE id = 1
                        RETURNING visits
                        """
                    ).fetchone()
                self.respond(200, {"message": "Pathshala multi-service API", "visits": row[0]})
            else:
                self.respond(404, {"error": "not found"})
        except psycopg.Error:
            logging.exception("Request failed while accessing PostgreSQL")
            self.respond(503, {"error": "database unavailable"})

    def respond(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, _format_string, *args):
        status = args[1] if len(args) > 1 else "-"
        path = self.path.split("?", 1)[0]
        print(f"{self.address_string()} {self.command} {path} {status}", flush=True)


def serve():
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)

    def request_shutdown(_signum, _frame):
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGTERM, request_shutdown)
    signal.signal(signal.SIGINT, request_shutdown)
    try:
        server.serve_forever()
    finally:
        server.server_close()


if __name__ == "__main__":
    if sys.argv[1:] == ["migrate"]:
        apply_migrations()
    elif not sys.argv[1:]:
        serve()
    else:
        raise SystemExit("usage: python -m app [migrate]")
