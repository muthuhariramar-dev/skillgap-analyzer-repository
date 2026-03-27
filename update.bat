@echo off
echo ========================================
echo   Building Frontend and Updating Backend
echo ========================================
echo.
echo Building React app...
cd frontend
npm run build
echo.

echo Updating Flask app to serve new build files...
cd ../backend
echo # Copy updated Flask app
copy app.py app.py.bak
echo # Copy updated Flask app
copy app_updated.py app.py
echo # Remove old backup
del app.py.bak
echo.

echo Restarting backend with updated app...
cd ../backend
python app.py
echo.

echo ========================================
echo   Complete Setup Finished
echo ========================================
echo.
echo Frontend built and backend updated successfully!
echo.
echo Run 'start.bat' to start the complete system
echo Press Ctrl+C to stop
echo ========================================
pause
