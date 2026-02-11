from flask import Flask, render_template

app = Flask(__name__, template_folder="templates")

@app.get("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    # 開發時用，部署時再改成 gunicorn/uwsgi
    app.run(host="0.0.0.0", port=5000, debug=True)