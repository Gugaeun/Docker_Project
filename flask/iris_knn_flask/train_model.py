import json
import os
from sklearn import datasets
from sklearn.model_selection import train_test_split

# 1. 데이터 불러오기
iris = datasets.load_iris()
X = iris.data
y = iris.target

# 2. 학습/테스트 분리
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. KNN은 학습 데이터 자체가 모델이므로, 학습 데이터를 JSON으로 저장
#    -> 브라우저(사용자 PC)가 이 파일을 받아 직접 거리 계산/예측을 수행한다.
data = {
    'k': 3,
    'names': ['setosa', 'versicolor', 'virginica'],
    'X': X_train.tolist(),
    'y': y_train.tolist(),
}

os.makedirs('static', exist_ok=True)
with open('static/iris_data.json', 'w') as f:
    json.dump(data, f)

print("학습 데이터가 static/iris_data.json으로 저장되었습니다.")
