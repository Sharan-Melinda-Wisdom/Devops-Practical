
from flask import Flask, render_template, request
import os

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "v1")

@app.route("/", methods=["GET", "POST"])
def home():
    animal = None

    if request.method == "POST":
        animal = request.form.get("animal")

    return render_template(
        "index.html",
        animal=animal,
        version=APP_VERSION
    )

@app.route("/health")
def health():
    return "Application is healthy", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
