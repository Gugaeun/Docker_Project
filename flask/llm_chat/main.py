# Ollama 채팅 중계 서버
#   브라우저 -> Flask(/api/chat) -> Ollama(GPU PC:11434)
# 브라우저는 같은 서버의 /api/chat 만 호출하므로 CORS 문제가 없다.
from flask import Flask, request, jsonify, Response, stream_with_context, render_template
import requests, os

# Ollama 가 도는 GPU PC 의 IP. 환경변수로도 바꿀 수 있다.
GPU_HOST = os.environ.get("GPU_HOST", "localhost")
OLLAMA_CHAT_URL = os.environ.get("OLLAMA_CHAT_URL", f"http://{GPU_HOST}:11434/api/chat")
DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "gemma4:e2b")

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    body = request.get_json(force=True, silent=True) or {}
    body.setdefault("model", DEFAULT_MODEL)
    body.setdefault("messages", [])
    body.setdefault("think", False)   # 생각 과정을 꺼서 빠르게 응답 (필요하면 요청에서 true 로)
    stream = bool(body.get("stream", False))
    body["stream"] = stream

    try:
        upstream = requests.post(OLLAMA_CHAT_URL, json=body, stream=stream, timeout=600)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Ollama 연결 오류: {e}"}), 502

    if not stream:
        # 한 번에 받아서 그대로 돌려준다 (Ollama 오류도 상태코드와 함께 전달)
        return Response(upstream.content, status=upstream.status_code,
                        mimetype="application/json")

    # 스트리밍: 줄 단위(NDJSON)로 그대로 흘려보낸다
    def generate():
        for line in upstream.iter_lines():
            if line:
                yield line + b"\n"

    return Response(stream_with_context(generate()), mimetype="application/x-ndjson")


if __name__ == "__main__":
    # pip install flask requests
    # 5000번이 이미 쓰이고 있으면 PORT 환경변수로 다른 번호를 지정한다 (예: PORT=5001)
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
