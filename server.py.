import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL")

@app.route("/")
def home():
    return "Birthday Surprise server is running!"

@app.route("/test")
def test():
    if not WEBHOOK_URL:
        return jsonify({"error": "Webhook not configured"}), 500

    response = requests.post(
        WEBHOOK_URL,
        json={"content": "🎂 Birthday Surprise: сервер подключён!"}
    )

    if response.status_code not in (200, 204):
        return jsonify({"error": "Discord error"}), 502

    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
