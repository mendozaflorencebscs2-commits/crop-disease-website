@echo off
title AgriDiagnose Desktop Launcher
echo.
echo ========================================
echo    🌱 AgriDiagnose Desktop App
echo ========================================
echo.
echo Starting desktop application...
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python first.
    pause
    exit /b 1
)

REM Check if desktop app exists
if not exist "desktop_app.py" (
    echo ❌ desktop_app.py not found in current directory.
    echo Please make sure you're running this from the correct folder.
    pause
    exit /b 1
)

REM Launch the desktop application
echo 🚀 Launching AgriDiagnose Desktop...
python desktop_app.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ Failed to launch desktop application.
    echo Error code: %errorlevel%
    pause
) else (
    echo.
    echo ✅ Desktop application launched successfully!
    echo.
    echo 💡 The app window should open automatically.
    echo 💡 If it doesn't appear, check for error messages above.
    echo.
)

pause
