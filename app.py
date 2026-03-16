#!/usr/bin/env python3
"""
Local-First API Client - Lightweight Postman Alternative
True offline-first, open-source, minimal footprint (~60MB RAM)
"""

import json
import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
REQUESTS_FILE = os.path.join(DATA_DIR, 'requests.json')
ENV_FILE = os.path.join(DATA_DIR, 'environments.json')

# Initialize data files
if not os.path.exists(REQUESTS_FILE):
    with open(REQUESTS_FILE, 'w') as f:
        json.dump([], f)

if not os.path.exists(ENV_FILE):
    with open(ENV_FILE, 'w') as f:
        json.dump({"default": {}}, f)


def load_json(filepath):
    with open(filepath, 'r') as f:
        return json.load(f)


def save_json(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


def interpolate_env(text, env):
    """Replace {{var}} with environment variables"""
    if not text or not env:
        return text
    for key, value in env.items():
        text = text.replace(f"{{{{{key}}}}}", str(value))
    return text


@app.route('/')
def index():
    requests_list = load_json(REQUESTS_FILE)
    environments = load_json(ENV_FILE)
    return render_template('index.html', requests=requests_list, environments=environments)


@app.route('/api/requests', methods=['GET', 'POST', 'PUT', 'DELETE'])
def handle_requests():
    if request.method == 'GET':
        return jsonify(load_json(REQUESTS_FILE))
    
    data = request.json
    requests_list = load_json(REQUESTS_FILE)
    
    if request.method == 'POST':
        requests_list.append(data)
        save_json(REQUESTS_FILE, requests_list)
        return jsonify({"success": True, "id": len(requests_list) - 1})
    
    if request.method == 'PUT':
        idx = data.get('id')
        if 0 <= idx < len(requests_list):
            requests_list[idx] = data
            save_json(REQUESTS_FILE, requests_list)
            return jsonify({"success": True})
        return jsonify({"error": "Invalid index"}), 400
    
    if request.method == 'DELETE':
        idx = data.get('id')
        if 0 <= idx < len(requests_list):
            requests_list.pop(idx)
            save_json(REQUESTS_FILE, requests_list)
            return jsonify({"success": True})
        return jsonify({"error": "Invalid index"}), 400


@app.route('/api/environments', methods=['GET', 'POST', 'PUT', 'DELETE'])
def handle_environments():
    if request.method == 'GET':
        return jsonify(load_json(ENV_FILE))
    
    data = request.json
    envs = load_json(ENV_FILE)
    
    if request.method == 'POST':
        envs[data['name']] = data.get('vars', {})
        save_json(ENV_FILE, envs)
        return jsonify({"success": True})
    
    if request.method == 'PUT':
        name = data.get('name')
        if name in envs:
            envs[name] = data.get('vars', {})
            save_json(ENV_FILE, envs)
            return jsonify({"success": True})
        return jsonify({"error": "Environment not found"}), 400
    
    if request.method == 'DELETE':
        name = data.get('name')
        if name in envs and name != 'default':
            del envs[name]
            save_json(ENV_FILE, envs)
            return jsonify({"success": True})
        return jsonify({"error": "Cannot delete default"}), 400


@app.route('/api/execute', methods=['POST'])
def execute_request():
    data = request.json
    req = data.get('request', {})
    env_name = data.get('environment', 'default')
    
    environments = load_json(ENV_FILE)
    env = environments.get(env_name, {})
    
    # Interpolate environment variables
    url = interpolate_env(req.get('url', ''), env)
    headers = {k: interpolate_env(v, env) for k, v in req.get('headers', {}).items()}
    body = interpolate_env(req.get('body', ''), env)
    
    method = req.get('method', 'GET').upper()
    
    try:
        if method == 'GET':
            resp = requests.get(url, headers=headers, timeout=30)
        elif method == 'POST':
            resp = requests.post(url, headers=headers, data=body, timeout=30)
        elif method == 'PUT':
            resp = requests.put(url, headers=headers, data=body, timeout=30)
        elif method == 'DELETE':
            resp = requests.delete(url, headers=headers, timeout=30)
        else:
            return jsonify({"error": f"Unsupported method: {method}"}), 400
        
        return jsonify({
            "status": resp.status_code,
            "headers": dict(resp.headers),
            "body": resp.text[:10000],  # Limit response size
            "time": resp.elapsed.total_seconds()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    print("🚀 Starting Local API Client - http://localhost:5000")
    app.run(debug=True, port=5000)
