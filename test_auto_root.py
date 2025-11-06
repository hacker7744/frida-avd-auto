#!/usr/bin/env python3
"""
Test script for auto-rooting functionality
"""

from src.frida_deployment import FridaDeployment
import logging

# Enable debug logging to see detailed output
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s: %(message)s')

def test_auto_root_functionality():
    """Test the auto-rooting feature without actually rooting"""
    
    print("🧪 Testing Auto-Root Functionality")
    print("=" * 50)
    
    # Test 1: Auto-root enabled (default)
    print("\n1. Testing with auto-root enabled (default):")
    deployment_enabled = FridaDeployment(enable_auto_root=True)
    print(f"   Auto-root enabled: {deployment_enabled.enable_auto_root}")
    
    # Test 2: Auto-root disabled
    print("\n2. Testing with auto-root disabled:")
    deployment_disabled = FridaDeployment(enable_auto_root=False)
    print(f"   Auto-root enabled: {deployment_disabled.enable_auto_root}")
    
    # Test 3: Check AVD name detection (if device is running)
    print("\n3. Testing AVD name detection:")
    try:
        # This will safely try to get AVD name without actually rooting
        avd_name = deployment_enabled._get_avd_name_from_device("emulator-5554")
        if avd_name:
            print(f"   ✅ Found AVD name: {avd_name}")
        else:
            print("   ⚠️  No AVD name found (device may not be running)")
    except Exception as e:
        print(f"   ℹ️  AVD name detection test: {e}")
    
    # Test 4: Show what would happen during root failure
    print("\n4. Auto-root process flow:")
    print("   📋 Normal flow:")
    print("      1. Try 'adb root'")
    print("      2. If successful → Continue with Frida setup")
    print("      3. If failed → Check if auto-root is enabled")
    print("      4. If auto-root enabled → Download rootAVD tool")
    print("      5. Stop AVD → Run rootAVD → Restart AVD")
    print("      6. Retry root access → Continue with Frida setup")
    print("      7. If auto-root fails → Use /data/local/tmp without root")
    
    print("\n5. rootAVD Integration:")
    print("   📁 Downloads from: https://github.com/newbit1/rootAVD/archive/refs/heads/main.zip")
    print("   🔧 Supports both Windows (.bat) and Unix (.sh) scripts")
    print("   ⏱️  Process includes 5-minute timeout for safety")
    print("   🧹 Automatic cleanup of temporary files")
    
    print("\n✅ Auto-root functionality test completed!")
    print("\n📖 For detailed documentation, see: AUTO_ROOT.md")

if __name__ == "__main__":
    test_auto_root_functionality()