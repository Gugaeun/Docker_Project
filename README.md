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

그 밖의 파일(`flask/hello.py`, `python/test.py`, `index.html`)은 기초 연습입니다.

## 실행 참고

- Ollama·ComfyUI를 쓰는 예제는 해당 서버가 따로 필요합니다. 주소는 `GPU_HOST`, `OLLAMA_URL`, `COMFY_URL` 등의 환경변수로 바꿀 수 있습니다(일부 예제는 코드에 고정되어 있습니다).
- 실행 확인: `iris_knn_flask`의 Docker 빌드와 화면·정적 파일 응답만 확인했습니다(2026-12-01). 나머지 예제는 다시 실행해 확인하지 않았습니다.
