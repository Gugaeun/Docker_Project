# Ollama 채팅 중계 서버

브라우저 → Flask(`/api/chat`) → Ollama 순서로 요청을 전달합니다. 브라우저는 같은 서버만 호출하므로 CORS 문제가 없습니다.

**연결:** Ollama(11434)를 호출합니다. ([전체 구조](../../README.md))

## 실행 화면

<img src="docs/result.png" width="520" alt="채팅 응답 화면">

## 파일

- `main.py`: 중계 API, 스트리밍 응답 지원
- `templates/index.html`: system·user 입력 화면

## 실행 조건과 확인 범위

Ollama와 모델이 필요합니다. 2026-12-01에 로컬 Ollama(`gemma4:e2b`)로 응답 1건을 확인했습니다.
