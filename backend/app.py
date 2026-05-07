import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

# ✅ Read API key from environment
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY not set")

client = genai.Client(api_key=API_KEY)

app = Flask(__name__)
CORS(app)

MODEL = "models/gemini-2.5-flash"

@app.route("/chat", methods=["POST"])
def chat():
    user_text = request.json.get("text")

    response = client.models.generate_content(
        model=MODEL,
        contents=user_text
    )

    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(debug=True)
