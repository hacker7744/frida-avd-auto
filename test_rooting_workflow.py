#!/usr/bin/env python3
"""
Test script for rooting workflow functionality
"""
import logging
import sys
import os
import subprocess
import time

# Add src to path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(current_dir, 'src'))

from frida_deployment import FridaDeployment
from avd_discovery import AVDManager

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


def test_rooting_workflow():
    """Test the complete rooting workflow"""
    print("🔧 Testing Rooting Workflow")
    print("=" * 50)
    
    # Initialize managers
    avd_manager = AVDManager()
    frida_deployment = FridaDeployment(enable_auto_root=True)
    
    # List available AVDs
    print("📱 Available AVDs:")
    avds = avd_manager.list_avds()
    
    if not avds:
        print("❌ No AVDs found. Please create an AVD first.")
        return False
    
    # Show running AVDs first
    running_avds = [avd for avd in avds if avd['status'] == 'Running']
    
    if not running_avds:
        print("⚠️  No running AVDs found.")
        print("Available AVDs:")
        for i, avd in enumerate(avds):
            print(f"  {i+1}. {avd['name']} - {avd['status']}")
        print("Please start an AVD and run this test again.")
        return False
    
    # Use first running AVD for testing
    selected_avd = running_avds[0]
    print(f"🎯 Using AVD: {selected_avd['name']}")
    
    # Get device ID
    device_id = avd_manager._get_device_id_for_avd(selected_avd['name'])
    if not device_id:
        print(f"❌ Could not get device ID for AVD {selected_avd['name']}")
        return False
    
    print(f"📱 Device ID: {device_id}")
    
    # Test 1: Check root status before rooting
    print("\n🔍 Test 1: Check initial root status")
    is_rooted, root_msg = frida_deployment._check_root_with_su(device_id)
    print(f"Root status: {'✅ Rooted' if is_rooted else '❌ Not rooted'}")
    print(f"Message: {root_msg}")
    
    # Test 2: Enable root access (this may trigger rooting)
    print("\n🔐 Test 2: Enable root access")
    root_success, root_message = frida_deployment._enable_root_access(device_id)
    
    print(f"Root enable result: {'✅ Success' if root_success else '❌ Failed'}")
    print(f"Message: {root_message}")
    
    # Check if device was restarted
    device_restarted = ("rooted successfully and restarted" in root_message or 
                       "AVD restarted successfully" in root_message)
    
    if device_restarted:
        print("🔄 Device restart detected. Testing restart workflow...")
        
        # Simulate the restart waiting logic
        print("⏳ Waiting for device to come back online...")
        max_wait_time = 60  # 1 minute for test
        wait_interval = 5   # 5 seconds
        waited_time = 0
        
        original_device_id = device_id
        
        while waited_time < max_wait_time:
            time.sleep(wait_interval)
            waited_time += wait_interval
            
            # Check if device is back online
            try:
                result = subprocess.run(
                    [frida_deployment.adb_path, "devices"],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                if result.returncode == 0 and "device" in result.stdout:
                    # Get new device ID after restart
                    new_device_id = avd_manager._get_device_id_for_avd(selected_avd['name'])
                    if new_device_id:
                        device_id = new_device_id
                        print(f"✅ Device back online: {device_id}")
                        if device_id != original_device_id:
                            print(f"📝 Device ID changed: {original_device_id} -> {device_id}")
                        break
                
                print(f"⏳ Still waiting... ({waited_time}s)")
                
            except Exception as e:
                print(f"⚠️  Error checking device: {e}")
                continue
        else:
            print("❌ Timeout waiting for device to restart")
            return False
    
    # Test 3: Verify root access after rooting
    print("\n🔍 Test 3: Verify root access after rooting")
    is_rooted_after, root_msg_after = frida_deployment._check_root_with_su(device_id)
    print(f"Root status after rooting: {'✅ Rooted' if is_rooted_after else '❌ Not rooted'}")
    print(f"Message: {root_msg_after}")
    
    # Test 4: Test device architecture detection (should work after restart)
    print("\n🔍 Test 4: Test device functionality")
    success, arch = frida_deployment.get_device_architecture(device_id)
    print(f"Architecture detection: {'✅ Success' if success else '❌ Failed'}")
    if success:
        print(f"Architecture: {arch}")
    else:
        print(f"Error: {arch}")
    
    # Test 5: Check if frida-server directory is accessible
    print("\n🔍 Test 5: Check /data/local/tmp accessibility")
    try:
        result = subprocess.run(
            [frida_deployment.adb_path, "-s", device_id, "shell", "ls", "-la", "/data/local/tmp"],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            print("✅ /data/local/tmp is accessible")
            print(f"Permissions: {result.stdout.strip()}")
        else:
            print("❌ /data/local/tmp access failed")
            print(f"Error: {result.stderr}")
    except Exception as e:
        print(f"❌ Error checking /data/local/tmp: {e}")
    
    print("\n🎉 Rooting workflow test completed!")
    
    # Summary
    print("\n📊 Test Summary:")
    print(f"  Initial root status: {'Rooted' if is_rooted else 'Not rooted'}")
    print(f"  Root enable result: {'Success' if root_success else 'Failed'}")
    print(f"  Device restarted: {'Yes' if device_restarted else 'No'}")
    print(f"  Final root status: {'Rooted' if is_rooted_after else 'Not rooted'}")
    print(f"  Architecture detection: {'Success' if success else 'Failed'}")
    
    return root_success and is_rooted_after


if __name__ == "__main__":
    success = test_rooting_workflow()
    sys.exit(0 if success else 1)