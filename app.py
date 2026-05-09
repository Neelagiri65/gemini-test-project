"""Simple Flask API for data processing."""
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/process", methods=["POST"])
def process_data():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    results = [{"id": item.get("id"), "value": item.get("value", 0) * 2} for item in data]
    return jsonify(results)


# TODO: Add authentication middleware
# TODO: Add rate limiting
# TODO: Fix the N+1 query in process_data when using database backend


if __name__ == "__main__":
    app.run(debug=True, port=5000)
