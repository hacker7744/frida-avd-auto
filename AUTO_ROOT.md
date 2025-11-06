# Automatic AVD Rooting Feature

## Overview

The Frida AVD Setup tool now includes automatic rooting capabilities using the [rootAVD](https://github.com/newbit1/rootAVD) tool when root access is required but not available.

## How it Works

1. **Root Detection**: The tool first attempts to enable root access using `adb root`
2. **Automatic Rooting**: If root access fails, the tool automatically:
   - Downloads the latest rootAVD tool from GitHub
   - Stops the running AVD
   - Runs rootAVD to root the device
   - Restarts the AVD with root access
   - Continues with Frida installation

## Configuration

Auto-rooting is enabled by default but can be disabled:

```python
# Disable auto-rooting
deployment = FridaDeployment(enable_auto_root=False)
```

## Requirements for Auto-Rooting

- AVD must be using a system image that supports rooting (typically Google APIs images)
- AVD should not be using Google Play Store system images (these cannot be rooted)
- Internet connection required to download rootAVD tool
- Sufficient disk space for temporary files

## Supported AVD Types

✅ **Rootable AVDs:**
- Google APIs system images
- AOSP system images  
- Custom system images without Google Play

❌ **Non-rootable AVDs:**
- Google Play Store system images
- Production system images

## Process Flow

```
┌─────────────────┐
│ Try adb root    │
└─────────────────┘
         │
         ▼
┌─────────────────┐    Success    ┌─────────────────┐
│ Root available? ├──────────────►│ Continue setup  │
└─────────────────┘               └─────────────────┘
         │ Failed
         ▼
┌─────────────────┐
│ Auto-root       │
│ enabled?        │
└─────────────────┘
         │ Yes
         ▼
┌─────────────────┐
│ Download        │
│ rootAVD         │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│ Stop AVD        │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│ Run rootAVD     │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│ Restart AVD     │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│ Retry root      │
└─────────────────┘
```

## Troubleshooting

### Auto-rooting Failed
- Check that the AVD is using a rootable system image
- Ensure AVD name can be determined from device ID
- Check internet connection for downloading rootAVD
- Try manual rooting with rootAVD tool

### AVD Won't Restart After Rooting
- Check emulator logs for errors
- Try starting AVD manually with `-writable-system` flag
- Ensure AVD has sufficient resources allocated

## Manual Alternative

If auto-rooting fails, you can manually root the AVD:

1. Download rootAVD from: https://github.com/newbit1/rootAVD
2. Stop your AVD
3. Run: `rootAVD.bat YourAVDName` (Windows) or `./rootAVD.sh YourAVDName` (Linux/Mac)
4. Restart the AVD
5. Run Frida setup again

## Logging

Auto-rooting activities are logged with INFO level messages:
- "Attempting to root AVD automatically using rootAVD..."
- "rootAVD completed successfully"
- "Retrying root access after automatic rooting..."

Enable debug logging to see detailed rootAVD output.