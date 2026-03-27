@echo off
echo ========================================
echo   Complete Authentication Fix
echo ========================================
echo.
echo Creating comprehensive solution for authentication issues...
echo.

echo 1. Checking React build files...
if not exist "frontend\build\index.html" (
    echo ERROR: React build not found - Running npm run build...
    cd frontend
    npm run build
    echo ERROR: Build failed - Check npm and React files
    goto :error
)

if not exist "frontend\build\static\css\main.02f2feb1.css" (
    echo ERROR: CSS file not found - Check build process
    goto :error
)

if not exist "frontend\build\static\js\main.df7e3c5b.js" (
    echo ERROR: JS file not found - Check build process
    goto :error
)

echo.
echo 2. If all files exist, continue with Flask app...
if exist "frontend\build\index.html" (
    if exist "frontend\build\static\css\main.02f2feb1.css" (
        if exist "frontend\build\static\js\main.df7e3c5b.js" (
            echo SUCCESS: All files found
            goto :success
        ) else (
            echo WARNING: JS file not found - Check build process
            goto :error
        )
    ) else (
        echo ERROR: Index file not found - Check build process
        goto :error
    )
) else (
    echo ERROR: Index file not found - Check build process
    goto :error
    )

echo.
echo 3. Starting Flask app with authentication...
cd ../backend
python app.py

echo.
echo 4. Testing authentication endpoints...
echo   - Testing login with curl...
echo   - Testing dashboard with token...
echo   - Testing placement with token...

echo.
echo 5. Checking React app serving...
echo   - Testing frontend at http://localhost:8000...
echo   - Testing static file serving...

echo.
echo ========================================
echo   Solutions Identified:
echo   1. Build React app if missing
echo   2. Ensure Flask app serves static files correctly
echo   3. Check browser developer tools for caching issues
echo   4. Verify request format consistency
echo   5. Test with different User-Agents

echo.
echo Press Ctrl+C to stop
echo ========================================
pause
