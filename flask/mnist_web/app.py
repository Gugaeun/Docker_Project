import os
import requests
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# 추론은 GPU 워크스테이션(tensorflow 컨테이너)에서 수행한다.
INFER_URL = os.environ.get("INFER_URL", "http://host.docker.internal:8888/predict")


@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "no file"}), 400
    f = request.files["file"]
    try:
        r = requests.post(
            INFER_URL,
            files={"file": (f.filename, f.stream, f.mimetype)},
            timeout=30,
        )
        return jsonify(r.json()), r.status_code
    except requests.RequestException as e:
        return jsonify({"error": f"inference server unreachable: {e}"}), 502


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
