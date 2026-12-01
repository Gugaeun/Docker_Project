# 손글씨 숫자 인식 웹

브라우저에 그린 숫자를 Flask 웹 서버가 추론 서버([tensorflow](../../tensorflow))로 전달하고 결과를 보여 줍니다.

**연결:** [tensorflow](../../tensorflow) 폴더의 `/predict`(8888)를 호출합니다. ([전체 구조](../../README.md))

## 실행 화면

캔버스에 7을 그려 예측한 화면입니다.

<img src="docs/result.png" width="640" alt="손글씨 7을 예측한 화면">

## 파일

- `app.py`: 이미지를 추론 서버로 전달 (`INFER_URL`)
- `templates/index.html`: 그리기 캔버스와 결과 화면

## 실행 조건과 확인 범위

추론 서버가 필요합니다. 2026-12-01에 숫자 1건의 예측 동작을 확인했으며, 정확도를 평가한 것은 아닙니다.
