from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import requests
import csv
from io import StringIO
import os

app = Flask(__name__, static_folder='static')
CORS(app)

SHEET_ID = '1T8O2HBsvjTvoskksfwavFkwl1hXZTEailxdeqPlBiB8'
GID = '299300186'

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/data')
def get_data():
    try:
        url = f'https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID}'
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        resp.encoding = 'utf-8'
        csv_text = resp.text

        reader = csv.DictReader(StringIO(csv_text))
        headers = list(reader.fieldnames) if reader.fieldnames else []
        rows = []
        for row in reader:
            rows.append(dict(row))

        return jsonify({
            'status': 'ok',
            'headers': headers,
            'rows': rows,
            'total': len(rows)
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8888))
    app.run(host='0.0.0.0', port=port, debug=False)
