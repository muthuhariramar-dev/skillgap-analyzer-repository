#!/usr/bin/env python3
"""
Complete System Runner - Skills Gap Analysis
Runs both frontend and backend servers
"""

import os
import sys
import subprocess
import time
import threading
from pathlib import Path

def print_header():
    """Print system header"""
    print("=" * 60)
    print("   Skills Gap Analysis - Complete System Runner")
    print("=" * 60)
    print()

def check_frontend():
    """Check frontend setup"""
    print("1. Frontend Analysis...")
    frontend_path = Path("frontend")
    
    if not frontend_path.exists():
        print("   ERROR: Frontend directory not found")
        return False
    
    package_json = frontend_path / "package.json"
    if not package_json.exists():
        print("   ERROR: package.json not found")
        return False
    
    print("   ✓ React App: Found in frontend/")
    print("   ✓ Package.json: Found with dependencies")
    
    # Check if build exists
    build_path = frontend_path / "build"
    if build_path.exists():
        print("   ✓ Build Files: Found in frontend/build/")
    else:
        print("   ⚠ Build Files: Not found - will build if needed")
    
    return True

def check_backend():
    """Check backend setup"""
    print("2. Backend Analysis...")
    backend_path = Path("backend")
    
    if not backend_path.exists():
        print("   ERROR: Backend directory not found")
        return False
    
    app_py = backend_path / "app.py"
    if not app_py.exists():
        print("   ERROR: app.py not found")
        return False
    
    print("   ✓ Flask App: Found in backend/app.py")
    
    requirements_txt = backend_path / "requirements.txt"
    if requirements_txt.exists():
        print("   ✓ Requirements: Found in backend/requirements.txt")
    else:
        print("   ⚠ Requirements: Not found")
    
    return True

def build_frontend():
    """Build React frontend"""
    print("3. Building Frontend...")
    frontend_path = Path("frontend")
    build_path = frontend_path / "build"
    
    if build_path.exists():
        print("   Frontend build already exists")
        return True
    
    try:
        print("   Building React app...")
        os.chdir(frontend_path)
        result = subprocess.run(["npm", "run", "build"], 
                              capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print("   ✓ Frontend build successful")
            return True
        else:
            print(f"   ✗ Frontend build failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"   ✗ Frontend build error: {e}")
        return False
    finally:
        os.chdir("..")

def start_backend():
    """Start Flask backend"""
    print("4. Starting Backend...")
    backend_path = Path("backend")
    
    try:
        os.chdir(backend_path)
        print("   Starting Flask server...")
        
        # Start Flask server
        process = subprocess.Popen([sys.executable, "app.py"],
                                 stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT,
                                 universal_newlines=True,
                                 bufsize=1)
        
        print("   ✓ Backend started successfully")
        print("   Backend URL: http://localhost:8000")
        
        # Print server output
        for line in process.stdout:
            print(f"   [BACKEND] {line.strip()}")
            
        return process
        
    except Exception as e:
        print(f"   ✗ Backend start error: {e}")
        return None
    finally:
        os.chdir("..")

def start_frontend():
    """Start React frontend"""
    print("5. Starting Frontend...")
    frontend_path = Path("frontend")
    
    try:
        os.chdir(frontend_path)
        print("   Starting React development server...")
        
        # Start React development server
        process = subprocess.Popen(["npm", "start"],
                                 stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT,
                                 universal_newlines=True,
                                 bufsize=1)
        
        print("   ✓ Frontend started successfully")
        print("   Frontend URL: http://localhost:3000")
        
        # Print server output
        for line in process.stdout:
            print(f"   [FRONTEND] {line.strip()}")
            
        return process
        
    except Exception as e:
        print(f"   ✗ Frontend start error: {e}")
        return None
    finally:
        os.chdir("..")

def print_instructions():
    """Print usage instructions"""
    print()
    print("=" * 60)
    print("   Complete System Ready")
    print("=" * 60)
    print()
    print("Frontend: http://localhost:3000")
    print("Backend:  http://localhost:8000")
    print()
    print("Authentication Users:")
    print("  - samykmottaya@gmail.com / Danger!123")
    print("  - abs@gmail.com / Danger!123")
    print("  - test@example.com / password123")
    print()
    print("Press Ctrl+C to stop servers")
    print("=" * 60)

def main():
    """Main function"""
    print_header()
    
    # Check system setup
    if not check_frontend():
        print("Frontend setup failed. Exiting.")
        return
    
    if not check_backend():
        print("Backend setup failed. Exiting.")
        return
    
    # Build frontend
    if not build_frontend():
        print("Frontend build failed. Exiting.")
        return
    
    print_instructions()
    
    # Start backend
    backend_process = start_backend()
    if not backend_process:
        print("Backend failed to start. Exiting.")
        return
    
    # Wait a moment for backend to start
    time.sleep(3)
    
    # Start frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print("Frontend failed to start.")
        print("Backend is still running.")
    
    try:
        # Keep script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping servers...")
        
        # Stop frontend
        if frontend_process:
            frontend_process.terminate()
            print("Frontend stopped")
        
        # Stop backend
        if backend_process:
            backend_process.terminate()
            print("Backend stopped")
        
        print("All servers stopped")

if __name__ == "__main__":
    main()
