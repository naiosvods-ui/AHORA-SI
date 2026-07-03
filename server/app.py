import json
import requests
from flask import Flask, Response, request, send_from_directory, stream_with_context

app = Flask(__name__, static_folder="../frontend", static_url_path="")

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5-coder:1.5b"  # cambialo a "qwen2.5-coder:7b" si tenes mas nucleos

SYSTEM_PROMPT = (
    "Sos un asistente de IA especializado en programacion. "
    "Respondes en español, sos claro, das codigo completo y funcional, "
    "y explicas brevemente que hace el codigo cuando corresponde."
)


@app.route("/")
def index():
    return send_from_directory(app.static_folder, "chat.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    messages = data.get("messages", [])

    ollama_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages

    def generate():
        with requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": ollama_messages,
                "stream": True,
            },
            stream=True,
            timeout=300,
        ) as r:
            for line in r.iter_lines():
                if not line:
                    continue
                chunk = json.loads(line)
                content = chunk.get("message", {}).get("content", "")
                if content:
                    yield content
                if chunk.get("done"):
                    break

    return Response(stream_with_context(generate()), mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
