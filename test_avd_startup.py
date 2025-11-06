"""
Simple test script to manually test AVD startup
"""
import subprocess
import time
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_avd_startup():
    print("🧪 Testing AVD Startup Manually")
    print("=" * 50)
    
    try:
        from avd_discovery import AVDManager
        
        avd_manager = AVDManager()
        print(f"Emulator path: {avd_manager.emulator_path}")
        print(f"ADB path: {avd_manager.adb_path}")
        
        # List AVDs
        avds = avd_manager.list_avds()
        if not avds:
            print("No AVDs found")
            return
        
        print(f"\nFound {len(avds)} AVDs:")
        for i, avd in enumerate(avds):
            print(f"  {i+1}. {avd['name']} - {avd['status']}")
        
        # Test quick start
        avd_name = avds[0]['name']  # Use first AVD
        print(f"\n🚀 Testing quick start for: {avd_name}")
        
        success, message = avd_manager.start_avd_quick(avd_name)
        print(f"Result: {success} - {message}")
        
        if success:
            print("\n⏳ Checking status over time...")
            for i in range(12):  # Check for 1 minute
                time.sleep(5)
                status = avd_manager._get_avd_status(avd_name)
                print(f"  After {(i+1)*5}s: {status}")
                
                if status == "Running":
                    print("✅ AVD is now running!")
                    
                    # Test ADB connection
                    print("Testing ADB connection...")
                    try:
                        result = subprocess.run(
                            ["adb", "devices"], 
                            capture_output=True, 
                            text=True, 
                            timeout=5
                        )
                        print(f"ADB devices output:\n{result.stdout}")
                    except Exception as e:
                        print(f"ADB test error: {e}")
                    
                    break
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_avd_startup()