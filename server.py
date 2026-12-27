import os
from flask import Flask, request, jsonify

app = Flask(name)

Адрес GitHub Pages — без последнего слеша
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

    return jsonify({
        "status": "success",
        "received": message
    })


if name == "main":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
