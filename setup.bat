@echo off
echo ========================================
echo AI Resume Analyzer - Quick Setup
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.

echo Step 2: Activating virtual environment...
call venv\Scripts\activate
echo.

echo Step 3: Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo Step 4: Downloading spaCy model...
python -m spacy download en_core_web_sm
if %errorlevel% neq 0 (
    echo Warning: Failed to download spaCy model
    echo You may need to run this manually: python -m spacy download en_core_web_sm
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the application:
echo 1. Activate virtual environment: venv\Scripts\activate
echo 2. Run the app: python run.py
echo 3. Open browser: http://localhost:5000
echo.
echo Press any key to start the application now...
pause > nul

echo.
echo Starting application...
python run.py
