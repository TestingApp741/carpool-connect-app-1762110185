import os
import logging
from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS

app = Flask(__name__, static_folder='.')
CORS(app)

logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(levelname)s - %(message)s')

@app.route('/')
def serve_index():
    logging.info("Serving test_index.html")
    return send_from_directory('.', 'test_index.html')

@app.route('/api/status')
def api_status():
    logging.info("Status API called")
    status_payload = {
        "app": "Carpool Mobile Backend",
        "status": "running",
        "version": "0.1.0",
        "description": "Quick test mode API endpoint"
    }
    return jsonify(status_payload)

if __name__ == '__main__':
    host = os.getenv('CARPOOL_APP_HOST', '0.0.0.0')
    port = int(os.getenv('CARPOOL_APP_PORT', 8000))
    logging.info(f"Starting Flask app on {host}:{port}")
    app.run(host=host, port=port)