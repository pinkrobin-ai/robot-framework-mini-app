from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
from urllib.parse import urlparse


ROOT = Path(__file__).parent
PUBLIC_DIR = ROOT / "public"
TASKS = [
    {"id": 1, "title": "Robot Framework testlerini calistir", "done": False},
    {"id": 2, "title": "Kahve molasini unutma", "done": True},
]
NEXT_ID = 3


class AppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PUBLIC_DIR), **kwargs)

    def do_GET(self):
        if self.path == "/api/tasks":
            self.send_json({"tasks": TASKS})
            return

        if self.path == "/api/summary":
            total = len(TASKS)
            done = sum(1 for task in TASKS if task["done"])
            self.send_json({"total": total, "done": done, "open": total - done})
            return

        super().do_GET()

    def do_POST(self):
        if self.path != "/api/tasks":
            self.send_error(404, "Not found")
            return

        payload = self.read_json()
        title = str(payload.get("title", "")).strip()
        if not title:
            self.send_json({"error": "title is required"}, status=400)
            return

        global NEXT_ID
        task = {"id": NEXT_ID, "title": title, "done": False}
        NEXT_ID += 1
        TASKS.append(task)
        self.send_json(task, status=201)

    def do_PATCH(self):
        path = urlparse(self.path).path
        parts = path.strip("/").split("/")
        if len(parts) != 3 or parts[:2] != ["api", "tasks"]:
            self.send_error(404, "Not found")
            return

        task_id = int(parts[2])
        payload = self.read_json()
        for task in TASKS:
            if task["id"] == task_id:
                task["done"] = bool(payload.get("done", task["done"]))
                self.send_json(task)
                return

        self.send_json({"error": "task not found"}, status=404)

    def read_json(self):
        content_length = int(self.headers.get("Content-Length", "0"))
        if content_length == 0:
            return {}
        raw = self.rfile.read(content_length).decode("utf-8")
        return json.loads(raw)

    def send_json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run(port=8000):
    server = ThreadingHTTPServer(("localhost", port), AppHandler)
    print(f"Odak Listesi calisiyor: http://localhost:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    run(port)
