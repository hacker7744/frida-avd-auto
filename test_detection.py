#!/usr/bin/env python3
"""Test AVD detection functionality"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from avd_discovery import AVDManager
import logging

logging.basicConfig(level=logging.DEBUG)

def test_detection():
    manager = AVDManager()
    
    print("Testing AVD detection...")
    print(f"Emulator path: {manager.emulator_path}")
    print(f"ADB path: {manager.adb_path}")
    
    # Test AVD status detection
    avd_name = "Pixel_6a"
    status = manager._get_avd_status(avd_name)
    print(f"\nAVD '{avd_name}' status: {status}")
    
    # Test device ID detection
    device_id = manager._get_device_id_for_avd(avd_name)
    print(f"Device ID for '{avd_name}': {device_id}")
    
    # Test AVD name detection
    if device_id:
        detected_name = manager._get_running_avd_name(device_id)
        print(f"Detected AVD name for {device_id}: '{detected_name}'")
    
    # List all AVDs
    print("\nListing all AVDs:")
    avds = manager.list_avds()
    for avd in avds:
        print(f"  {avd['name']} - Status: {avd['status']}")

if __name__ == "__main__":
    test_detection()