from flask import Flask, jsonify
app = Flask(__name__)
@app.route("/")
def index():
    return jsonify(message="Versi 2: pipeline berjalan otomatis!")
@app.route("/health")
def health():
    return jsonify(status="ok")