from flask import Flask, jsonify
app = Flask(__name__)
@app.route("/")
def index():
    raise RuntimeError("bug versi 3")
@app.route("/health")
def health():
    return jsonify(status="ok")