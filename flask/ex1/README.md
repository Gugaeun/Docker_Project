# 프롬프트 구성 실습

system, user, assistant 메시지를 다르게 구성하며 응답 차이를 살펴보는 페이지 8개입니다.

**연결:** 브라우저가 Ollama(11434)를 직접 호출합니다. ([전체 구조](../../README.md))

## 실행 화면

Few-shot 예시(`/ex2`) 화면입니다.

<img src="docs/result.png" width="520" alt="Few-shot 실습 응답 화면">

## 파일

- `main.py`: `/`, `/ex2`~`/ex8` 페이지 제공
- `templates/ex1.html ~ ex8.html`: Basic, Few-shot, Layered Systems, Persona Switch, Guardrails, Conflict, History, Self-Summary

## 실행 조건과 확인 범위

브라우저가 `127.0.0.1:11434`의 Ollama를 직접 호출합니다. 2026-12-01에 `/ex2` 1건만 확인했습니다.
