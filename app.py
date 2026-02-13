from flask import Flask, render_template, request, jsonify
from models import AIProcessor

app = Flask(__name__)

# Initialize the AI Engine once at startup
# This may take 30-60 seconds on first run to download models
print("[!] System: Booting AI Engine...")
ai_engine = AIProcessor()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    text = data.get('text', '')

    if not text or len(text) < 100:
        return jsonify({"error": "Please provide a longer text (min 100 characters)."}), 400

    try:
        results = ai_engine.run_inference(text)
        return jsonify(results)
    except Exception as e:
        print(f"[ERROR] Inference failed: {e}")
        return jsonify({"error": "Internal AI Processing Error"}), 500

if __name__ == '__main__':
    # Local only: 127.0.0.1
    app.run(host='127.0.0.1', port=5000, debug=False)