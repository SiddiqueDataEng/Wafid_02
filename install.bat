@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Wafid Medical Status Checker - Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found. Downloading and installing Python...
    echo.
    
    REM Download Python installer
    echo Downloading Python 3.7.17...
    powershell -Command "& {Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.7.17/python-3.7.17-amd64.exe' -OutFile 'python_installer.exe'}"
    
    if exist python_installer.exe (
        echo Installing Python...
        start /wait python_installer.exe /quiet InstallAllUsers=1 PrependPath=1 Include_test=0
        del python_installer.exe
        
        echo Python installed. Please restart this script.
        pause
        exit /b 0
    ) else (
        echo Failed to download Python installer.
        echo Please download and install Python manually from: https://www.python.org/downloads/
        pause
        exit /b 1
    )
)

echo Python found:
python --version
echo.

REM Check if venv exists
if exist "venv" (
    echo Virtual environment already exists.
) else (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Failed to create virtual environment.
        pause
        exit /b 1
    )
    echo Virtual environment created successfully.
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing required packages...
pip install Flask>=2.0.0,<3.0.0 pandas>=1.1.0,<2.0.0 selenium>=3.141.0,<4.0.0 webdriver-manager>=3.8.0 openpyxl>=3.0.0,<4.0.0 schedule>=1.1.0 Werkzeug>=2.0.0,<3.0.0

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo.
echo Creating necessary directories...
if not exist "uploads" mkdir uploads
if not exist "results" mkdir results
if not exist "data" mkdir data
if not exist "static\css" mkdir static\css
if not exist "templates" mkdir templates

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Virtual environment created and activated.
echo All dependencies installed successfully.
echo.
echo To start the application, run: start.bat
echo.
pause
