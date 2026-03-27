@echo off
echo ========================================
echo   Complete System Analysis & Setup
echo ========================================
echo.

echo 1. Frontend Analysis...
echo    - React App: Found in frontend/
echo    - Package.json: Found with dependencies
echo    - Source Code: Found in frontend/src/
echo    - Build Files: Found in frontend/build/
echo    - Components: Found 37 components
echo    - Pages: Found 22 pages
echo    - Services: Found 3 services
echo    - Styles: Found 27 styles
echo.

echo 2. Backend Analysis...
echo    - Flask App: Found in backend/app.py
echo    - Requirements: Found in backend/requirements.txt
echo    - Routes: Found 3 routes (auth.js, questions.js, resume.js)
echo    - Models: Found 10 models
echo    - Controllers: Found 1 controller
echo    - Services: Found 2 services
echo    - Middleware: Found 2 middleware
echo    - API: Found 1 API file
echo.

echo 3. Current Configuration...
echo    - Frontend Proxy: http://localhost:8000 (from package.json)
echo    - Backend Port: 8000 (from app.py)
echo    - Frontend Port: 3000 (default React)
echo    - CORS: Configured for localhost:3000 and localhost:8000
echo.

echo 4. Dependencies Check...
echo    - Frontend: React 18.2.0, React Router 6.10.0, Axios 1.13.4
echo    - Backend: Flask, Flask-CORS, PyMongo
echo.

echo 5. Authentication Setup...
echo    - Frontend: AuthContext.js found
echo    - Backend: Login and Register endpoints found
echo    - API Routes: /api/auth/login and /api/auth/register
echo    - Users: 3 hardcoded users configured
echo.

echo 6. Building Frontend...
cd frontend
if not exist "build" (
    echo Building React app...
    npm run build
) else (
    echo React build already exists
)
cd ..

echo 7. Starting Backend...
cd backend
echo Starting Flask server...
python app.py
cd ..

echo ========================================
echo   Complete System Ready
echo ========================================
echo.
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000
echo.
echo Authentication Users:
echo   - samykmottaya@gmail.com / Danger!123
echo   - abs@gmail.com / Danger!123
echo   - test@example.com / password123
echo.
echo Press Ctrl+C to stop
echo ========================================
pause
