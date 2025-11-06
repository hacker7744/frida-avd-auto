"""
Demo script to test Frida AVD Setup Tool functionality
"""
import sys
import os
import logging

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Setup basic logging
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s: %(message)s'
)

def main():
    """Demo the tool functionality"""
    print("🔧 Frida AVD Setup Tool - Demo")
    print("=" * 50)
    
    try:
        # Import modules
        from host_setup import HostSetup
        from avd_discovery import AVDManager
        from frida_deployment import FridaDeployment
        from validation import FridaValidator
        
        print("✅ All modules imported successfully")
        
        # Test host setup
        print("\n📋 Testing Host Setup...")
        host_setup = HostSetup()
        prereqs = host_setup.check_prerequisites()
        
        for component, (status, message) in prereqs.items():
            status_icon = "✅" if status else "❌"
            print(f"  {status_icon} {component}: {message}")
        
        # Test AVD discovery
        print("\n📱 Testing AVD Discovery...")
        print("  Creating AVD manager...")
        avd_manager = AVDManager()
        print(f"  Emulator path: {avd_manager.emulator_path}")
        print(f"  ADB path: {avd_manager.adb_path}")
        
        print("  Listing AVDs...")
        avds = avd_manager.list_avds()
        print(f"  AVD listing completed.")
        
        if avds:
            print(f"✅ Found {len(avds)} AVDs:")
            for avd in avds:
                print(f"  - {avd['name']} (API {avd['api_level']}, {avd['arch']})")
        else:
            print("ℹ️  No AVDs found (this is normal if none are created)")
        
        # Test deployment capabilities
        print("\n🚀 Testing Deployment Capabilities...")
        deployment = FridaDeployment()
        version = deployment.get_frida_version()
        
        if version:
            print(f"✅ Host Frida version: {version}")
        else:
            print("ℹ️  Frida not installed on host")
        
        # Test validation
        print("\n✅ Testing Validation...")
        validator = FridaValidator()
        host_results = validator.validate_host_installation()
        
        for test_name, (success, message) in host_results.items():
            status_icon = "✅" if success else "❌"
            print(f"  {status_icon} {test_name}: {message}")
        
        print("\n🎉 Demo completed successfully!")
        print("\nTo run the full setup:")
        print("python src/main.py setup")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure all dependencies are installed:")
        print("pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ Error during demo: {e}")


if __name__ == "__main__":
    main()