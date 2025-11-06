# Status Panel Update Fix

## Issue
The Device Information panel in the GUI was not getting updated when:
1. User selects an AVD from the dropdown
2. AVD is started
3. Frida server is deployed
4. Complete Setup is run

The status panel showed:
- ❌ Status: Disconnected
- Architecture: Unknown  
- API Level: Unknown
- 🔴 Server: Not running
- Version: Unknown

## Root Cause
The status panel update methods were not being called with the proper AVD information after these operations:
1. `on_avd_selected()` was calling `update_device_info()` without passing AVD info
2. `refresh_avds()` was not updating status for selected AVD
3. `deploy_frida_server()` was not updating Frida server status
4. `complete_setup()` was not updating Frida server status

## Solution Implemented

### 1. Enhanced `on_avd_selected()` Method
**File**: `src/gui/main_window_simple.py` (lines 601-613)

**Before**:
```python
def on_avd_selected(self, event):
    selection = self.avd_var.get()
    if selection and selection != "Select AVD...":
        avd_name = selection.split(" (")[0]
        self.selected_avd = avd_name
        self.log_viewer.add_log(f"📱 Selected AVD: {avd_name}", "INFO")
        self.status_panel.update_device_info(avd_name)  # No info passed!
        self.update_status()
```

**After**:
```python
def on_avd_selected(self, event):
    selection = self.avd_var.get()
    if selection and selection != "Select AVD...":
        avd_name = selection.split(" (")[0]
        self.selected_avd = avd_name
        self.log_viewer.add_log(f"📱 Selected AVD: {avd_name}", "INFO")
        
        # Get full AVD info to update status panel
        avds = self.avd_manager.list_avds()
        selected_avd_info = next((avd for avd in avds if avd['name'] == avd_name), None)
        
        if selected_avd_info:
            self.status_panel.update_device_info(avd_name, selected_avd_info)
        else:
            self.status_panel.update_device_info(avd_name)
        
        self.update_status()
```

**Impact**: Now when user selects an AVD, the status panel shows:
- ✅ Status: Running/Disconnected (actual status)
- Architecture: x86_64/arm64-v8a (actual architecture)
- API Level: 30/31/etc (actual API level)

### 2. Added `update_frida_status()` Method to SimpleStatusPanel
**File**: `src/gui/main_window_simple.py` (lines 107-115)

**New Method**:
```python
def update_frida_status(self, running: bool, version: Optional[str] = None):
    """Update Frida server status display"""
    if running:
        self.server_indicator.config(text="🟢")
        self.server_label.config(text="Server: Running")
    else:
        self.server_indicator.config(text="🔴")
        self.server_label.config(text="Server: Not running")
    
    if version:
        self.version_label.config(text=f"Version: {version}")
```

**Purpose**: Provides a clean API to update the Frida server status in the GUI

### 3. Updated `deploy_frida_server()` to Update Status Panel
**File**: `src/gui/main_window_simple.py` (lines 860-868)

**Added**:
```python
# Step 6: Start frida-server
self.root.after(0, lambda: self.log_viewer.add_log("🚀 Starting frida-server...", "INFO"))
success, message = self.frida_deployment.start_frida_server(device_id)
if success:
    self.root.after(0, lambda: self.log_viewer.add_log(f"✅ {message}", "SUCCESS"))
    self.root.after(0, lambda: self.log_viewer.add_log("🎉 Frida server deployment completed successfully!", "SUCCESS"))
    # Update status panel to show frida-server is running
    self.root.after(0, lambda v=version: self.status_panel.update_frida_status(True, v))  # NEW!
else:
    self.root.after(0, lambda: self.log_viewer.add_log(f"❌ Failed to start server: {message}", "ERROR"))
    # Update status panel to show frida-server is not running
    self.root.after(0, lambda: self.status_panel.update_frida_status(False))  # NEW!
```

**Impact**: After deploying frida-server, status panel shows:
- 🟢 Server: Running
- Version: 16.x.x (actual Frida version)

### 4. Updated `complete_setup()` to Update Status Panel
**File**: `src/gui/main_window_simple.py` (lines 1221-1233)

