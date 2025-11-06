# Frida AVD Setup Tool

Automate Frida installation on Windows host and Android Virtual Device (AVD) setup with auto-startup configuration.

## 🚀 Features

- **Complete Automation**: One-command setup for Frida on host and AVD
- **Smart Detection**: Automatically detects AVDs, architectures, and versions
- **Auto-startup**: Configures frida-server to start automatically on AVD boot
- **Multiple Methods**: Uses multiple auto-startup methods for maximum compatibility
- **Comprehensive Validation**: Thorough testing of installation and connectivity
- **User-friendly CLI**: Intuitive command-line interface with helpful feedback

## 📋 Prerequisites

### Windows Host Requirements
- **Python 3.6+** with pip
- **Android SDK** with ADB in PATH
- **Administrator rights** (for some operations)

### AVD Requirements
- **Android Virtual Device** created and accessible via emulator
- **Root access** enabled in AVD settings
- **API Level 16+** (recommended: API 21+)

## 🛠️ Installation

### Option 1: Pre-built Executable (Recommended)
1. Download the latest release from [Releases](https://github.com/your-repo/frida-avd-setup/releases)
2. Extract to a folder
3. Run `frida-avd-setup.exe`

### Option 2: From Source
```bash
git clone https://github.com/your-repo/frida-avd-setup.git
cd frida-avd-setup
pip install -r requirements.txt
python src/main.py
```

### Option 3: Build Executable
```bash
# Windows
build.bat

# Linux/macOS
chmod +x build.sh
./build.sh
```

## 🎯 Quick Start

### Complete Setup (Recommended)
```bash
frida-avd-setup setup
```
This command will:
1. ✅ Check prerequisites on Windows host
2. ✅ Install Frida tools via pip
3. ✅ List available AVDs for selection
4. ✅ Start selected AVD if not running
5. ✅ Download appropriate frida-server binary
6. ✅ Install frida-server on AVD with root access
7. ✅ Configure auto-startup scripts
8. ✅ Validate complete installation

### Individual Commands

#### List Available AVDs
```bash
frida-avd-setup list-avds
```

#### Start an AVD
```bash
frida-avd-setup start-avd --avd "Pixel_4_API_30"
frida-avd-setup start-avd --headless  # Interactive selection
```

#### Install Frida on Host Only
```bash
frida-avd-setup install-host
frida-avd-setup install-host --force  # Force reinstall
```

#### Deploy Frida Server to AVD Only
```bash
frida-avd-setup deploy-server --avd "Pixel_4_API_30"
```

#### Setup Auto-startup Only
```bash
frida-avd-setup setup-auto-startup
frida-avd-setup setup-auto-startup --device-id emulator-5554
```

#### Validate Installation
```bash
frida-avd-setup validate
frida-avd-setup test-connection
```

#### Test Auto-startup (Reboots Device)
```bash
frida-avd-setup test-auto-startup
```

## 🔧 Configuration

### Auto-startup Methods
The tool tries multiple methods for maximum compatibility:

1. **Init.d Script** (`/system/etc/init.d/99frida`)
   - Traditional Linux-style startup script
   - Works on most Android versions
   - Highest compatibility

2. **Service Definition** (`/vendor/etc/init/frida.rc`)
   - Modern Android service definition
   - Property-triggered startup
   - Better integration with Android init system

3. **Property Trigger** (`/data/local/tmp/frida-trigger.sh`)
   - Custom property-based trigger
   - Fallback method
   - Most reliable for custom setups

### Configuration Files
- `config/default.yaml` - Default settings and timeouts
- `config/architectures.json` - Architecture mapping and compatibility

## 🧪 Architecture Support

| Architecture | Android ABI | Description |
|-------------|-------------|-------------|
| x86 | x86 | 32-bit x86 (Intel/AMD) |
| x86_64 | x86_64 | 64-bit x86 (Intel/AMD) |
| arm | armeabi-v7a | 32-bit ARM |
| arm64 | arm64-v8a | 64-bit ARM |

## 📊 Validation Tests

### Host Tests
- ✅ Python Frida module functionality
- ✅ frida-ps command availability  
- ✅ frida CLI tool functionality
- ✅ Version consistency between components

### Device Tests
- ✅ ADB connection and communication
- ✅ frida-server binary presence and permissions
- ✅ Binary execution compatibility
- ✅ Root access availability

### Connectivity Tests
- ✅ frida-server process running
- ✅ Frida connection from host to device
- ✅ Process enumeration functionality
- ✅ Basic script injection capability

### Auto-startup Tests
- ✅ Startup script presence and permissions
- ✅ Startup logs and execution traces
- ✅ Persistence after device reboot

## 🐛 Troubleshooting

### Common Issues

#### "ADB not found in PATH"
**Solution**: Install Android SDK and add platform-tools to PATH
```bash
# Add to PATH (Windows)
set PATH=%PATH%;C:\Users\%USERNAME%\AppData\Local\Android\Sdk\platform-tools

# Verify
adb version
```

#### "No AVDs found"
**Solution**: Create an AVD using Android Studio or avdmanager
```bash
# List system images
avdmanager list targets

# Create AVD
avdmanager create avd -n "TestAVD" -k "system-images;android-30;google_apis;x86_64"
```

#### "Root access failed"
**Solution**: Enable root in AVD settings
1. Start AVD from Android Studio
2. Settings → Developer Options → Root access → Apps and ADB
3. Restart AVD

#### "frida-server execution timeout"
**Possible causes**:
- Architecture mismatch (downloading wrong binary)
- SELinux restrictions
- Insufficient permissions

**Solution**:
```bash
# Check architecture
adb shell getprop ro.product.cpu.abi

# Manual installation
adb push frida-server-16.0.10-android-x86_64 /data/local/tmp/frida-server
adb shell chmod 755 /data/local/tmp/frida-server
adb shell /data/local/tmp/frida-server
```

#### "Auto-startup not working after reboot"
**Solution**: Check startup logs and methods
```bash
# Check logs
adb shell cat /data/local/tmp/frida-startup.log

# Manual startup script test
adb shell /system/etc/init.d/99frida start

# Check process
adb shell ps | grep frida
```

### Debug Mode
Enable verbose logging for detailed troubleshooting:
```bash
frida-avd-setup setup --verbose
```

## 🔧 Advanced Usage

### Custom Frida Version
```bash
frida-avd-setup deploy-server --avd "MyAVD" --version "16.0.10"
```

### Specific Architecture
```bash
frida-avd-setup deploy-server --avd "MyAVD" --arch "arm64"
```

### Multiple Devices
```bash
# List devices
adb devices

# Target specific device
frida-avd-setup setup --device-id emulator-5554
```

## 📝 Development

### Project Structure
```
frida-avd-setup/
├── src/                    # Source code
│   ├── main.py            # CLI application
│   ├── host_setup.py      # Host Frida installation
│   ├── avd_discovery.py   # AVD management
│   ├── frida_deployment.py # Server deployment
│   ├── auto_startup.py    # Auto-startup configuration
│   └── validation.py      # Installation validation
├── config/                # Configuration files
│   ├── default.yaml       # Default settings
│   └── architectures.json # Architecture mapping
├── scripts/               # Android startup scripts
│   └── android/           # Android-specific scripts
├── tests/                 # Unit tests
├── requirements.txt       # Python dependencies
├── setup.py              # Package setup
├── build.bat             # Windows build script
└── build.sh              # Linux/macOS build script
```

### Running Tests
```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

### Building from Source
```bash
# Install development dependencies
pip install -r requirements.txt
pip install pyinstaller

# Build executable
pyinstaller --onefile src/main.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Frida](https://frida.re/) - Dynamic instrumentation toolkit
- [Android Open Source Project](https://source.android.com/) - Android Virtual Device support
- [Click](https://click.palletsprojects.com/) - Python CLI framework

## 🔗 Related Tools

- [Frida](https://github.com/frida/frida) - Main Frida project
- [frida-tools](https://github.com/frida/frida-tools) - Frida command-line tools
- [Android Studio](https://developer.android.com/studio) - AVD management

---

**Made with ❤️ for the security research community**