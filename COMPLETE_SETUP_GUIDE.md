# Complete Setup Button - Quick Reference

## What It Does
The **Complete Setup** button performs a fully automated installation of Frida on your selected Android Virtual Device.

## Location in GUI
```
┌─────────────────────────────────────────────────────┐
│  Frida AVD Setup Tool                               │
├─────────────────────────────────────────────────────┤
│  [Home] [Setup] [Validation]                        │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Welcome to Frida AVD Setup Tool                   │
│  ─────────────────────────────────                 │
│                                                     │
│  ┌───────────────────────────────────────────┐    │
│  │  🚀 Complete Setup (One-Click Install)    │    │ <- NEW BUTTON!
│  └───────────────────────────────────────────┘    │
│  Automatically performs: Prerequisites → Host      │
│  Install → AVD Selection → Rooting → Frida        │
│  Deployment → Auto-Startup → Validation           │
│                                                     │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━       │
│                                                     │
│  Quick Actions                                      │
│  ┌──────────────────┬──────────────────┐          │
│  │ Check Prerequisites │ List AVDs      │          │
│  ├──────────────────┼──────────────────┤          │
│  │ Validate All     │ Generate Report  │          │
│  └──────────────────┴──────────────────┘          │
│                                                     │
└─────────────────────────────────────────────────────┘
```

## Workflow Steps (12 Steps)

```
Start
  │
  ├─► 1. Check Prerequisites [10%]
  │   └─► Python, pip, ADB, Emulator, Java
  │
  ├─► 2. Install Frida on Host [20%]
  │   └─► pip install frida-tools
  │
  ├─► 3. AVD Selection [30%]
  │   └─► Use selected AVD from list
  │
  ├─► 4. Start AVD [35%]
  │   └─► Quick start mode + 30s boot wait
  │
  ├─► 5. Detect Architecture [45%]
  │   └─► x86, x86_64, or arm64-v8a
  │
  ├─► 6. Get Frida Version [50%]
  │   └─► Match host version
  │
  ├─► 7. Download frida-server [55%]
  │   └─► Download for architecture
  │
  ├─► 8. Enable Root Access [60%]
  │   ├─► Check root availability
  │   ├─► Auto-root using rootAVD if needed
  │   └─► Handle device restart (wait up to 2 min)
  │
  ├─► 9. Install frida-server [70%]
  │   ├─► Push to /data/local/tmp/
  │   └─► Set executable permissions
  │
  ├─► 10. Start frida-server [80%]
  │   ├─► Kill existing processes
  │   ├─► Start as root (UID 0)
  │   └─► Verify running as root
  │
  ├─► 11. Setup Auto-startup [90%]
  │   ├─► Configure init.d scripts
  │   └─► Set boot triggers
  │
  ├─► 12. Validate [95%]
  │   └─► Test Frida connection
  │
  └─► Complete [100%] ✅
      └─► Frida server running & auto-start enabled
```

## How to Use

### Step 1: Select AVD
```
1. Launch the GUI
2. Wait for AVD list to populate (left panel)
3. Click on desired AVD name to select it
```

### Step 2: Click Complete Setup
```
1. Click the "🚀 Complete Setup (One-Click Install)" button
2. Watch the progress bar and log viewer
3. Wait for completion (can take 2-5 minutes)
```

### Step 3: Verify Success
```
Look for this message in the log viewer:
🎉 Complete Setup finished successfully!
Frida server is now running on [AVD_NAME] and will start automatically on boot.
```

## What Happens Behind the Scenes

### Normal Flow (No Rooting Needed)
```
Time: ~2 minutes

Prerequisites → Host Install → Start AVD → Download frida-server 
→ Install → Start → Auto-startup → Validate → Done
```

### With Auto-Rooting
```
Time: ~4-5 minutes (includes device restart)

Prerequisites → Host Install → Start AVD → Auto-root Device
→ Device Restarts → Wait for Online → Download frida-server
→ Install → Start as Root → Auto-startup → Validate → Done
```

## Progress Bar Milestones

