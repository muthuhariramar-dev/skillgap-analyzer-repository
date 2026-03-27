@echo off
echo ========================================
echo   Complete Authentication Debug
echo ========================================
echo.

echo 1. Testing all possible login endpoints...
echo.
echo Testing /login endpoint...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}" -v
echo.

echo Testing /api/auth/login endpoint...
curl -X POST http://localhost:8000/api/auth/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}" -v
echo.

echo 2. Testing all possible register endpoints...
echo.
echo Testing /register endpoint...
curl -X POST http://localhost:8000/register -H "Content-Type: application/json" -d "{\"name\": \"Test User\", \"email\": \"test@example.com\", \"password\": \"password123\"}" -v
echo.

echo Testing /api/auth/register endpoint...
curl -X POST http://localhost:8000/api/auth/register -H "Content-Type: application/json" -d "{\"name\": \"Test User\", \"email\": \"test@example.com\", \"password\": \"password123\"}" -v
echo.

echo 3. Testing CORS preflight requests...
echo.
echo Testing OPTIONS for /login...
curl -X OPTIONS http://localhost:8000/login -H "Origin: http://localhost:8000" -H "Access-Control-Request-Method: POST" -H "Access-Control-Request-Headers: Content-Type" -v
echo.

echo Testing OPTIONS for /api/auth/login...
curl -X OPTIONS http://localhost:8000/api/auth/login -H "Origin: http://localhost:8000" -H "Access-Control-Request-Method: POST" -H "Access-Control-Request-Headers: Content-Type" -v
echo.

echo 4. Testing with different request formats...
echo.
echo Testing with form data...
curl -X POST http://localhost:8000/api/auth/login -H "Content-Type: application/x-www-form-urlencoded" -d "email=samykmottaya@gmail.com&password=Danger!123" -v
echo.

echo 5. Testing static file serving...
echo.
echo Testing static CSS file...
curl -I http://localhost:8000/static/css/main.02f2feb1.css
echo.

echo Testing static JS file...
curl -I http://localhost:8000/static/js/main.df7e3c5b.js
echo.

echo 6. Testing React app serving...
echo.
echo Testing index.html...
curl -I http://localhost:8000/
echo.

echo ========================================
echo   Debug Complete
echo ========================================
echo.
echo Check the output above for:
echo 1. Which endpoints respond correctly
echo 2. CORS headers in OPTIONS requests
echo 3. Static file serving status
echo 4. Any error messages or status codes
echo.
echo Press Ctrl+C to stop
echo ========================================
pause
