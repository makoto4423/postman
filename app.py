from flask import Flask, render_template, request, jsonify, session
import requests
import json
import time
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = 'postman_secret_key_2024'

history = []
collections = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/send_request', methods=['POST'])
def send_request():
    try:
        url = request.json.get('url', '')
        method = request.json.get('method', 'GET')
        headers = request.json.get('headers', {})
        params = request.json.get('params', {})
        body = request.json.get('body', None)
        body_type = request.json.get('body_type', 'none')

        if not url:
            return jsonify({'error': 'URL is required'}), 400

        start_time = time.time()

        if method == 'GET':
            response = requests.get(url, headers=headers, params=params, timeout=30)
        elif method == 'POST':
            if body_type == 'json':
                response = requests.post(url, headers=headers, params=params, json=body, timeout=30)
            elif body_type == 'form':
                response = requests.post(url, headers=headers, params=params, data=body, timeout=30)
            else:
                response = requests.post(url, headers=headers, params=params, json=body, timeout=30)
        elif method == 'PUT':
            if body_type == 'json':
                response = requests.put(url, headers=headers, params=params, json=body, timeout=30)
            elif body_type == 'form':
                response = requests.put(url, headers=headers, params=params, data=body, timeout=30)
            else:
                response = requests.put(url, headers=headers, params=params, json=body, timeout=30)
        elif method == 'DELETE':
            response = requests.delete(url, headers=headers, params=params, timeout=30)
        elif method == 'PATCH':
            if body_type == 'json':
                response = requests.patch(url, headers=headers, params=params, json=body, timeout=30)
            else:
                response = requests.patch(url, headers=headers, params=params, json=body, timeout=30)
        elif method == 'HEAD':
            response = requests.head(url, headers=headers, params=params, timeout=30)
        elif method == 'OPTIONS':
            response = requests.options(url, headers=headers, params=params, timeout=30)
        else:
            return jsonify({'error': f'Unsupported method: {method}'}), 400

        elapsed_time = time.time() - start_time

        try:
            response_body = response.json()
            response_body_str = json.dumps(response_body, indent=2, ensure_ascii=False)
            response_type = 'json'
        except:
            try:
                response.encoding = response.apparent_encoding
                response_body_str = response.text
            except:
                response_body_str = response.content.decode('utf-8', errors='replace')
            response_type = 'text'

        result = {
            'status_code': response.status_code,
            'status_text': response.reason,
            'headers': dict(response.headers),
            'body': response_body_str,
            'body_type': response_type,
            'elapsed_time': round(elapsed_time * 1000),
            'size': len(response.content)
        }

        history_item = {
            'id': str(uuid.uuid4()),
            'timestamp': datetime.now().isoformat(),
            'method': method,
            'url': url,
            'headers': headers,
            'params': params,
            'body': body,
            'body_type': body_type,
            'status_code': response.status_code,
            'elapsed_time': result['elapsed_time']
        }
        history.insert(0, history_item)
        if len(history) > 50:
            history.pop()

        return jsonify(result)

    except requests.exceptions.Timeout:
        return jsonify({'error': 'Request timeout'}), 408
    except requests.exceptions.ConnectionError:
        return jsonify({'error': 'Connection error. Please check the URL.'}), 503
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    return jsonify(history)

@app.route('/api/history/<history_id>', methods=['GET'])
def get_history_item(history_id):
    for item in history:
        if item['id'] == history_id:
            return jsonify(item)
    return jsonify({'error': 'History item not found'}), 404

@app.route('/api/history/<history_id>', methods=['DELETE'])
def delete_history_item(history_id):
    global history
    history = [h for h in history if h['id'] != history_id]
    return jsonify({'success': True})

@app.route('/api/history', methods=['DELETE'])
def clear_history():
    global history
    history = []
    return jsonify({'success': True})

@app.route('/api/collections', methods=['GET'])
def get_collections():
    return jsonify(collections)

@app.route('/api/collections', methods=['POST'])
def save_collection():
    data = request.json
    name = data.get('name', 'Untitled')
    collection_id = str(uuid.uuid4())
    collections[collection_id] = {
        'id': collection_id,
        'name': name,
        'requests': data.get('requests', []),
        'created_at': datetime.now().isoformat()
    }
    return jsonify({'success': True, 'id': collection_id})

@app.route('/api/collections/<collection_id>', methods=['DELETE'])
def delete_collection(collection_id):
    if collection_id in collections:
        del collections[collection_id]
        return jsonify({'success': True})
    return jsonify({'error': 'Collection not found'}), 404

if __name__ == '__main__':
    import os
    os.makedirs('templates', exist_ok=True)
    app.run(host='127.0.0.1', port=5000, debug=True)