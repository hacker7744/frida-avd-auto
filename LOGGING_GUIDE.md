# Activity Logging System

## Overview
The Frida AVD Setup Tool now includes comprehensive activity logging that tracks all operations, commands, errors, and performance metrics in detailed log files.

## Features

### 📝 **Detailed Log Files**
- **Rotating Logs**: Maximum 10MB per file, 5 backup files kept
- **Session-Based**: Each run creates a unique session with timestamped logs
- **Component Logs**: Separate log files for different modules
- **Latest Log**: Symlink/copy to `latest.log` for easy access

### 🎨 **Colored Console Output**
- **DEBUG**: Cyan
- **INFO**: Green  
- **WARNING**: Yellow
- **ERROR**: Red
- **CRITICAL**: Magenta

### 📊 **Comprehensive Tracking**
- ✅ All CLI commands
- ✅ GUI operations  
- ✅ Backend module activities
- ✅ System commands execution
- ✅ Error stacktraces
- ✅ Performance metrics
- ✅ Session summaries

## Log File Locations

### Default Location
```
c:\frida-avd-setup\logs\
```

### Log Files Created

1. **Main Application Log**
   ```
   frida_avd_setup_20251022_143052.log
   ```
   - Contains all application activities
   - Full debug information
   - Session start/end markers

2. **Component Logs** (when used)
   ```
   host_setup_20251022_143052.log
   frida_deployment_20251022_143052.log
   ssl_bypass_20251022_143052.log
   ```
   - Module-specific activities
   - Detailed operation logs
   - Component errors

3. **Latest Log Symlink**
   ```
   latest.log
   ```
   - Always points to most recent session
   - Quick access for debugging

## Log Format

### File Log Format
```
[2025-10-22 14:30:52] [INFO    ] [frida_avd_setup] [setup:145] - Activity: Setup Command Started | verbose=False | command=setup
[2025-10-22 14:30:53] [DEBUG   ] [frida_avd_setup.host_setup] [check_prerequisites:87] - Checking Android SDK
[2025-10-22 14:30:54] [ERROR   ] [frida_avd_setup] [bypass_ssl:702] - Error Type: ConnectionError
```

**Format:** `[timestamp] [level] [logger_name] [function:line] - message`

### Console Log Format
```
[INFO] Activity: Setup Command Started | verbose=False | command=setup
[DEBUG] Checking Android SDK
[ERROR] Error Type: ConnectionError
```

**Format:** `[level] message` (colored by level)

## Usage Examples

### CLI Logging

All CLI commands are automatically logged:

```bash
# Run any command
python src/main.py setup

# Check logs
type logs\latest.log

# View specific session
type logs\frida_avd_setup_20251022_143052.log
```

### GUI Logging

The GUI automatically logs all operations:

```bash
# Launch GUI
python src/launcher.py

# All clicks, operations logged to:
# logs/gui_20251022_143052.log
# logs/frida_avd_setup_20251022_143052.log
```

### Programmatic Logging

Use the logging API in custom code:

```python
from logger_config import (
    init_logging,
    get_logger,
    log_activity,
    log_command,
    log_error,
    log_section_start,
    log_section_end
)

# Initialize (done once at startup)
activity_logger = init_logging()

# Get component logger
logger = get_logger("my_module")
logger.info("Module started")

# Log structured activity
log_activity("User Action", {
    "action": "button_click",
    "button": "Deploy Frida",
    "success": True
})

# Log command execution
log_command("adb devices", success=True)

# Log section
log_section_start("Complete Setup")
# ... do work ...
log_section_end("Complete Setup", success=True)

# Log errors with context
try:
    risky_operation()
except Exception as e:
    log_error(e, context="risky_operation")
```

## What Gets Logged

### ✅ Automatically Logged

#### CLI Commands
- `setup` - Complete setup process
- `list-avds` - AVD listing
- `deploy-frida` - Frida deployment
- `enable-auto-start` - Auto-startup configuration
- `disable-auto-start` - Auto-startup removal
- `test-connection` - Frida connection test
- `list-apps` - Installed packages
- `bypass-ssl` - SSL certificate pinning bypass
- `save-bypass-script` - Script generation

#### GUI Operations
- Window initialization
- Tab switches
- Button clicks
- Device selection
- AVD operations
- Frida deployment
- SSL bypass operations
- Status updates