**Added**:
```python
# Step 11: Start frida-server
self.root.after(0, lambda: self.log_viewer.add_log("\n🚀 Step 9: Starting frida-server...", "INFO"))
self.root.after(0, lambda: self.progress_var.set(80))

success, message = self.frida_deployment.start_frida_server(device_id)
if not success:
    self.root.after(0, lambda m=message: self.log_viewer.add_log(f"❌ {m}", "ERROR"))
    self.root.after(0, lambda: self.progress_var.set(0))
    self.root.after(0, lambda: self.status_panel.update_frida_status(False))  # NEW!
    return

self.root.after(0, lambda m=message: self.log_viewer.add_log(f"✅ {m}", "SUCCESS"))
# Update status panel to show frida-server is running
self.root.after(0, lambda v=version: self.status_panel.update_frida_status(True, v))  # NEW!
```

**Impact**: After complete setup, status panel shows both device info and Frida status

### 5. Updated `test_connection()` to Update Status Panel
**File**: `src/gui/main_window_simple.py` (lines 955-1015)

**Added**:
```python
# Test the connection
success, message = self.frida_deployment.test_connection(device_id)

if success:
    self.root.after(0, lambda: self.log_viewer.add_log(f"✅ {message}", "SUCCESS"))
    
    # Update status panel - frida-server is running
    version = self.frida_deployment.get_frida_version()
    if version:
        self.root.after(0, lambda v=version: self.status_panel.update_frida_status(True, v))  # NEW!
    else:
        self.root.after(0, lambda: self.status_panel.update_frida_status(True))  # NEW!
    
    # ... additional info ...
else:
    self.root.after(0, lambda: self.log_viewer.add_log(f"❌ {message}", "ERROR"))
    # Update status panel - frida-server is not running or not accessible
    self.root.after(0, lambda: self.status_panel.update_frida_status(False))  # NEW!
```

**Impact**: When user clicks "Test Connection", the Frida status panel updates to show whether the server is accessible and running

### 6. Enhanced `refresh_avds()` to Update Status Panel
**File**: `src/gui/main_window_simple.py` (lines 579-606)

**Modified**:
```python
def refresh_avds(self):
    """Refresh the list of available AVDs"""
    self.log_viewer.add_log("🔄 Refreshing AVD list...", "INFO")
    
    def _refresh():
        try:
            avds = self.avd_manager.list_avds()
            avd_names = [f"{avd['name']} ({avd['status']})" for avd in avds]
            
            # Update GUI in main thread - now passing both names and full avd info
            self.root.after(0, lambda: self._update_avd_list(avd_names, avds))  # Changed!
        except Exception as e:
            self.root.after(0, lambda: self.log_viewer.add_log(f"❌ Error refreshing AVDs: {e}", "ERROR"))
    
    threading.Thread(target=_refresh, daemon=True).start()

def _update_avd_list(self, avd_names, avds=None):  # Added avds parameter
    """Update AVD list in GUI (main thread)"""
    self.avd_combo['values'] = avd_names
    if avd_names:
        self.log_viewer.add_log(f"✅ Found {len(avd_names)} AVDs", "SUCCESS")
    else:
        self.log_viewer.add_log("⚠️ No AVDs found", "WARNING")
    
    # If an AVD is currently selected, update its status in the status panel
    if self.selected_avd and avds:  # NEW!
        selected_avd_info = next((avd for avd in avds if avd['name'] == self.selected_avd), None)
        if selected_avd_info:
            self.status_panel.update_device_info(self.selected_avd, selected_avd_info)
```

**Impact**: When AVD list refreshes (e.g., after starting an AVD), the status panel automatically updates with current info

## Status Panel Now Updates In These Scenarios

### ✅ Scenario 1: User Selects AVD
```
User clicks AVD in dropdown
    ↓
on_avd_selected() called
    ↓
Gets full AVD info from avd_manager
    ↓
Calls status_panel.update_device_info(name, info)
    ↓
Status panel shows: Status, Architecture, API Level
```

### ✅ Scenario 2: AVD List Refreshes
```
User clicks "List AVDs" or auto-refresh occurs
    ↓
refresh_avds() called
    ↓
Gets full AVD list
    ↓
Checks if AVD is selected
    ↓
Updates status panel with current selected AVD info
    ↓
Status panel reflects latest status (Running/Disconnected)
```

### ✅ Scenario 3: Frida Server Deployed
```
User clicks "Deploy Frida Server"
    ↓
deploy_frida_server() runs all steps
    ↓
After successful start_frida_server()
    ↓
Calls status_panel.update_frida_status(True, version)
    ↓
Status panel shows: 🟢 Server: Running, Version: 16.x.x
```

