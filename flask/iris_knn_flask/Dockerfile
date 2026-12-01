FROM python:3.11-slim

WORKDIR /app

# 의존성 설치 (캐시 활용을 위해 소스보다 먼저)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 소스 복사
COPY . .

# 빌드 시 모델 생성 (model/iris_model.pkl)
RUN python train_model.py

EXPOSE 5000

CMD ["python", "app.py"]