| Percentage | Step                      | Approximate Time |
|-----------|---------------------------|------------------|
| 10%       | Prerequisites checked     | 5 seconds        |
| 20%       | Frida installed on host   | 10-30 seconds    |
| 30%       | AVD selected              | Instant          |
| 35%       | AVD starting              | 30-60 seconds    |
| 45%       | Architecture detected     | 2 seconds        |
| 50%       | Frida version obtained    | Instant          |
| 55%       | frida-server downloaded   | 10-30 seconds    |
| 60%       | Root enabled              | 5s or 2-3 min*   |
| 70%       | frida-server installed    | 5 seconds        |
| 80%       | frida-server started      | 5 seconds        |
| 90%       | Auto-startup configured   | 10 seconds       |
| 95%       | Connection validated      | 5 seconds        |
| 100%      | Complete!                 | Done             |

*If auto-rooting is required, device restarts and wait time is ~2 minutes

## Error Handling

If something goes wrong, the setup will:
1. Stop at the failing step
2. Show red error message in log viewer
3. Reset progress bar to 0%
4. Display detailed error information

Common issues and solutions:
- **No AVD selected**: Select an AVD first
- **Prerequisites missing**: Install missing components
- **Root failed**: Check AVD settings or use API 29+ with Google APIs
- **Connection timeout**: Restart AVD manually

## Equivalent CLI Command

The GUI button does the same as this CLI command:
```bash
python src/main.py setup
```

But with these advantages:
- ✅ Non-blocking (GUI stays responsive)
- ✅ Visual progress bar
- ✅ Color-coded logs
- ✅ Pre-selected AVD (no prompts needed)
- ✅ Real-time status updates

## Technical Details

### Threading
- Runs in background daemon thread
- GUI updates via `root.after(0, ...)` for thread safety
- Non-blocking - you can still use other GUI features

### Root Handling
- Checks if root is already available
- Automatically roots using rootAVD tool if needed
- Handles device restart after rooting
- Waits up to 2 minutes for device to come back online
- Updates device ID after restart

### Error Recovery
- Try-catch wrapper for entire workflow
- Stops on critical errors
- Continues on non-critical warnings
- Shows full stack trace for debugging

## Files Involved

### Modified
- `src/gui/main_window_simple.py`
  - Added button to Home tab (lines 347-367)
  - Added `complete_setup()` method (lines 988-1244)

### Used (Backend Modules)
- `src/host_setup.py` - Prerequisites and host Frida install
- `src/avd_discovery.py` - AVD listing and starting
- `src/frida_deployment.py` - Rooting, install, and start frida-server
- `src/auto_startup.py` - Configure auto-startup scripts
- `src/validation.py` - Validate installation

## Success Indicators

✅ **Setup Successful If You See:**
- Progress bar at 100%
- "🎉 Complete Setup finished successfully!" message
- Green checkmarks for all steps
- No red error messages

✅ **Frida is Working If:**
- Test connection shows success
- frida-server running as root (UID 0)
- Can enumerate processes from host

## Next Steps After Setup

Once complete setup finishes:
1. frida-server is running on your AVD
2. It will auto-start on every boot
3. You can now use Frida tools from your host machine:
   ```bash
   frida-ps -U          # List processes
   frida -U Calculator  # Attach to app
   ```

## Comparison with Manual Setup

| Task | Manual Steps | Complete Setup |
|------|--------------|----------------|
| Check prerequisites | 5 commands | ✅ Automatic |
| Install host Frida | 1 command | ✅ Automatic |
| Select AVD | List & choose | ✅ Pre-selected |
| Start AVD | 1 command + wait | ✅ Automatic |
| Root device | Manual or script | ✅ Automatic |
| Download frida-server | Find & download | ✅ Automatic |
| Push to device | adb push | ✅ Automatic |
| Set permissions | adb shell chmod | ✅ Automatic |
| Start server | adb shell su -c | ✅ Automatic |
| Setup auto-startup | Multiple scripts | ✅ Automatic |
| Validate | Test manually | ✅ Automatic |
| **Total Time** | 15-30 minutes | 2-5 minutes |
| **Steps** | 20+ manual | 1 click |

---

**Need help? Check the log viewer for detailed status and error messages!**
