"""Local Flask API for querying the resume assistant."""
import logging
from flask import Flask, jsonify, request

from resume_ai.engine import get_results

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
LOGGER = logging.getLogger(__name__)

app = Flask(__name__)


@app.get("/search/")
def search():
    """Simple connectivity/search greeting endpoint: GET /search/?q=Name"""
    name = request.args.get("q", "there")
    return jsonify({"code": 0, "message": f"Good morning {name}"})


@app.get("/ask_documents/")
def ask_documents():
    """Query indexed resume documents: GET /ask_documents/?q=your+question"""
    query = request.args.get("q", "").strip()
    if not query:
        return jsonify({"code": 1, "message": "Missing required query parameter: q"}), 400
    try:
        return jsonify({"code": 0, "message": get_results(query)})
    except Exception as exc:
        LOGGER.exception("Document query failed")
        return jsonify({"code": 1, "message": str(exc)}), 500


@app.post("/p_search/")
def post_search():
    """POST form or JSON field q to this endpoint."""
    payload = request.get_json(silent=True) or request.form
    name = (payload.get("q") or "").strip()
    if not name:
        return jsonify({"code": 1, "message": "Missing required field: q"}), 400
    return jsonify({"code": 0, "message": f"Good morning {name}"})


if __name__ == "__main__":
    # Local-only development server. Do not expose the Flask development server publicly.
    app.run(host="127.0.0.1", port=5000, debug=False)
