from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from pathlib import Path

from config import Config
from services.knowledge import load_knowledge
from services.llm import build_system_prompt, chat_completion

load_dotenv()

app = Flask(__name__)

cors_origins = Config.ALLOWED_ORIGINS if Config.ALLOWED_ORIGINS else "*"
CORS(app, resources={r"/api/*": {"origins": cors_origins}})

# project root is one level above /backend
PROJECT_ROOT = Path(__file__).resolve().parent.parent

@app.get("/api/health")
def health():
    return jsonify({"ok": True})

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    messages = data.get("messages", [])

    if not isinstance(messages, list) or len(messages) == 0:
        return jsonify({"error": "messages must be a non-empty list"}), 400

    # Clamp message count for safety
    messages = messages[-Config.MAX_MESSAGES:]

    if not Config.OPENAI_API_KEY or Config.OPENAI_API_KEY == "your_key_here":
        return jsonify({
            "reply": "Backend is running, but OPENAI_API_KEY isn’t set yet. Set it in backend/.env (local) or your host environment."
        })

    knowledge = load_knowledge(PROJECT_ROOT, Config.MAX_KNOWLEDGE_CHARS)
    system_prompt = build_system_prompt(knowledge["combined_context"])

    try:
        reply = chat_completion(
            api_key=Config.OPENAI_API_KEY,
            base_url=Config.OPENAI_BASE_URL,
            model=Config.OPENAI_MODEL,
            system_prompt=system_prompt,
            messages=messages
        )
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": "LLM request failed", "detail": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=True)
