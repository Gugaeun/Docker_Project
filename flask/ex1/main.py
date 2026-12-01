from flask import Flask, render_template, abort

app = Flask(__name__)

# 프롬프트 실습 페이지: / (ex1), /ex2 ~ /ex8
PAGES = {f"ex{i}" for i in range(2, 9)}


@app.get("/")
def index():
    return render_template("ex1.html")


@app.get("/<name>")
def page(name):
    if name not in PAGES:
        abort(404)
    return render_template(f"{name}.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
