@echo off
echo ========================================
echo   Testing Continuous Requests
echo ========================================
echo.
echo Testing what's causing continuous endpoint calls...
echo.

echo Testing login endpoint with different user agents...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}" -A "Mozilla/5.0"
echo.

echo Testing with no User-Agent header...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo Testing with curl default User-Agent...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo Complete!
echo ========================================
pause
