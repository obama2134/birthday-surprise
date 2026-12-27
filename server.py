import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

ALLOWED_ORIGIN = "https://obama2134.github.io/"


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = ALLOWED_ORIGIN
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    return response


@app.route("/")
def home():
    return "Birthday Surprise server is running!"


@app.route("/test-message", methods=["POST", "OPTIONS"])
def test_message():
    if request.method == "OPTIONS":
        return "", 204

    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()[:300]

    if not message:
        return jsonify({"error": "Empty message"}), 400

    webhook = os.environ.get("DISCORD_WEBHOOK_URL")

    if not webhook:
        return jsonify({"error": "Webhook is not configured"}), 500

    try:
        result = requests.post(
            webhook,
            json={"content": message},
            timeout=10
        )
        result.raise_for_status()

        return jsonify({"status": "sent"})

    except requests.RequestException:
        return jsonify({"error": "Discord delivery failed"}), 502


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
