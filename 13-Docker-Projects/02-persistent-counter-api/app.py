import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock


DATA_FILE = Path(os.environ.get("DATA_DIR", "/data")) / "visits.txt"
MESSAGE = os.environ.get("APP_MESSAGE", "Hello from Docker Ki Pathshala!")
counter_lock = Lock()


def read_visits():
    with counter_lock:
        return int(DATA_FILE.read_text().strip()) if DATA_FILE.exists() else 0


def increment_visits():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with counter_lock:
        visits = int(DATA_FILE.read_text().strip()) if DATA_FILE.exists() else 0
        visits += 1
        DATA_FILE.write_text(f"{visits}\n")
        return visits


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self.respond(200, {"status": "ok"})
            return

        if self.path == "/api/visits":
            visits = read_visits()
            self.respond(200, {"visits": visits})
            return

        if self.path == "/":
            visits = increment_visits()
            self.respond(200, {"message": MESSAGE, "visits": visits})
            return

        self.respond(404, {"error": "not found"})

    def respond(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        print("%s - %s" % (self.address_string(), format_string % args), flush=True)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
    print("Serving on 0.0.0.0:8000", flush=True)
    server.serve_forever()
