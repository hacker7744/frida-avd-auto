@echo off
REM Build script for creating Windows executable using PyInstaller
REM This script creates a standalone executable for Windows

echo Building Frida AVD Setup Tool...

REM Check if virtual environment exists, create if not
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
pip install pyinstaller

REM Create executable
echo Creating executable with PyInstaller...
pyinstaller ^
    --onefile ^
    --console ^
    --name frida-avd-setup ^
    --add-data "config;config" ^
    --add-data "scripts;scripts" ^
    --add-data "src\host_setup.py;." ^
    --add-data "src\avd_discovery.py;." ^
    --add-data "src\frida_deployment.py;." ^
    --add-data "src\auto_startup.py;." ^
    --add-data "src\validation.py;." ^
    --hidden-import frida ^
    --hidden-import click ^
    --hidden-import yaml ^
    --hidden-import requests ^
    --hidden-import colorama ^
    --hidden-import tqdm ^
    --hidden-import psutil ^
    src\main.py

REM Copy additional files to dist
echo Copying additional files...
if not exist "dist\config" mkdir "dist\config"
if not exist "dist\scripts" mkdir "dist\scripts"

copy "config\*.yaml" "dist\config\"
copy "config\*.json" "dist\config\"
xcopy "scripts" "dist\scripts" /E /I /Y

REM Create distribution package
echo Creating distribution package...
if not exist "release" mkdir "release"

REM Copy executable and files to release folder
copy "dist\frida-avd-setup.exe" "release\"
xcopy "dist\config" "release\config" /E /I /Y
xcopy "dist\scripts" "release\scripts" /E /I /Y
copy "README.md" "release\"

echo Build completed successfully!
echo Executable location: release\frida-avd-setup.exe

pause