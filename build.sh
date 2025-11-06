#!/bin/bash
# Build script for creating executable using PyInstaller (Linux/macOS)

echo "Building Frida AVD Setup Tool..."

# Check if virtual environment exists, create if not
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
pip install pyinstaller

# Create executable
echo "Creating executable with PyInstaller..."
pyinstaller \
    --onefile \
    --console \
    --name frida-avd-setup \
    --add-data "config:config" \
    --add-data "scripts:scripts" \
    --hidden-import frida \
    --hidden-import click \
    --hidden-import yaml \
    --hidden-import requests \
    src/main.py

# Copy additional files to dist
echo "Copying additional files..."
mkdir -p dist/config
mkdir -p dist/scripts

cp config/*.yaml dist/config/
cp config/*.json dist/config/
cp -r scripts/* dist/scripts/

# Create distribution package
echo "Creating distribution package..."
mkdir -p release

# Copy executable and files to release folder
cp dist/frida-avd-setup release/
cp -r dist/config release/
cp -r dist/scripts release/
cp README.md release/

echo "Build completed successfully!"
echo "Executable location: release/frida-avd-setup"