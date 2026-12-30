#!/usr/bin/env python3
"""Read-only Flask route checks; no dotenv loading or external HTTP calls."""
from pathlib import Path
import ast
import os
import sys
from unittest.mock import patch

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
    for route in routes:
        response = client.get(route)
        if response.status_code != 200 or b"<html" not in response.data.lower():
            raise SystemExit("FAIL: local page " + route)
    response = client.get("/static/styles/main.css")
    if response.status_code != 200 or response.data != (root / "app/static/styles/main.css").read_bytes():
        raise SystemExit("FAIL: local stylesheet")
print(f"PASS: Python syntax, {len(routes)} local HTML routes and stylesheet. No browser, images, external services or deployment tested.")