#### Backend Activities
- Prerequisite checks
- Frida installation
- AVD discovery
- Device connection
- Script deployment
- Auto-startup configuration
- SSL bypass execution
- Validation tests

#### System Operations
- ADB commands
- Emulator commands
- File operations
- Network operations
- Process spawning

#### Errors
- Exception type
- Error message
- Full stack trace
- Context information
- Line numbers

### 📊 Performance Metrics

Duration tracking for:
- Complete setup time
- Frida deployment time
- AVD startup time
- Connection establishment
- Script injection time

**Format:**
```
[DEBUG] Activity: Performance Metric | operation=Frida Deployment | duration_seconds=2.341 | duration_formatted=2.34s
```

## Session Information

### Session Start
```
================================================================================
Frida AVD Setup Tool - Session Started
Session ID: 20251022_143052
Timestamp: 2025-10-22 14:30:52
Log Directory: C:\frida-avd-setup\logs
================================================================================
```

### Session End
```
================================================================================
Session Summary
--------------------------------------------------------------------------------
session_id: 20251022_143052
start_time: 2025-10-22 14:30:52
duration: 5m 23s
log_directory: C:\frida-avd-setup\logs
log_files:
  - frida_avd_setup_20251022_143052.log
  - host_setup_20251022_143052.log
  - frida_deployment_20251022_143052.log
================================================================================
Frida AVD Setup Tool - Session Ended
================================================================================
```

## Log Levels

### DEBUG (Most Verbose)
- Function entry/exit
- Variable values
- Detailed operations
- Performance metrics
- Internal state

**When to use:** Development, troubleshooting, debugging

### INFO (Default)
- Normal operations
- User actions
- Command execution
- Status updates
- Success messages

**When to use:** Normal operation tracking

### WARNING
- Deprecated features
- Non-critical issues
- Potential problems
- Configuration warnings

**When to use:** Issues that don't stop execution

### ERROR
- Operation failures
- Connection errors
- File errors
- Command failures

**When to use:** Failed operations, recoverable errors

### CRITICAL
- Application crashes
- Unrecoverable errors
- Data corruption
- System failures

**When to use:** Fatal errors requiring immediate attention

## Configuration

### Change Log Level

**CLI:**
```bash
# Verbose mode (DEBUG level)
python src/main.py --verbose setup

# Normal mode (INFO level)
python src/main.py setup
```

**Programmatic:**
```python
import logging
from logger_config import init_logging

# DEBUG level
activity_logger = init_logging(log_level=logging.DEBUG)

# INFO level (default)
activity_logger = init_logging(log_level=logging.INFO)

# WARNING level
activity_logger = init_logging(log_level=logging.WARNING)
```

### Change Log Directory

```python
from logger_config import init_logging

# Custom directory
activity_logger = init_logging(log_dir="D:\\my_logs")

# Default: c:\frida-avd-setup\logs\
activity_logger = init_logging()
```

### Disable Console Output

```python
import logging
from logger_config import get_logger

logger = get_logger("my_module")

# Remove console handler
for handler in logger.handlers[:]:
    if isinstance(handler, logging.StreamHandler):
        logger.removeHandler(handler)
```

## Troubleshooting Logs

### Finding Errors

**PowerShell:**
```powershell
# Find all errors in latest log
Select-String -Path "logs\latest.log" -Pattern "ERROR|CRITICAL"

# Count errors by type
(Select-String -Path "logs\latest.log" -Pattern "ERROR").Count

# Get last 20 error lines
Select-String -Path "logs\latest.log" -Pattern "ERROR" | Select-Object -Last 20
```

**Command Prompt:**
```cmd
# Find errors
findstr /C:"ERROR" /C:"CRITICAL" logs\latest.log

# View end of log
powershell -Command "Get-Content logs\latest.log -Tail 50"
```

### Analyzing Performance

```powershell
# Find all performance metrics
Select-String -Path "logs\latest.log" -Pattern "Performance Metric"

# Find slow operations (>5 seconds)
Select-String -Path "logs\latest.log" -Pattern "duration_seconds=[5-9]\.|duration_seconds=[0-9]{2,}\."
```

### Tracking Specific Operation

