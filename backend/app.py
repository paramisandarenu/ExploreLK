
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "project": "ExploreLK",
        "message": "Welcome to ExploreLK API!",
        "status": "Running"
    })


@app.route("/api/health")
def health_check():
    return jsonify({
        "status": "success",
        "message": "ExploreLK backend is working correctly."
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
