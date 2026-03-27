@echo off
echo ========================================
echo   React Build Verification
echo ========================================
echo.
echo Checking if React build exists...
if exist "frontend\build\index.html" (
    echo React build exists: YES
) else (
    echo React build exists: NO - Building first...
    cd frontend
    npm run build
)
echo.

echo Checking static files...
if exist "frontend\build\static\css\main.02f2feb1.css" (
    echo CSS file exists: YES
) else (
    echo CSS file exists: NO
)

if exist "frontend\build\static\js\main.df7e3c5b.js" (
    echo JS file exists: YES
) else (
    echo JS file exists: NO
)

echo ========================================
echo   Verification Complete
echo ========================================
pause
