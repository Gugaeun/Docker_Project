# dlproject

Python 웹 개발과 딥러닝, LLM 연동을 학습하며 작성한 실습 코드 모음입니다.

| 폴더 | 내용 | 사용 기술 |
|---|---|---|
| [flask/iris_knn_flask](flask/iris_knn_flask) | 붓꽃 품종 예측 웹 (Docker) | Flask, scikit-learn, JavaScript, Docker |
| [tensorflow](tensorflow) | 손글씨 숫자 분류 CNN 학습과 추론 API, GPU 환경 Dockerfile | TensorFlow, Flask, Docker |
| [flask/mnist_web](flask/mnist_web) | 이미지를 추론 서버로 전달하는 웹 | Flask, requests |
| [flask/llm_chat](flask/llm_chat) | Ollama 채팅 중계 서버 | Flask, Ollama |
| [flask/ex1](flask/ex1) | 프롬프트 구성 실습 페이지 8개 | Flask, JavaScript, Ollama |
| [flask/langchain_ex](flask/langchain_ex) | LangChain 호출과 요약 체인 | LangChain, Ollama |
| [flask/Comfyui](flask/Comfyui) | 한글 요청을 영어 프롬프트로 바꿔 이미지 생성 | Flask, Ollama, ComfyUI |
| [flask/langchain_comfy](flask/langchain_comfy) | 구조화 JSON 출력 후 이미지 생성 | LangChain, ComfyUI |

그 밖의 파일은 기초 연습입니다: `flask/hello.py`(+`flask/templates`, `flask/static`), `python/test.py`, `index.html`(Apache 테스트 페이지).

## 폴더 연결 구조

Flask 폴더는 주로 화면과 요청 전달을 맡고, 모델 실행은 다른 폴더나 별도 컨테이너가 맡습니다.

```mermaid
flowchart LR
    B[브라우저]
    B --> MW[flask/mnist_web] -->|"/predict : 8888"| TF[tensorflow]
    B --> LC[flask/llm_chat] -->|11434| O[(Ollama)]
    B --> EX[flask/ex1] -.->|브라우저가 직접 호출| O
    LE[flask/langchain_ex] --> O
    B --> CU[flask/Comfyui] --> O
    CU -->|8188| C[(ComfyUI)]
    B --> LCC[flask/langchain_comfy] --> O
    LCC -->|8188| C
    B --> IR[flask/iris_knn_flask<br/>단독 실행]
```

| 화면·호출 폴더 | 연결 대상 | 주고받는 내용 |
|---|---|---|
| [flask/mnist_web](flask/mnist_web) | [tensorflow](tensorflow) 폴더의 추론 API | 그린 숫자 이미지 → 예측 숫자와 확률 |
| [flask/llm_chat](flask/llm_chat) | Ollama | 대화 메시지 → 모델 응답 |
| [flask/ex1](flask/ex1) | Ollama (Flask를 거치지 않고 브라우저에서 호출) | 프롬프트 → 모델 응답 |
| [flask/langchain_ex](flask/langchain_ex) | Ollama (화면 없음) | 텍스트 → 응답·요약 |
| [flask/Comfyui](flask/Comfyui) | Ollama → ComfyUI | 한글 요청 → 영어 프롬프트 → 이미지 |
| [flask/langchain_comfy](flask/langchain_comfy) | Ollama(LangChain) → ComfyUI | 한글 요청 → JSON → 이미지 |
| [flask/iris_knn_flask](flask/iris_knn_flask) | 없음 (자체 데이터·Dockerfile) | 붓꽃 크기 → 품종 |

## 실습에 사용한 Docker 컨테이너

| 컨테이너 | 이미지 | 연결한 폴더 | 포트 (PC → 컨테이너) |
|---|---|---|---|
| flaskserver | python:3.12-slim | `flask` | 5000 → 5000 |
| tensorflow | 직접 만든 TensorFlow 이미지 | `tensorflow` | 8888 → 8888 |
| ollama | ollama/ollama | 모델 저장용 볼륨 | 11434 → 11434 |
| comfyui | python:3.13-slim | 없음 | 8188 → 8188 |
| devpython | python:3.12-slim | `python` | 3000 → 3000 |
| myweb | httpd | 저장소 전체 (`index.html` 확인용) | 1234 → 80 |

## 실행 참고

- Ollama·ComfyUI를 쓰는 예제는 해당 서버가 따로 필요합니다. 주소는 `GPU_HOST`, `OLLAMA_URL`, `COMFY_URL` 등의 환경변수로 바꿀 수 있습니다(일부 예제는 코드에 고정되어 있습니다).
- 실행 화면과 확인 범위(2026-12-01)는 폴더별 README에 적었습니다. ComfyUI를 쓰는 두 예제는 입력 화면만 확인했습니다.
