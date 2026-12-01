# 붓꽃 품종 예측 (KNN)

꽃받침과 꽃잎 크기를 입력하면 붓꽃 품종(setosa, versicolor, virginica)을 알려주는 학습용 웹입니다.

**연결:** 다른 폴더나 서버 없이 단독으로 실행합니다. ([전체 구조](../../README.md))

## 실행 화면

Docker 컨테이너로 실행해 예측한 화면입니다.

<img src="docs/result.png" width="420" alt="붓꽃 품종 예측 결과 화면">

## 구조

- `train_model.py`: scikit-learn의 Iris 데이터를 학습용 80%(120건)로 나눠 `static/iris_data.json`에 저장합니다.
- `app.py`: Flask 서버는 화면과 정적 파일만 제공합니다.
- `templates/index.html`: 브라우저의 JavaScript가 유클리드 거리와 다수결(k=3)로 예측합니다.

KNN은 학습 데이터 자체가 모델이라, 데이터를 내려받아 브라우저에서 계산하도록 구성했습니다.

## 실행 (Docker)

```
docker build -t iris-knn .
docker run --rm -p 5000:5000 iris-knn
```

브라우저에서 `http://localhost:5000` 을 엽니다.

## Dockerfile

- `python:3.11-slim` 이미지를 사용합니다.
- `requirements.txt`를 소스보다 먼저 복사해, 소스만 바뀌면 의존성 설치 캐시를 재사용합니다.
- 빌드할 때 `train_model.py`를 실행해 데이터 파일을 만듭니다.
