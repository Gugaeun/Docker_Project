# 손글씨 숫자 분류 (CNN)

28×28 손글씨 숫자를 분류하는 CNN을 학습하고, 이미지를 받아 예측하는 API를 만든 실습입니다. 웹 화면은 [flask/mnist_web](../flask/mnist_web)에 있습니다.

**연결:** [flask/mnist_web](../flask/mnist_web)이 이 폴더의 `/predict`(8888)를 호출합니다. ([전체 구조](../README.md))

## 실행 화면

학습 기록(`history.png`)입니다.

<img src="history.png" width="640" alt="학습·검증 손실과 정확도 그래프">

## 파일

- `Train.py`: Conv2D 2층 CNN 학습과 그래프 저장
- `app.py`: `/predict` 추론 API (8888 포트)
- `utils.py`: 이미지 전처리와 결과 변환
- `Dockerfile`: GPU용 TensorFlow 환경

## 실행 조건과 확인 범위

2026-12-01에 이미 만들어 둔 TensorFlow 이미지를 CPU로 실행해 `app.py`의 추론 응답을 확인했습니다. 학습(`Train.py`), GPU 동작, Dockerfile 빌드는 다시 확인하지 않았습니다.
