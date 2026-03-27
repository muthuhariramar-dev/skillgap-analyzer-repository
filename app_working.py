from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder=None)

# Most permissive CORS setting - allow everything
CORS(app, 
     origins=["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:8000", "http://127.0.0.1:3000", "*"],
     methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
     allow_headers=["Content-Type", "Authorization", "X-Requested-With"],
     supports_credentials=True)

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
    print(f"HEADERS: {dict(request.headers)}")
    
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Requested-With')
        response.headers.add('Access-Control-Allow-Credentials', 'true')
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
    print(f"HEADERS: {dict(request.headers)}")
    
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Requested-With')
        response.headers.add('Access-Control-Allow-Credentials', 'true')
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

# Serve React app and static files
@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files from React build"""
    build_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'frontend', 'build')
    static_dir = os.path.join(build_dir, 'static')
    
    print(f"SERVING STATIC FILE: {filename}")
    
    if os.path.exists(os.path.join(static_dir, filename)):
        response = send_from_directory(static_dir, filename)
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
    else:
        response = send_from_directory(build_dir, 'index.html')
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response, 404

# Serve React app - This should be the last route
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    """Serve React build files"""
    build_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'frontend', 'build')
    
    print(f"SERVING FRONTEND: {path}")
    
    if not path or path == '/':
        response = send_from_directory(build_dir, 'index.html')
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
    
    response = send_from_directory(build_dir, path)
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

if __name__ == '__main__':
    print("Starting Flask app with comprehensive CORS support...")
    print("Available endpoints:")
    print("  - POST /login")
    print("  - POST /api/auth/login")
    print("  - POST /register")
    print("  - POST /api/auth/register")
    print("  - GET / (React app)")
    print("  - GET /static/* (static files)")
    print()
    app.run(host='0.0.0.0', port=8000, debug=True)
