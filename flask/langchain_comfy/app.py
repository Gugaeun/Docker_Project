# Flask -> LangChain(Ollama, 구조화 JSON) -> ComfyUI
#   1) 한글 입력을 LangChain 체인이 {"original", "positive", "negative"} JSON 으로 바꾼다 (JsonOutputParser)
#   2) 한글 원문(original)이 아니라 번역된 positive/negative 로 ComfyUI 에 이미지를 생성시킨다
#   3) 구조화 JSON, 생성된 이미지를 화면에 보여준다
from flask import Flask, request, render_template, Response, jsonify
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
import requests, json, time, os, random

# 컨테이너 안에서 호스트(이 PC)의 Ollama / ComfyUI 에 접속하는 주소
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://host.docker.internal:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "gemma4:e2b")
COMFY_URL = os.environ.get("COMFY_URL", "http://host.docker.internal:8188")

# SDXL Turbo 워크플로 (API 형식). 프롬프트는 6번 노드, 시드는 13번 노드
WORKFLOW_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "test.json")
POS_NODE_ID = "6"    # 긍정 프롬프트 노드
NEG_NODE_ID = "7"    # 부정 프롬프트 노드
SEED_NODE_ID = "13"

app = Flask(__name__)


# ---------- 1단계: LangChain 구조화 출력 (한글 -> 영어 번역문 JSON) ----------
_parser = JsonOutputParser()
_format = _parser.get_format_instructions()

_prompt = ChatPromptTemplate.from_template(
    """다음 한국어 요구사항을 이미지 생성용 JSON으로 만들어.
- "original": 입력받은 한국어 원문 그대로
- "positive": 이미지에 그려야 할 내용을 영어로 번역한 프롬프트 (영어 키워드와 짧은 문장, 영어만)
- "negative": 이미지에 나오면 안 되는 것을 영어 키워드로 나열한 프롬프트 (예: blurry, low quality, text, watermark)
반드시 JSON만 출력.
{format_instructions}
요구사항:
{content}
"""
)

_llm = ChatOllama(
    model=OLLAMA_MODEL,
    temperature=0.2,
    base_url=OLLAMA_URL,
    format="json",      # 모델이 반드시 JSON 으로만 답하게 한다
    reasoning=False,    # 생각 과정을 꺼서 빠르게 응답
)

_chain = _prompt | _llm | _parser


DEFAULT_NEGATIVE = "text, watermark"


def _as_text(value) -> str:
    """모델이 문자열 대신 리스트로 줘도 쉼표 문자열로 맞춘다"""
    if isinstance(value, (list, tuple)):
        value = ", ".join(str(v).strip() for v in value if str(v).strip())
    return str(value or "").strip()


def translate_to_json(korean: str) -> dict:
    """한글 -> {"original": 한글 원문, "positive": 영어 긍정 프롬프트, "negative": 영어 부정 프롬프트}"""
    result = _chain.invoke({"content": korean, "format_instructions": _format})
    if not isinstance(result, dict):
        raise ValueError("LLM 결과가 JSON 객체가 아닙니다.")
    positive = _as_text(result.get("positive"))
    if not positive:
        raise ValueError("JSON 에 positive(번역 프롬프트)가 없습니다.")
    return {
        "original": korean,                                   # 원문은 입력값 그대로 (모델이 바꾸지 못하게)
        "positive": positive,
        "negative": _as_text(result.get("negative")) or DEFAULT_NEGATIVE,
    }


# ---------- 2단계: ComfyUI (이미지 생성) ----------
def load_workflow(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def submit_prompt(graph: dict) -> str:
    r = requests.post(f"{COMFY_URL}/prompt", json={"prompt": graph}, timeout=30)
    r.raise_for_status()
    return r.json()["prompt_id"]

def poll_history(prompt_id: str, timeout_sec: int = 300, interval: float = 1.0):
    end = time.time() + timeout_sec
    while time.time() < end:
        h = requests.get(f"{COMFY_URL}/history/{prompt_id}", timeout=30)
        if h.status_code == 200 and h.json():
            return list(h.json().values())[0]
        time.sleep(interval)
    return None

def first_image_params(history_block):
    if not history_block:
        return None
    for node_out in history_block.get("outputs", {}).values():
        if node_out.get("images"):
            img = node_out["images"][0]
            return {"filename": img["filename"],
                    "subfolder": img.get("subfolder", ""),
                    "type": img.get("type", "output")}
    return None

def generate_image(positive: str, negative: str):
    graph = load_workflow(WORKFLOW_PATH)
    graph[POS_NODE_ID]["inputs"]["text"] = positive   # JSON 의 positive -> 긍정 노드
    graph[NEG_NODE_ID]["inputs"]["text"] = negative   # JSON 의 negative -> 부정 노드
    graph[SEED_NODE_ID]["inputs"]["noise_seed"] = random.randint(0, 2**32 - 1)
    prompt_id = submit_prompt(graph)
    return first_image_params(poll_history(prompt_id))


# ---------- Flask 라우트 ----------
@app.route("/", methods=["GET", "POST"])
def index():
    ko = request.form.get("ko", "노을 지는 바닷가에 서 있는 하얀 고양이").strip()
    data = None
    img_url = ""
    error = ""
    if request.method == "POST" and ko:
        try:
            data = translate_to_json(ko)                 # 1) 한글 -> 구조화 JSON (original/positive/negative)
            # 2) 한글 원문이 아니라 번역된 positive/negative 로 ComfyUI 이미지 생성
            params = generate_image(data["positive"], data["negative"])
            if params:
                img_url = "/image?" + requests.compat.urlencode(params)
            else:
                error = "이미지를 받아오지 못했습니다. (시간 초과)"
        except requests.exceptions.RequestException as e:
            error = f"서버 연결 오류: {e}"
        except Exception as e:
            error = f"오류: {e}"
    json_text = json.dumps(data, ensure_ascii=False, indent=2) if data else ""
    return render_template("index.html", ko=ko, json_text=json_text, data=data,
                           img_url=img_url, error=error)


@app.get("/image")
def image():
    """ComfyUI 이미지를 Flask 가 대신 받아서 전달한다 (브라우저는 Flask 만 알면 된다)"""
    params = {k: request.args.get(k, "") for k in ("filename", "subfolder", "type")}
    r = requests.get(f"{COMFY_URL}/view", params=params, timeout=60)
    return Response(r.content, status=r.status_code,
                    mimetype=r.headers.get("Content-Type", "image/png"))


@app.post("/api/translate")
def api_translate():
    """구조화 JSON 만 확인하고 싶을 때: {"text": "한글"} -> 번역문 JSON"""
    text = ((request.get_json(silent=True) or {}).get("text") or "").strip()
    if not text:
        return jsonify({"error": "text 필드가 필요합니다."}), 400
    try:
        return jsonify(translate_to_json(text))
    except Exception as e:
        return jsonify({"error": str(e)}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
