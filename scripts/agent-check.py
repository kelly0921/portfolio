#!/usr/bin/env python3
"""Read-only Flask route checks; no dotenv loading or external HTTP calls."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
import ast
import os
import sys
from unittest.mock import patch


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sources = []

    def handle_starttag(self, tag, attributes):
        if tag == "img":
            source = dict(attributes).get("src")
            if source:
                self.sources.append(source)

root = Path(__file__).resolve().parents[1]
ast.parse((root / "app/__init__.py").read_text(encoding="utf-8"))
sys.dont_write_bytecode = True
sys.path.insert(0, str(root))
with patch.dict(os.environ, {"URL": "http://127.0.0.1:5000"}):
    with patch("dotenv.load_dotenv", return_value=False):
        from app import app, fellows
    app.config["TESTING"] = True
    client = app.test_client()
    routes = ["/", "/hobbies", "/map"] + ["/fellow/" + name for name in fellows]
    image_count = 0
    for route in routes:
        response = client.get(route)
        if response.status_code != 200 or b"<html" not in response.data.lower():
            raise SystemExit("FAIL: local page " + route)
        images = Images()
        images.feed(response.get_data(as_text=True))
        for source in images.sources:
            parsed = urlparse(source)
            if parsed.scheme or parsed.netloc:
                continue
            path = urljoin(route, source)
            image = client.get(path)
            if image.status_code != 200 or not image.content_type.startswith("image/"):
                raise SystemExit("FAIL: local image " + path + " on " + route)
            image_count += 1
    response = client.get("/static/styles/main.css")
    if response.status_code != 200 or response.data != (root / "app/static/styles/main.css").read_bytes():
        raise SystemExit("FAIL: local stylesheet")
print(f"PASS: Python syntax, {len(routes)} local HTML routes, {image_count} active local image references and stylesheet. No browser, external services or deployment tested.")
