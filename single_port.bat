@echo off
echo ========================================
echo   Single Port Solution - Frontend + Backend
echo ========================================
echo.
echo Building React app...
cd frontend
npm run build
echo.

echo Starting backend server...
cd ../backend
python app.py
echo.

echo ========================================
echo   Complete System Ready
echo ========================================
echo.
echo Frontend: http://localhost:8000
echo Backend API: http://localhost:8000/api/*
echo.
echo Press Ctrl+C to stop
echo ========================================
pause
