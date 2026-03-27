@echo off
echo ========================================
echo   Authentication Issue Diagnosis
echo ========================================
echo.
echo Testing login endpoint with curl (no User-Agent)...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo Testing login endpoint with curl (with User-Agent)...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo Testing login endpoint with curl (default User-Agent)...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo Testing login endpoint with curl (Chrome User-Agent)...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo Testing login endpoint with curl (Edge User-Agent)...
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0 (compatible; MSIE 10.0; Windows NT 10.0; Trident/6.0)" -d "{\"email\": \"samykmottaya@gmail.com\", \"password\": \"Danger!123\"}"
echo.

echo ========================================
echo   Diagnosis Complete
echo ========================================
echo.

echo If curl works but browser doesn't, the issue is likely:
echo 1. CORS configuration
echo 2. Frontend build files missing
echo 3. React app routing issues
echo 4. Browser cache issues
echo 5. Request format differences
echo.
echo Press Ctrl+C to stop
echo ========================================
pause
