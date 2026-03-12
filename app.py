# ============================================
# NEUROLEARN - Simple Static File Server
# app.py
# ============================================
# This Flask app ONLY serves static files.
# ALL AI calls go directly from the browser
# to Ollama (http://localhost:11434).
# No openai, no requests library needed.
#
# pip install flask flask-cors
# python app.py
# ============================================

from flask import Flask, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    try:
        return send_from_directory('.', path)
    except Exception:
        return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    print("")
    print("=" * 50)
    print("  🧠 NeuroLearn - Static File Server")
    print("=" * 50)
    print("  🌐 Open: http://localhost:5000")
    print("  🤖 AI runs via Ollama locally")
    print("     Make sure: ollama serve is running")
    print("=" * 50)
    print("")
    app.run(debug=True, host='0.0.0.0', port=5000)