from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity
)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import timedelta
import uuid
import json
import os

# ===== APP INIT =====
app = Flask(__name__)

# CORS configuration
CORS(app, origins=["http://localhost:8000", "http://127.0.0.1:8000"], supports_credentials=True)

# JWT Configuration
app.config['JWT_SECRET_KEY'] = 'your-secret-key'
app.config['JWT_TOKEN_LOCATION'] = ['headers']
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
app.config['JWT_HEADER_TYPE'] = 'Bearer'

# Build directory
BUILD_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend', 'build'))

jwt = JWTManager(app)

# ===== MOCK DB =====
users_db = {}

# Initialize users
def initialize_users():
    if not users_db:
        users_db['samykmottaya@gmail.com'] = {
            'fullName': 'Samy K Mottaya',
            'email': 'samykmottaya@gmail.com',
            'password': generate_password_hash('Danger!123'),
            'userType': 'professor'
        }
        users_db['abs@gmail.com'] = {
            'fullName': 'Muthu',
            'email': 'abs@gmail.com',
            'password': generate_password_hash('Danger!123'),
            'userType': 'student'
        }
        users_db['test@example.com'] = {
            'fullName': 'Test User',
            'email': 'test@example.com',
            'password': generate_password_hash('password123'),
            'userType': 'student'
        }

initialize_users()

# ===== AUTH ROUTES =====
@app.route('/api/auth/login', methods=['POST', 'OPTIONS'])
def login():
    if request.method == 'OPTIONS':
        return '', 200
        
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        if not email or not password:
            return jsonify({"error": "Email and password are required"}), 400

        if email not in users_db:
            return jsonify({"error": "Invalid credentials"}), 401

        user_data = users_db[email]
        
        if not check_password_hash(user_data['password'], password):
            return jsonify({"error": "Invalid credentials"}), 401

        access_token = create_access_token(identity=email)
        
        return jsonify({
            "token": access_token,
            "user": {
                "email": email,
                "fullName": user_data.get('fullName', 'User'),
                "userType": user_data.get('userType', 'student')
            }
        })

    except Exception as e:
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/auth/register', methods=['POST', 'OPTIONS'])
def register():
    if request.method == 'OPTIONS':
        return '', 200
        
    try:
        data = request.get_json()
        fullName = data.get('fullName')
        email = data.get('email')
        password = data.get('password')
        userType = data.get('userType', 'student')
        
        if not fullName or not email or not password:
            return jsonify({"error": "All fields are required"}), 400
        
        if email in users_db:
            return jsonify({"error": "User already exists"}), 400
        
        users_db[email] = {
            'fullName': fullName,
            'email': email,
            'password': generate_password_hash(password),
            'userType': userType
        }
        
        access_token = create_access_token(identity=email)
        
        return jsonify({
            "token": access_token,
            "user": {
                "email": email,
                "fullName": fullName,
                "userType": userType
            }
        })
        
    except Exception as e:
        return jsonify({"error": "Registration failed"}), 500

# ===== STATIC FILE SERVING =====
@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files from React build"""
    try:
        static_dir = os.path.join(BUILD_DIR, 'static')
        file_path = os.path.join(static_dir, filename)
        
        print(f"Static request: {filename}")
        print(f"Looking for: {file_path}")
        print(f"Exists: {os.path.exists(file_path)}")
        
        if os.path.exists(file_path):
            return send_from_directory(static_dir, filename)
        else:
            return jsonify({"error": "File not found"}), 404
    except Exception as e:
        print(f"Error serving static file: {e}")
        return jsonify({"error": "Server error"}), 500

# ===== REACT APP SERVING =====
@app.route('/')
def serve_index():
    """Serve React index.html"""
    try:
        return send_from_directory(BUILD_DIR, 'index.html')
    except Exception as e:
        return jsonify({"error": "App not found"}), 404

@app.route('/<path:path>')
def serve_react_app(path):
    """Serve React app for all other routes"""
    try:
        # Try to serve the file if it exists
        file_path = os.path.join(BUILD_DIR, path)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return send_from_directory(BUILD_DIR, path)
        
        # Otherwise serve index.html for React Router
        return send_from_directory(BUILD_DIR, 'index.html')
    except Exception as e:
        return jsonify({"error": "Server error"}), 500

# ===== DEBUG ENDPOINTS =====
@app.route('/api/test')
def test():
    return jsonify({"message": "Backend is working!", "users": list(users_db.keys())})

@app.route('/debug')
def debug():
    return jsonify({
        "build_dir": BUILD_DIR,
        "build_exists": os.path.exists(BUILD_DIR),
        "static_dir": os.path.join(BUILD_DIR, 'static'),
        "static_exists": os.path.exists(os.path.join(BUILD_DIR, 'static')),
        "cwd": os.getcwd()
    })

if __name__ == '__main__':
    print(f"Build directory: {BUILD_DIR}")
    print(f"Build exists: {os.path.exists(BUILD_DIR)}")
    print("Starting server...")
    app.run(debug=True, port=8000, host='0.0.0.0')
