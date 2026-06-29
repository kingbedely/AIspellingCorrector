import os
from flask import Flask, request, jsonify
from flask_cors import CORS

# Serve the frontend files located in ../frontend
FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))
app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
CORS(app)  # allows frontend requests

@app.route("/correct", methods=["POST"])
def correct():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    text = data["text"]
    corrected = None
    try:
        # import locally to avoid circular imports at top-level when serving files
        from corrector import correct_text
        corrected = correct_text(text)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({
        "original": text,
        "corrected": corrected
    })

# Serve the frontend index (ai.html) at the root
@app.route("/", methods=["GET"])
def index():
    return app.send_static_file('ai.html')

# Health check moved to /health
@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "Spelling Corrector API running"})

if __name__ == "__main__":
    # Bind to 127.0.0.1:5000 by default; debug True for development
    app.run(host='127.0.0.1', port=5000, debug=True)
