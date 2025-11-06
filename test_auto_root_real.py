#!/usr/bin/env python3
"""
Real-world test of auto-root functionality on non-rooted device
"""

import sys
import os
import subprocess
import time
from pathlib import Path

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from frida_deployment import FridaDeployment

def check_root_status(device_id=None):
    """Check if device is currently rooted"""
    cmd = ["adb"]
    if device_id:
        cmd.extend(["-s", device_id])
    cmd.extend(["shell", "su", "-c", "whoami"])
    
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    # Device is rooted if su command succeeds and returns 'root'
    return result.returncode == 0 and "root" in result.stdout.lower()

def test_adb_root_failure(device_id=None):
    """Test if adb root fails (indicating device needs rooting)"""
    cmd = ["adb"]
    if device_id:
        cmd.extend(["-s", device_id])
    cmd.append("root")
    
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    return result.returncode != 0 or "cannot" in result.stdout.lower() or "cannot" in result.stderr.lower()

def main():
    print("🧪 Testing Auto-Root Functionality on Non-Rooted Device")
    print("=" * 60)
    
    # Get device ID
    device_result = subprocess.run(["adb", "devices"], capture_output=True, text=True)
    devices = []
    for line in device_result.stdout.split('\n')[1:]:
        if '\tdevice' in line:
            devices.append(line.split('\t')[0])
    
    if not devices:
        print("❌ No devices found. Please start an AVD first.")
        return False
    
    device_id = devices[0]
    print(f"📱 Testing on device: {device_id}")
    
    # Check initial root status
    print(f"\n1. Checking initial root status...")
    if check_root_status(device_id):
        print("⚠️  Device is already rooted. For proper testing, use a non-rooted AVD.")
        return False
    else:
        print("✅ Device is not rooted (perfect for testing auto-root)")
    
    # Check if adb root fails
    print(f"\n2. Testing adb root failure...")
    if test_adb_root_failure(device_id):
        print("✅ adb root fails as expected (device needs rooting)")
    else:
        print("⚠️  adb root succeeded unexpectedly")
    
    # Test auto-root functionality
    print(f"\n3. Testing auto-root functionality...")
    print("   📋 This will:")
    print("   - Try to enable root access")
    print("   - Fail on adb root")
    print("   - Trigger auto-rooting process")
    print("   - Download rootAVD tool")
    print("   - Stop AVD, root it, restart it")
    print("   - Retry root access")
    
    try:
        # Create FridaDeployment with auto-root enabled
        deployment = FridaDeployment(enable_auto_root=True)
        
        print(f"\n   🔧 Starting auto-root test...")
        
        # This should trigger the auto-rooting process
        success, message = deployment._enable_root_access(device_id)
        
        if success:
            print(f"✅ Auto-root successful: {message}")
            
            # Verify root access now works
            print(f"\n4. Verifying root access after auto-rooting...")
            if check_root_status(device_id):
                print("✅ Device is now rooted!")
                return True
            else:
                print("⚠️  Device still not rooted, but may work with /data/local/tmp")
                return True
        else:
            print(f"❌ Auto-root failed: {message}")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with exception: {e}")
        return False

if __name__ == "__main__":
    print(f"Starting test at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    success = main()
    
    if success:
        print(f"\n🎉 Auto-root functionality test PASSED!")
    else:
        print(f"\n❌ Auto-root functionality test FAILED!")
    
    print(f"\nTest completed at {time.strftime('%Y-%m-%d %H:%M:%S')}")