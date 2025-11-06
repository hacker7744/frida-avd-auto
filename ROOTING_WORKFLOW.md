# Rooting Workflow Integration

## Overview

The Frida AVD Setup Tool now includes comprehensive automatic rooting functionality with proper device restart handling in both CLI and GUI modes.

## Key Features

### 1. Automatic Root Detection
- Checks if device is already rooted using `su` command
- Attempts `adb root` for emulator devices
- Provides fallback to `/data/local/tmp` for non-rooted devices

### 2. Automatic Rooting Process
When a device is not rooted and `enable_auto_root=True`:
1. Downloads `rootAVD` tool automatically
2. Extracts and runs rootAVD on the target AVD
3. Handles AVD restart after rooting process
4. Waits for device to come back online
5. Verifies root access is working

### 3. Device Restart Handling
The critical improvement addresses the user's concern:
> "at this place it should wait for device to get restarted.. it should not go ahead without until the device is up again"

**Implementation:**
- Detects when rootAVD has restarted the device
- Waits up to 2 minutes for device to come back online
- Continuously checks ADB device list
- Updates device ID if it changes after restart
- Only proceeds with Frida deployment after device is fully ready

## Workflow Sequence

### GUI Workflow (`main_window_simple.py`)
1. **Root Access Check** (Progress: 20%)
   - `_enable_root_access()` called first
   - Includes automatic rooting if needed
   - Handles device restart detection

2. **Device Restart Wait** (Progress: 20-40%)
   - Waits for device to come back online
   - Updates progress bar during wait
   - Logs wait status to user

3. **Architecture Detection** (Progress: 50%)
   - Only after device is confirmed online

4. **Frida Server Download** (Progress: 70%)
   - Downloads appropriate binary

5. **Frida Server Installation** (Progress: 90%)
   - Push binary and set permissions

6. **Frida Server Startup** (Progress: 100%)
   - Start server with root privileges

### CLI Workflow (`main.py`)
- Same sequence as GUI but with console output
- Uses `click.echo()` for user feedback
- Handles both `setup` and `deploy_server` commands

## Code Changes

### 1. Enhanced GUI Deployment (`deploy_frida_server`)
```python
# Step 1: Check and enable root access first
root_success, root_message = self.frida_deployment._enable_root_access(device_id)

# Check if device was restarted
device_restarted = ("rooted successfully and restarted" in root_message or 
                   "AVD restarted successfully" in root_message)

if device_restarted:
    # Wait for device to come back online
    # Update progress and logs during wait
    # Get new device ID after restart
```

### 2. Enhanced CLI Deployment
```python
# Same logic as GUI but with CLI feedback
click.echo("🔄 Device was restarted after rooting. Waiting for device to come online...")
# Wait loop with progress indicators
click.echo(f"⏳ Still waiting... ({waited_time}s)")
```

### 3. Rooting Infrastructure (`frida_deployment.py`)
- `_enable_root_access()`: Main root enabling method
- `_auto_root_device()`: Downloads and runs rootAVD
- `_restart_avd_after_root()`: Handles AVD restart
- `_check_root_with_su()`: Verifies root access

## Testing

### Test Script (`test_rooting_workflow.py`)
Comprehensive test that:
1. Checks initial root status
2. Attempts rooting process
3. Handles device restart
4. Verifies final root status
5. Tests device functionality

### Usage
```bash
python test_rooting_workflow.py
```

## Error Handling

### Device Restart Timeout
- Maximum wait time: 2 minutes
- Fallback: User notification to check AVD manually
- Graceful failure with clear error messages

### Rooting Failures
- Auto-root disabled: Uses `/data/local/tmp` fallback
- Auto-root failed: Clear error message with suggestions
- Root verification failed: Detailed diagnostics

### ADB Connection Issues
- Retry logic for device detection
- Device ID updates after restart
- Connection validation before proceeding

## User Experience Improvements

### 1. Progress Feedback
- GUI: Real-time progress bar and log viewer
- CLI: Step-by-step console output with emojis
- Clear indication of what's happening during waits

### 2. Transparent Process
- User sees exactly what rooting steps are taken
- Clear messages about device restarts
- Wait times are communicated and justified

### 3. Graceful Fallbacks
- Non-rooted operation when rooting fails
- Alternative installation paths
- Clear guidance on manual intervention

## Benefits

1. **Reliability**: No more failed deployments due to device restarts
2. **User Experience**: Clear feedback during potentially long operations  
3. **Robustness**: Handles various rooting scenarios gracefully
4. **Consistency**: Same behavior between CLI and GUI
5. **Transparency**: Users understand what's happening and why

## Future Enhancements

1. **Progress Estimation**: More accurate time estimates for rooting process
2. **Root Method Selection**: Allow users to choose rooting method
3. **Persistent Root**: Options for persistent vs temporary rooting
4. **Advanced Diagnostics**: More detailed root failure analysis