#!/usr/bin/env python3
"""
Test script to verify frida-server runs as root user
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from frida_deployment import FridaDeployment
from avd_discovery import AVDManager
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


def test_frida_root_user():
    """Test that frida-server runs as root"""
    print("🔍 Testing Frida Server Root User")
    print("=" * 60)
    
    # Initialize
    avd_manager = AVDManager()
    frida_deployment = FridaDeployment(enable_auto_root=True)
    
    # Find running AVD
    avds = avd_manager.list_avds()
    running_avds = [avd for avd in avds if avd['status'] == 'Running']
    
    if not running_avds:
        print("❌ No running AVDs found. Please start an AVD first.")
        return False
    
    selected_avd = running_avds[0]
    print(f"🎯 Using AVD: {selected_avd['name']}")
    
    # Get device ID
    device_id = avd_manager._get_device_id_for_avd(selected_avd['name'])
    if not device_id:
        print(f"❌ Could not get device ID")
        return False
    
    print(f"📱 Device ID: {device_id}")
    
    # Test 1: Check if frida-server is already running
    print("\n📋 Test 1: Check current frida-server status")
    is_running = frida_deployment._is_frida_server_running(device_id)
    
    if is_running:
        print("✅ Frida-server is already running")
        is_root = frida_deployment._verify_frida_running_as_root(device_id)
        
        if is_root:
            print("✅ Verified: Running as ROOT user")
            print("\n🎉 Test PASSED - frida-server is running as root!")
            return True
        else:
            print("❌ WARNING: Running as NON-ROOT user")
            print("Stopping non-root instance...")
            frida_deployment.stop_frida_server(device_id)
            import time
            time.sleep(2)
    else:
        print("ℹ️  Frida-server is not running")
    
    # Test 2: Start frida-server and verify it runs as root
    print("\n📋 Test 2: Start frida-server as root")
    success, message = frida_deployment.start_frida_server(device_id)
    
    if not success:
        print(f"❌ Failed to start: {message}")
        return False
    
    print(f"✅ Started: {message}")
    
    # Test 3: Verify it's actually running as root
    print("\n📋 Test 3: Verify running as root user")
    is_root = frida_deployment._verify_frida_running_as_root(device_id)
    
    if is_root:
        print("✅ VERIFIED: Frida-server is running as ROOT user (UID 0)")
        print("\n🎉 All tests PASSED!")
        return True
    else:
        print("❌ FAILED: Frida-server is NOT running as root")
        print("\n💡 This indicates a root access issue on the device")
        return False


if __name__ == "__main__":
    try:
        success = test_frida_root_user()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Test failed with exception: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
