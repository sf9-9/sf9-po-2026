# Сервер «Анализатор текста» — с проверками на стороне сервера.
# Запуск: из папки sf9_server выполнить python server.py
# Затем открыть http://localhost:8001
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from pathlib import Path
from collections import Counter
import json
import re
import math

PORT = 8001
STATIC_DIR = Path(__file__).parent / "static"

ALLOWED_OPS = ("stats", "top", "unique")
MAX_TEXT_LEN = 100000
MAX_TOP_N = 50


def analyze(text, op, n):
    words = re.findall(r"\b\w+\b", text.lower())
    if op == "stats":
        sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
        return {
            "words": len(words),
            "unique": len(set(words)),
            "sentences": len(sentences),
        }
    if op == "unique":
        return {"unique": len(set(words))}
    if op == "top":
        return {"top": Counter(words).most_common(n)}
    raise ValueError("unknown op")


def validate(text_raw, op, n_raw):
    if text_raw is None or text_raw.strip() == "":
        return None, None, "Параметр text обязателен и не должен быть пустым"
    if len(text_raw) > MAX_TEXT_LEN:
        return None, None, f"Текст слишком длинный: максимум {MAX_TEXT_LEN} символов"
    if op not in ALLOWED_OPS:
        return None, None, "Неизвестная операция: допустимы stats, top, unique"
    try:
        n = int(n_raw) if n_raw not in (None, "") else 5
    except ValueError:
        return None, None, "Параметр n должен быть целым числом"
    if not math.isfinite(n):
        return None, None, "Параметр n должен быть конечным числом"
    if n < 1 or n > MAX_TOP_N:
        return None, None, f"Параметр n должен быть от 1 до {MAX_TOP_N}"
    return text_raw, n, None


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self):
        if self.path.startswith("/api/analyze"):
            self.handle_analyze()
        else:
            super().do_GET()

    def handle_analyze(self):
        query = parse_qs(urlparse(self.path).query)
        text_raw = query.get("text", [None])[0]
        op = query.get("op", [""])[0]
        n_raw = query.get("n", [None])[0]
        text, n, error = validate(text_raw, op, n_raw)
        if error is not None:
            self.send_json({"error": error}, status=400)
            return
        self.send_json({"result": analyze(text, op, n)})

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("Запрос:", self.path)


if __name__ == "__main__":
    print("Сервер запущен: http://localhost:" + str(PORT))
    print("Остановка: Ctrl+C")
    HTTPServer(("localhost", PORT), Handler).serve_forever()