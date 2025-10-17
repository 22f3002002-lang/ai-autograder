import requests
import os
import json

url = "http://127.0.0.1:8000/generate"
payload = {
    "email":"you@example.com",
    "secret":"2d73737c3e3be7a9791669ad8b44c193",
    "task":"todo list",
    "round":1,
    "nonce":"abc123",
    "brief":"Build a simple todo list app",
    "evaluation_url":"http://example.com/notify"
}
r = requests.post(url, json=payload, timeout=30)
print(r.status_code)
try:
    print(r.json())
except Exception:
    print(r.text)
