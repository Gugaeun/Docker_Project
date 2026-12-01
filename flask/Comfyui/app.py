# LLM(Ollama) + ComfyUI 합친 서비스
#   1) 한글 요구사항 -> Ollama(gemma4:e2b) -> 영문 이미지 프롬프트
#   2) 영문 프롬프트 -> ComfyUI 로 이미지 생성
#   3) 생성된 이미지 확인
from flask import Flask, request, render_template
import requests, json, time, os, random

# GPU PC (Ollama, ComfyUI 가 도는 PC) 의 IP. 환경변수로도 바꿀 수 있다.
GPU_HOST = os.environ.get("GPU_HOST", "localhost")
COMFY_URL = os.environ.get("COMFY_URL", f"http://{GPU_HOST}:8188")
OLLAMA_URL = os.environ.get("OLLAMA_URL", f"http://{GPU_HOST}:11434/api/generate")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "gemma4:e2b")

# SDXL Turbo 워크플로 (API 형식). 프롬프트는 6번 노드, 시드는 13번 노드
WORKFLOW_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "test.json")
POS_NODE_ID = "6"
SEED_NODE_ID = "13"

app = Flask(__name__)

SYSTEM_PROMPT = (
    "You are a prompt engineer for a text-to-image model (Stable Diffusion).\n"
    "Convert the Korean request below into ONE concise English image prompt: "
    "a comma-separated list of the subject, scene details, style, lighting and quality keywords.\n"
    "Output ONLY the English prompt. No quotes, no explanations, no Korean.\n\n"
    "Korean request: "
)


# ---------- 1단계: LLM (한글 -> 영문 프롬프트) ----------
def translate_prompt(korean: str) -> str:
    r = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": SYSTEM_PROMPT + korean,
            "stream": False,
            "think": False,  # 생각 과정을 꺼서 빠르게 응답
        },
        timeout=300,
    )
    r.raise_for_status()
    text = (r.json().get("response") or "").strip()
    # 모델이 따옴표나 줄바꿈을 붙이는 경우 정리
    text = " ".join(text.split()).strip("\"'`")
    if not text:
        raise ValueError("LLM이 빈 응답을 돌려줬습니다.")
    return text


# ---------- 2단계: ComfyUI (이미지 생성) ----------
def load_workflow(path: str) -> dict:
    """JSON 워크플로를 파일에서 읽기"""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Workflow not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def update_prompts(graph: dict, pos: str, pos_node_id: str = POS_NODE_ID) -> dict:
    graph[pos_node_id]["inputs"]["text"] = pos
    return graph

def randomize_seed(graph: dict, seed_node_id: str = SEED_NODE_ID) -> dict:
    # 매 요청마다 시드를 새로 뽑아 같은 프롬프트라도 다른 이미지가 나오게 한다
    graph[seed_node_id]["inputs"]["noise_seed"] = random.randint(0, 2**32 - 1)
    return graph

def submit_prompt(graph: dict) -> str:
    # ComfyUI /prompt 에 워크플로 제출 후 prompt_id 반환
    r = requests.post(f"{COMFY_URL}/prompt", json={"prompt": graph}, timeout=30)
    r.raise_for_status()
    return r.json()["prompt_id"]

def poll_history(prompt_id: str, timeout_sec: int = 300, interval: float = 1.0) -> dict | None:
    """/history/{prompt_id} 에서 완료 결과를 받을 때까지 대기"""
    end = time.time() + timeout_sec
    while time.time() < end:
        h = requests.get(f"{COMFY_URL}/history/{prompt_id}", timeout=30)
        if h.status_code == 200 and h.json():
            return list(h.json().values())[0]  # 해당 prompt의 히스토리 블록
        time.sleep(interval)
    return None

def extract_first_image_url(history_block: dict) -> str:
    """히스토리 블록에서 SaveImage 출력의 첫 번째 이미지를 view URL로 구성"""
    if not history_block:
        return ""
    outputs = history_block.get("outputs", {})
    for node_id, node_out in outputs.items():
        if "images" in node_out and node_out["images"]:
            img = node_out["images"][0]
            fn = img.get("filename")
            sub = img.get("subfolder", "")
            t = img.get("type", "output")
            if fn:
                return f"{COMFY_URL}/view?filename={fn}&subfolder={sub}&type={t}"
    return ""


# ---------- Flask 라우트 ----------
@app.route("/", methods=["GET", "POST"])
def index():
    ko = request.form.get("ko", "노을 지는 바닷가에 서 있는 하얀 고양이").strip()
    en = ""
    img_url = ""
    error = ""
    if request.method == "POST" and ko:
        try:
            en = translate_prompt(ko)                      # 1) 한글 -> 영문 프롬프트
            graph = load_workflow(WORKFLOW_PATH)
            graph = update_prompts(graph, en)
            graph = randomize_seed(graph)
            prompt_id = submit_prompt(graph)               # 2) 이미지 생성 요청
            history_block = poll_history(prompt_id)
            img_url = extract_first_image_url(history_block)  # 3) 결과 이미지 주소
            if not img_url:
                error = "이미지를 받아오지 못했습니다. (시간 초과)"
        except requests.exceptions.RequestException as e:
            error = f"서버 연결 오류: {e}"
        except Exception as e:
            error = f"오류: {e}"
    return render_template("image.html", ko=ko, en=en, img_url=img_url, error=error)


if __name__ == "__main__":
    # pip install flask requests
    app.run(host="0.0.0.0", port=5000, debug=True)
