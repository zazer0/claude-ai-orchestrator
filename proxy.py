#!/usr/bin/env python3
"""
A minimal proxy that forwards OpenAI-style chat requests
to Anthropic's Messages API.

Requires:
    pip install requests
"""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

import requests

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"


class AnthropicProxy(BaseHTTPRequestHandler):
    def _send(self, status: int, body: bytes, headers=None):
        self.send_response(status)
        headers = headers or {}
        for k, v in headers.items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/v1/chat/completions":
            self._send(404, b"Not Found")
            return

        length = int(self.headers.get("content-length", "0"))
        payload = json.loads(self.rfile.read(length) or b"{}")

        resp = requests.post(
            ANTHROPIC_URL,
            headers={
                "x-api-key": ANTHROPIC_API_KEY,
                "anthropic-version": "2023-06-01",
            },
            json=payload,
            timeout=30,
        )

        self._send(
            resp.status_code,
            resp.content,
            {"Content-Type": resp.headers.get("content-type", "application/json")},
        )


if __name__ == "__main__":
    if not ANTHROPIC_API_KEY:
        raise RuntimeError("Missing ANTHROPIC_API_KEY environment variable.")

    host, port = "0.0.0.0", 8000
    print(f"Proxy listening on http://{host}:{port}")
    HTTPServer((host, port), AnthropicProxy).serve_forever()
