from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "SAQI AI Backend is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = data.get("message", "")

    if not message.strip():
        return jsonify({"error": "Message is required"}), 400

    token = os.environ.get("HF_TOKEN")

    if not token:
        return jsonify({"error": "AI token is not configured"}), 500

    return jsonify({
        "reply": "SAQI AI received your message: " + message
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
