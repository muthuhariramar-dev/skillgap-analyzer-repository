@echo off
echo ========================================
echo   Frontend on Port 3000 + Backend on Port 8000
echo ========================================
echo.

echo 1. Starting React frontend on port 3000...
start "React Frontend" cmd /k "cd frontend && npm start"
echo.

echo 2. Starting Flask backend on port 8000...
start "Flask Backend" cmd /k "cd backend && python app.py"
echo.

echo 3. Waiting for servers to start...
timeout /t 10 /nobreak > nul
echo.

echo 4. Testing frontend...
echo   Frontend: http://localhost:3000
echo   Backend: http://localhost:8000
echo.

echo 5. Testing API endpoints...
echo   Testing login: curl -X POST http://localhost:8000/api/auth/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo   Testing register: curl -X POST http://localhost:8000/api/auth/register -H "Content-Type: application/json" -d "{\"name\": \"Test User\", \"email\": \"test@example.com\", \"password\": \"password123\"}"
echo.

echo ========================================
echo   Complete System Ready
echo ========================================
echo.
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000
echo.
echo Press Ctrl+C in each window to stop servers
echo ========================================
pause
