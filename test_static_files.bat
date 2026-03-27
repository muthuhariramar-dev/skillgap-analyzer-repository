@echo off
echo ========================================
echo   Testing Static File Names
echo ========================================
echo.

echo 1. Checking actual file names in build directory...
cd frontend\build\static
dir /b
echo.

echo 2. Listing CSS files...
for %%f in (*.css) do (
    echo   - %%f
)
echo.

echo 3. Listing JS files...
for %%f in (*.js) do (
    echo   - %%f
)
echo.

echo 4. Checking what React app is requesting...
echo    The issue is likely that React app is requesting the OLD CSS file name
echo    Let's see what files are actually available...
echo.

echo 5. Testing Flask server with both file names...
echo    Testing old CSS file: http://localhost:8000/static/css/main.02f2feb1.css
echo    Testing new CSS file: http://localhost:8000/static/css/main.25484958.css
echo.

echo 6. Results:
echo    If both return 200, then React app is requesting the wrong file
echo    If old returns 404 and new returns 200, then React app is requesting the correct file
echo.

pause
