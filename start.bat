@echo off
echo ========================================
echo Wafid Medical Status Checker
echo ========================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo Virtual environment not found!
    echo Please run install.bat first.
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Starting application...
echo.
echo The application will open in your browser at:
echo http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app.py

pause
