# LangChain 구조화 출력과 이미지 생성

한글 요청을 LangChain이 `original · positive · negative` JSON으로 바꾼 뒤 ComfyUI로 이미지를 생성합니다.

**연결:** LangChain으로 Ollama(11434)를 호출한 뒤 ComfyUI(8188)로 이미지를 생성합니다. ([전체 구조](../../README.md))

## 실행 화면

입력 화면입니다.

<img src="docs/screen.png" width="520" alt="LangChain 이미지 생성 입력 화면">

## 파일

- `app.py`: LangChain 체인(JsonOutputParser)과 ComfyUI 호출
- `templates/index.html`: 입력·결과 화면

## 실행 조건과 확인 범위

Ollama와 ComfyUI 서버가 필요합니다. 2026-12-01에는 **화면 표시만 확인**했고 JSON 변환과 이미지 생성은 확인하지 않았습니다.
