from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder=None)

# Most permissive CORS setting - allow frontend on port 3000
CORS(app, 
     origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:8000", "http://127.0.0.1:8000", "*"],
     methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
     allow_headers=["Content-Type", "Authorization", "X-Requested-With"],
     supports_credentials=True)

# Define build directory
BUILD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'frontend', 'build')
STATIC_DIR = os.path.join(BUILD_DIR, 'static')

print(f"BUILD_DIR: {BUILD_DIR}")
print(f"STATIC_DIR: {STATIC_DIR}")

# Hardcoded users
USERS = {
    'samykmottaya@gmail.com': {'id': 1, 'name': 'Samy K Mottaya', 'password': 'Danger!123', 'role': 'admin'},
    'abs@gmail.com': {'id': 2, 'name': 'Muthu', 'password': 'Danger!123', 'role': 'user'},
    'test@example.com': {'id': 3, 'name': 'Test User', 'password': 'password123', 'role': 'user'}
}

@app.before_request
def before_request():
    # Add CORS headers to all responses
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Requested-With')
        response.headers.add('Access-Control-Allow-Credentials', 'true')
        response.headers.add('Access-Control-Max-Age', '86400')
        return response

@app.route('/login', methods=['POST', 'GET', 'OPTIONS'])
@app.route('/api/auth/login', methods=['POST', 'GET', 'OPTIONS'])
def login():
    """Simple login endpoint"""
    print(f"LOGIN REQUEST: {request.method} {request.url}")
    
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
    
    if request.method == 'GET':
        response = jsonify({'message': 'Login endpoint ready', 'users': list(USERS.keys())})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
    
    try:
        # Handle both JSON and form data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        email = data.get('email', '')
        password = data.get('password', '')
        
        print(f"LOGIN ATTEMPT: {email} / {password}")
        
        for user_email, user_data in USERS.items():
            if email == user_email and password == user_data['password']:
                print(f"LOGIN SUCCESS: {user_data['name']}")
                response = jsonify({
                    'success': True,
                    'token': f'token-{user_data["id"]}',
                    'user': {
                        'id': user_data['id'],
                        'name': user_data['name'],
                        'email': user_email,
                        'role': user_data['role']
                    }
                })
                response.headers.add('Access-Control-Allow-Origin', '*')
                response.headers.add('Access-Control-Allow-Credentials', 'true')
                return response
        
        print(f"LOGIN FAILED: Invalid credentials for {email}")
        response = jsonify({'success': False, 'error': 'Invalid credentials'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Credentials', 'true')
        return response, 401
        
    except Exception as e:
        print(f"LOGIN ERROR: {str(e)}")
        response = jsonify({'success': False, 'error': 'Login failed'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response, 500

@app.route('/register', methods=['POST', 'GET', 'OPTIONS'])
@app.route('/api/auth/register', methods=['POST', 'GET', 'OPTIONS'])
def register():
    """Simple register endpoint"""
    print(f"REGISTER REQUEST: {request.method} {request.url}")
    
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
    
    if request.method == 'GET':
        response = jsonify({'message': 'Register endpoint ready'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
    
    try:
        # Handle both JSON and form data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        name = data.get('name', '')
        email = data.get('email', '')
        password = data.get('password', '')
        
        print(f"REGISTER ATTEMPT: {name} / {email} / {password}")
        
        if not name or not email or not password:
            response = jsonify({'success': False, 'error': 'All fields are required'})
            response.headers.add('Access-Control-Allow-Origin', '*')
            return response, 400
        
        if email in USERS:
            response = jsonify({'success': False, 'error': 'User already exists'})
            response.headers.add('Access-Control-Allow-Origin', '*')
            return response, 400
        
        print(f"REGISTER SUCCESS: {name}")
        response = jsonify({'success': True, 'message': 'Registration successful'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Credentials', 'true')
        return response
        
    except Exception as e:
        print(f"REGISTER ERROR: {str(e)}")
        response = jsonify({'success': False, 'error': 'Registration failed'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response, 500

# Static file serving route
@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files from React build"""
    print(f"SERVING STATIC FILE: {filename}")
    print(f"STATIC_DIR: {STATIC_DIR}")
    print(f"FULL_PATH: {os.path.join(STATIC_DIR, filename)}")
    
    try:
        if os.path.exists(os.path.join(STATIC_DIR, filename)):
            print(f"STATIC FILE FOUND: {filename}")
            response = send_from_directory(STATIC_DIR, filename)
            response.headers.add('Access-Control-Allow-Origin', '*')
            return response
        else:
            print(f"STATIC FILE NOT FOUND: {filename}")
            return jsonify({'error': 'Static file not found'}), 404
    except Exception as e:
        print(f"ERROR SERVING STATIC FILE: {e}")
        return jsonify({'error': 'Server error'}), 500

# Serve React app - This should be the last route
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    """Serve React build files"""
    print(f"SERVING FRONTEND: {path}")
    print(f"BUILD_DIR: {BUILD_DIR}")
    
    try:
        # If path is empty or just '/', serve index.html
        if not path or path == '/':
            index_path = os.path.join(BUILD_DIR, 'index.html')
            print(f"SERVING INDEX: {index_path}")
            if os.path.exists(index_path):
                response = send_from_directory(BUILD_DIR, 'index.html')
                response.headers.add('Access-Control-Allow-Origin', '*')
                return response
            else:
                return jsonify({'error': 'index.html not found'}), 404
        
        # If it's a static file, let static route handle it
        if path.startswith('static/'):
            return serve_static(path[7:])  # Remove 'static/' prefix
        
        # If file exists in build directory, serve it
        full_path = os.path.join(BUILD_DIR, path)
        if os.path.exists(full_path):
            print(f"SERVING FILE: {full_path}")
            response = send_from_directory(BUILD_DIR, path)
            response.headers.add('Access-Control-Allow-Origin', '*')
            return response
        
        # Otherwise, serve index.html (for React Router)
        print(f"FALLBACK TO INDEX: {path}")
        response = send_from_directory(BUILD_DIR, 'index.html')
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
        
    except Exception as e:
        print(f"ERROR SERVING FRONTEND: {e}")
        return jsonify({'error': 'Server error'}), 500

if __name__ == '__main__':
    print("Starting Flask app with comprehensive static file serving...")
    print("Available endpoints:")
    print("  - POST /login")
    print("  - POST /api/auth/login")
    print("  - POST /register")
    print("  - POST /api/auth/register")
    print("  - GET / (React app)")
    print("  - GET /static/* (static files)")
    print()
    print(f"Build directory: {BUILD_DIR}")
    print(f"Static directory: {STATIC_DIR}")
    print()
    app.run(host='0.0.0.0', port=8000, debug=True)
