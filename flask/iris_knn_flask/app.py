from flask import Flask, render_template

# Flask 앱 생성
# 서버는 화면(HTML)과 정적 파일(JS 데이터, 이미지)만 제공한다.
# KNN 예측 연산은 사용자 PC의 브라우저(JavaScript)에서 수행한다.
app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
