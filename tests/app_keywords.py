from pathlib import Path
import json
import subprocess
import time
import urllib.error
import urllib.request


class AppKeywords:
    def __init__(self):
        self.base_url = "http://localhost:8010"
        self.process = None

    def start_app(self):
        root = Path(__file__).resolve().parents[1]
        self.process = subprocess.Popen(
            ["python3", str(root / "app.py"), "8010"],
            cwd=str(root),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        self._wait_until_ready()

    def stop_app(self):
        if self.process:
            self.process.terminate()
            self.process.wait(timeout=5)

    def home_page_should_contain(self, text):
        body = self._request("/")
        if text not in body:
            raise AssertionError(f"Expected home page to contain: {text}")

    def create_task(self, title):
        return self._request(
            "/api/tasks",
            method="POST",
            payload={"title": title},
            expected_status=201,
        )

    def task_list_should_contain(self, title):
        data = self._request_json("/api/tasks")
        titles = [task["title"] for task in data["tasks"]]
        if title not in titles:
            raise AssertionError(f"Task not found: {title}")

    def summary_should_be(self, done, open):
        summary = self._request_json("/api/summary")
        if summary["done"] != int(done) or summary["open"] != int(open):
            raise AssertionError(f"Unexpected summary: {summary}")

    def _wait_until_ready(self):
        deadline = time.time() + 5
        while time.time() < deadline:
            try:
                self._request("/")
                return
            except Exception:
                time.sleep(0.1)
        raise RuntimeError("App did not start in time")

    def _request_json(self, path):
        return json.loads(self._request(path))

    def _request(self, path, method="GET", payload=None, expected_status=200):
        data = None
        headers = {}
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"

        request = urllib.request.Request(
            f"{self.base_url}{path}",
            data=data,
            headers=headers,
            method=method,
        )

        try:
            with urllib.request.urlopen(request, timeout=2) as response:
                status = response.status
                body = response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            status = error.code
            body = error.read().decode("utf-8")

        if status != expected_status:
            raise AssertionError(f"Expected {expected_status}, got {status}: {body}")
        return body


_KEYWORDS = AppKeywords()


def start_app():
    _KEYWORDS.start_app()


def stop_app():
    _KEYWORDS.stop_app()


def home_page_should_contain(text):
    _KEYWORDS.home_page_should_contain(text)


def create_task(title):
    return _KEYWORDS.create_task(title)


def task_list_should_contain(title):
    _KEYWORDS.task_list_should_contain(title)


def summary_should_be(done, open):
    _KEYWORDS.summary_should_be(done, open)
