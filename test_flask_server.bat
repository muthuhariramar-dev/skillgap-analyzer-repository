@echo off
echo ========================================
echo   Testing Flask Server Paths
echo ========================================
echo.

echo 1. Testing Flask server...
cd backend
python simple_server.py

echo.
echo 2. Checking paths...
echo    BUILD_DIR should be: C:\Users\User\Downloads\Skills-Gap-Analysis-with-Generative-AI-main\frontend\build
echo    STATIC_DIR should be: C:\Users\User\Downloads\Skills-Gap-Analysis-with-Generative-AI-main\frontend\build\static

echo.
echo 3. Testing static file serving...
echo    Testing: http://localhost:8000/static/css/main.25484958.css

echo.
echo 4. Results:
echo    If this returns 200, then paths are correct
echo    If this returns 404, then there's still a path issue

echo.
pause
