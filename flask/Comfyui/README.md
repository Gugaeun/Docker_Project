# 한글 요청으로 이미지 생성

한글 요청 → Ollama가 영어 프롬프트로 변환 → ComfyUI가 이미지를 생성하는 흐름입니다.

**연결:** Ollama(11434)로 프롬프트를 만들고 ComfyUI(8188)로 이미지를 생성합니다. ([전체 구조](../../README.md))

## 실행 화면

입력 화면입니다.

<img src="docs/screen.png" width="520" alt="이미지 생성 입력 화면">

## 파일

- `app.py`: 프롬프트 변환과 ComfyUI 호출
- `static/test.json`: 이미지 생성 워크플로
- `templates/image.html`: 입력·결과 화면

## 실행 조건과 확인 범위

Ollama와 ComfyUI 서버가 필요합니다. 2026-12-01에는 ComfyUI 서버가 없어 **화면 표시만 확인**했고 이미지 생성은 확인하지 않았습니다.
