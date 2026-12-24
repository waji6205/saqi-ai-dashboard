
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from io import BytesIO
import os
import requests

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "WAJI AI Backend is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message is required"}), 400

    return jsonify({
        "reply": "WAJI AI received your message: " + message
    })

@app.route("/voice", methods=["POST"])
def voice():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "").strip()
    voice_name = data.get("voice", "af_heart")

    if not text:
        return jsonify({"error": "Text is required"}), 400

    if len(text) > 5000:
        return jsonify({"error": "Please keep text under 5000 characters"}), 400

    token = os.environ.get("HF_TOKEN")

    if not token:
        return jsonify({"error": "HF_TOKEN is not configured"}), 500

    try:
        response = requests.post(
            "https://router.huggingface.co/v1/audio/speech",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "model": "hexgrad/Kokoro-82M",
                "voice": voice_name,
                "input": text
            },
            timeout=120
        )

        if response.status_code != 200:
            return jsonify({
                "error": "Voice generation failed",
                "details": response.text[:500]
            }), 502

        return send_file(
            BytesIO(response.content),
            mimetype="audio/mpeg",
            as_attachment=True,
            download_name="waji-ai-voice.mp3"
        )

    except requests.RequestException as e:
        return jsonify({"error": str(e)}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
