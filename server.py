from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import subprocess
from logic import get_gudiya_response
from tts_handler import speak_gtts

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=BASE_DIR)
CORS(app)

@app.route('/')
def index():
    return send_from_directory(BASE_DIR, 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    text = data.get('text', '')
    response = get_gudiya_response(text)
    return jsonify({"response": response})

@app.route('/tts', methods=['POST'])
def tts():
    data = request.json
    text = data.get('text', '')
    speak_gtts(text)
    return jsonify({"status": "ok"})

@app.route('/speak', methods=['POST'])
def speak():
    data = request.json
    text = data.get('text', '')
    speak_gtts(text)
    return jsonify({"status": "ok"})

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(BASE_DIR, path)

if __name__ == '__main__':
    print("Gudiya starting on http://0.0.0.0:8080")
    app.run(host='0.0.0.0', port=8080)
