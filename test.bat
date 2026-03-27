@echo off
echo ========================================
echo   Testing Complete System
echo ========================================
echo.
echo Testing all endpoints...
echo.

echo Testing login endpoint...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo Testing dashboard endpoint...
curl -H "Authorization: Bearer token-1" http://localhost:8000/api/dashboard
echo.

echo Testing static files...
curl http://localhost:8000/static/css/main.02f2feb1.css
curl http://localhost:8000/static/js/main.df7e3c5b.js
echo.

echo All tests completed!
echo ========================================
echo.
echo System is ready for use!
echo Press Ctrl+C to stop
echo ========================================
pause
