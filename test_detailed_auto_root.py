#!/usr/bin/env python3
"""
Detailed test of auto-root functionality with full logging
"""

import sys
import os
import logging
import subprocess
import time
from pathlib import Path

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from frida_deployment import FridaDeployment

# Set up detailed logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    print("🔍 Detailed Auto-Root Functionality Test")
    print("=" * 50)
    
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
    
    # Test initial adb root status
    print(f"\n1. Testing initial adb root status...")
    cmd = ["adb", "-s", device_id, "root"]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    print(f"   adb root result: {result.returncode}")
    print(f"   stdout: {result.stdout.strip()}")
    print(f"   stderr: {result.stderr.strip()}")
    
    if result.returncode != 0 or "cannot" in result.stdout.lower():
        print("✅ adb root fails - perfect for auto-root testing")
    else:
        print("⚠️  adb root succeeded - device may already be rooted")
    
    # Test with auto-root enabled
    print(f"\n2. Testing with auto-root ENABLED...")
    try:
        deployment = FridaDeployment(enable_auto_root=True)
        print(f"   Auto-root setting: {deployment.enable_auto_root}")
        
        # Call the root access method directly
        success, message = deployment._enable_root_access(device_id)
        
        print(f"   Result: {success}")
        print(f"   Message: {message}")
        
        if success:
            print("✅ Root access enabled successfully")
        else:
            print("❌ Root access failed")
            
    except Exception as e:
        print(f"❌ Exception during auto-root test: {e}")
        import traceback
        traceback.print_exc()
    
    # Test with auto-root disabled for comparison
    print(f"\n3. Testing with auto-root DISABLED for comparison...")
    try:
        deployment_no_auto = FridaDeployment(enable_auto_root=False)
        print(f"   Auto-root setting: {deployment_no_auto.enable_auto_root}")
        
        # Call the root access method directly
        success, message = deployment_no_auto._enable_root_access(device_id)
        
        print(f"   Result: {success}")
        print(f"   Message: {message}")
        
        if success:
            print("✅ Root access enabled without auto-root")
        else:
            print("❌ Root access failed without auto-root (as expected)")
            
    except Exception as e:
        print(f"❌ Exception during non-auto-root test: {e}")

if __name__ == "__main__":
    main()