### ✅ Scenario 4: Complete Setup
```
User clicks "Complete Setup"
    ↓
complete_setup() runs all 12 steps
    ↓
After successful start_frida_server()
    ↓
Calls status_panel.update_frida_status(True, version)
    ↓
Status panel shows: 🟢 Server: Running, Version: 16.x.x
```

### ✅ Scenario 5: Test Connection
```
User clicks "Test Connection" button
    ↓
test_connection() called
    ↓
Tests frida connection to device
    ↓
If successful:
    ↓
    Calls status_panel.update_frida_status(True, version)
    ↓
    Status panel shows: 🟢 Server: Running, Version: 16.x.x
    
If failed:
    ↓
    Calls status_panel.update_frida_status(False)
    ↓
    Status panel shows: 🔴 Server: Not running
```

## Visual Before/After

### Before Fix
```
┌──────────────────────────────┐
│ Device Information           │
├──────────────────────────────┤
│ AVD: Pixel_6a_A              │
│ 🔴 Status: Disconnected      │  ← Always shows Disconnected
│ Architecture: Unknown        │  ← Always shows Unknown
│ API Level: Unknown           │  ← Always shows Unknown
├──────────────────────────────┤
│ Frida Server                 │
├──────────────────────────────┤
│ 🔴 Server: Not running       │  ← Never updates
│ Version: Unknown             │  ← Never updates
└──────────────────────────────┘
```

### After Fix
```
┌──────────────────────────────┐
│ Device Information           │
├──────────────────────────────┤
│ AVD: Pixel_6a_A              │
│ 🟢 Status: Running           │  ← Shows actual status!
│ Architecture: x86_64         │  ← Shows actual architecture!
│ API Level: 33                │  ← Shows actual API level!
├──────────────────────────────┤
│ Frida Server                 │
├──────────────────────────────┤
│ 🟢 Server: Running           │  ← Updates after deployment!
│ Version: 16.5.9              │  ← Shows actual version!
└──────────────────────────────┘
```

## Testing

### Test 1: Select AVD
1. Launch GUI
2. Wait for AVD list to populate
3. Click on an AVD in the dropdown
4. **Expected**: Status panel updates with AVD info (status, arch, API level)

### Test 2: Start AVD
1. Select an AVD (not running)
2. Click "Start AVD"
3. Wait for it to start
4. **Expected**: Status changes from "Disconnected" to "Running"

### Test 3: Deploy Frida Server
1. Select a running AVD
2. Click "Deploy Frida Server"
3. Wait for completion
4. **Expected**: Frida status shows "🟢 Server: Running" with version

### Test 4: Complete Setup
1. Select an AVD
2. Click "Complete Setup"
3. Wait for all steps to complete
4. **Expected**: Both device info and Frida status are updated

### Test 5: Test Connection
1. Select an AVD with Frida server running
2. Click "Test Connection"
3. Wait for test to complete
4. **Expected**: 
   - If successful: Status shows "🟢 Server: Running" with version
   - If failed: Status shows "🔴 Server: Not running"

## Files Modified

1. **src/gui/main_window_simple.py**
   - Added `update_frida_status()` method to SimpleStatusPanel (lines 107-115)
   - Enhanced `on_avd_selected()` to get and pass full AVD info (lines 601-613)
   - Enhanced `refresh_avds()` and `_update_avd_list()` to update status (lines 579-606)
   - Updated `deploy_frida_server()` to call status update (lines 860-868)
   - Updated `complete_setup()` to call status update (lines 1221-1233)
   - Updated `test_connection()` to call status update (lines 955-1015)

## Benefits

1. **Real-time Status**: Users now see actual device and Frida server status
2. **Visual Feedback**: Green/red indicators clearly show running/stopped state
3. **Complete Information**: Architecture and API level help users understand their device
4. **Automatic Updates**: Status refreshes automatically after operations
5. **Better UX**: Users don't need to guess if things are working

## Notes

- Status updates happen in main thread using `self.root.after(0, ...)` for thread safety
- AVD info is fetched fresh when needed to ensure accuracy
- Frida version is captured during deployment and passed to status panel
- Status panel gracefully handles missing information (shows "Unknown" instead of crashing)
