@echo off
echo Starting Frida AVD Setup Tool GUI...

REM Check if Python is available
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.6+ and try again
    pause
    exit /b 1
)

REM Try to install dependencies if they're missing
echo Checking dependencies...
python -c "import ttkbootstrap" > nul 2>&1
if %errorlevel% neq 0 (
    echo Installing GUI dependencies...
    pip install ttkbootstrap pillow darkdetect
)

REM Launch the GUI
cd /d "%~dp0"
python src\launcher.py

if %errorlevel% neq 0 (
    echo.
    echo GUI failed to start. Trying CLI fallback...
    python src\main.py
)

pause