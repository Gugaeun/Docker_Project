# LangChain 기초

LangChain으로 로컬 Ollama 모델을 호출하고, 텍스트 파일을 요약하는 체인을 만든 실습입니다.

**연결:** Ollama(11434)를 호출합니다. ([전체 구조](../../README.md))

## 실행 화면

`python Hello.py` 실행 결과입니다.

```
저는 Google DeepMind가 개발한 오픈 웨이트 대규모 언어 모델, Gemma 4입니다.
```

## 파일

- `Hello.py`: 프롬프트 → 모델 → 문자열 파서 체인
- `summarize_chain.py`: `python summarize_chain.py <텍스트파일>` 요약 (스트리밍)

## 실행 조건과 확인 범위

Ollama 주소가 `host.docker.internal:11434`로 고정되어 있어 컨테이너 안에서 실행하는 구성입니다. `Hello.py`만 확인했습니다.