```powershell
# Track SSL bypass operations
Select-String -Path "logs\latest.log" -Pattern "SSL Bypass|bypass_ssl"

# Track Frida deployment
Select-String -Path "logs\latest.log" -Pattern "Frida Deployment|deploy.*frida"
```

## Log Rotation

### Automatic Rotation
- Triggers when log file reaches 10MB
- Renames current log to `.log.1`
- Previous backups renamed `.log.2`, `.log.3`, etc.
- Keeps 5 backup files maximum
- Oldest backups deleted automatically

### Manual Cleanup

```powershell
# Delete logs older than 7 days
Get-ChildItem logs\*.log | Where-Object {$_.LastWriteTime -lt (Get-Date).AddDays(-7)} | Remove-Item

# Delete all logs except latest
Get-ChildItem logs\*.log | Where-Object {$_.Name -ne "latest.log"} | Remove-Item

# Compress old logs
Get-ChildItem logs\*.log | Where-Object {$_.LastWriteTime -lt (Get-Date).AddDays(-1)} | Compress-Archive -DestinationPath "logs\archive_$(Get-Date -Format 'yyyyMMdd').zip"
```

## Best Practices

### ✅ DO:
- Check logs after errors occur
- Keep logs from failed operations for analysis
- Use `--verbose` flag when troubleshooting
- Review session summaries for overview
- Archive important logs before cleanup
- Use structured logging with details dict

### ❌ DON'T:
- Log sensitive information (passwords, tokens)
- Leave DEBUG logging on in production
- Delete logs immediately after failure
- Ignore WARNING messages
- Modify logs manually (corrupts format)

## Privacy & Security

### What's NOT Logged:
- Passwords
- API keys
- Tokens
- Personal information
- Sensitive device data

### What IS Logged:
- Command names (not sensitive args)
- File paths (public info)
- Device IDs (emulator IDs only)
- Package names
- Error messages
- Performance metrics
- Operation results

## Integration Examples

### Add Logging to New Module

```python
# my_new_module.py
from logger_config import get_logger

class MyNewFeature:
    def __init__(self):
        self.logger = get_logger("my_new_feature")
        self.logger.info("MyNewFeature initialized")
    
    def do_something(self, param):
        self.logger.debug(f"do_something called with param={param}")
        
        try:
            result = perform_operation(param)
            self.logger.info(f"Operation successful: {result}")
            return result
        except Exception as e:
            self.logger.error(f"Operation failed: {e}", exc_info=True)
            raise
```

### Add Logging to GUI Button

```python
def on_button_click(self):
    from logger_config import log_activity
    
    log_activity("Button Click", {
        "button": "Deploy Frida",
        "avd": self.selected_avd,
        "timestamp": datetime.now().isoformat()
    })
    
    # ... existing button logic ...
```

### Add Performance Tracking

```python
from time import time
from logger_config import log_performance

def slow_operation():
    start_time = time()
    
    # ... do work ...
    
    duration = time() - start_time
    log_performance("Slow Operation", duration, {
        "items_processed": 100,
        "success_rate": "95%"
    })
```

## FAQ

**Q: Where are logs stored?**  
A: `c:\frida-avd-setup\logs\` by default

**Q: How long are logs kept?**  
A: Forever, until manually deleted or rotated out (5 backup files kept)

**Q: Can I disable logging?**  
A: Logging is core to the app, but you can disable console output

**Q: Are logs sent anywhere?**  
A: No, all logs are local only

**Q: What if logs folder is full?**  
A: Logs rotate automatically at 10MB per file, keeping only 5 backups

**Q: Can I view logs in real-time?**  
A: Yes, use: `Get-Content logs\latest.log -Wait` (PowerShell)

**Q: How do I share logs for support?**  
A: Zip the relevant session log file and share it

**Q: Do logs affect performance?**  
A: Minimal impact, async file writing used

## Support

For issues with logging:
1. Check `logs\latest.log` for errors
2. Verify logs directory exists and is writable
3. Check disk space (logs require space)
4. Review this documentation
5. Check file permissions on logs folder

## Version History

- **v1.0.0** (2025-10-22)
  - Initial logging system
  - Rotating file handlers
  - Colored console output
  - Session-based tracking
  - Component-specific loggers
  - Performance metrics
  - Activity tracking
  - Error logging with stack traces
  - Session summaries
