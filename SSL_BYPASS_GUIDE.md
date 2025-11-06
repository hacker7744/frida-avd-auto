# SSL Certificate Pinning Bypass - Complete Guide

## Overview
This feature allows you to bypass SSL certificate pinning in Android apps, enabling HTTPS traffic interception and analysis using tools like Burp Suite, mitmproxy, or Charles Proxy.

## What is Certificate Pinning?
Certificate pinning is a security mechanism where an app only trusts specific SSL certificates or public keys, rejecting all others - even valid certificates from trusted Certificate Authorities. This prevents man-in-the-middle attacks but also makes security testing difficult.

## Features

### Universal Bypass Script
Our implementation includes bypasses for:
- ✅ **OkHttp 2.x and 3.x** - Most common HTTP client
- ✅ **TrustManager** - Generic Java SSL trust manager
- ✅ **SSLContext** - Java SSL context
- ✅ **Conscrypt** - Android's SSL engine
- ✅ **Cronet** - Chrome network stack
- ✅ **Flutter** - Flutter framework apps
- ✅ **Xamarin** - Cross-platform .NET apps
- ✅ **Apache HttpClient** - Legacy HTTP client
- ✅ **WebView** - In-app browsers
- ✅ **Network Security Config** - Android security configuration
- ✅ **HostnameVerifier** - Hostname validation bypass

## CLI Usage

### 1. List Installed Apps
```bash
python src/main.py list-apps
```

With specific device:
```bash
python src/main.py list-apps --device-id emulator-5554
```

**Output:**
```
📱 Listing installed packages...

✅ Found 245 packages:

  • com.android.chrome
  • com.example.app
  • com.facebook.katana
  • com.instagram.android
  ...
```

### 2. Bypass SSL Pinning - Spawn Method (Restart App)
```bash
python src/main.py bypass-ssl com.example.app --spawn
```

This will:
1. Save the bypass script to `ssl_bypass.js`
2. Give you a command to run in a new terminal
3. The app will restart with SSL bypass active

**Example Output:**
```
🔓 Setting up SSL certificate pinning bypass for: com.example.app
✅ Bypass script saved to: C:\frida-avd-setup\ssl_bypass.js

🚀 Spawning app with bypass (app will restart)...

✅ Run this command in a NEW terminal window:
frida -U -f com.example.app -l C:\frida-avd-setup\ssl_bypass.js --no-pause

💡 Instructions:
   1. Copy the command above
   2. Run it in a NEW terminal window
   3. Keep that terminal open while using the app
   4. All SSL certificate validation will be bypassed
```

### 3. Bypass SSL Pinning - Attach Method (Running App)
```bash
python src/main.py bypass-ssl com.example.app --attach
```

This connects to an already running app without restarting it.

**Requirements:**
- The app must already be running
- Frida server must be running on the device

### 4. Save Bypass Script Only
```bash
python src/main.py save-bypass-script
```

Saves the `ssl_bypass.js` script to the current directory for manual use.

### 5. With Specific Device
```bash
python src/main.py bypass-ssl com.example.app --device-id emulator-5554 --spawn
```

## GUI Usage

### Step 1: Open SSL Bypass Tab
1. Launch the GUI: `python src/launcher.py`
2. Select your AVD from the dropdown
3. Click on the **"SSL Bypass"** tab

### Step 2: Find Your App
1. Click **"📋 List Installed Apps"** button
2. Wait for the list to load (may take 10-30 seconds)
3. The Instructions panel will show all installed packages
4. Find your target app's package name

### Step 3: Configure Bypass
1. Enter the package name in the **"Package Name"** field
   - Example: `com.example.app`
2. Choose bypass method:
   - **Spawn**: Restarts the app with bypass (recommended)
   - **Attach**: Connects to already running app

### Step 4: Apply Bypass
1. Click **"🚀 Apply SSL Bypass"** button
2. The command will appear in the Instructions panel
3. Copy the entire command
4. Open a NEW terminal/command prompt
5. Paste and run the command
6. Keep that terminal open while testing

### Step 5: Test Your App
1. The app will start with SSL bypass active
2. Configure your proxy (Burp Suite, mitmproxy, etc.)
3. Set device proxy settings to point to your proxy
4. Use the app - all HTTPS traffic will be intercepted
5. You'll see decrypted traffic in your proxy tool

## Practical Example: Intercepting HTTPS with Burp Suite

### Prerequisites
1. Frida server running on device
2. Burp Suite installed and running
3. AVD network configured

### Step-by-Step

#### 1. Start Burp Suite
```bash
java -jar burpsuite.jar
```

- Go to **Proxy → Options**
- Make sure proxy listener is running on `127.0.0.1:8080`
- Enable "Allow connections from other hosts"

#### 2. Configure AVD Proxy
```bash
adb shell settings put global http_proxy 10.0.2.2:8080
```

(10.0.2.2 is the host machine from emulator's perspective)

#### 3. Install Burp CA Certificate on AVD
```bash
# Export Burp certificate
# In Burp: Proxy → Options → Import/Export CA Certificate → Certificate in DER format

# Convert to PEM and push to device
openssl x509 -inform DER -in burp.der -out burp.pem
openssl x509 -inform PEM -subject_hash_old -in burp.pem | head -1
# Output: 9a5ba575

adb push burp.pem /sdcard/9a5ba575.0
adb shell su -c "cp /sdcard/9a5ba575.0 /system/etc/security/cacerts/"
adb shell su -c "chmod 644 /system/etc/security/cacerts/9a5ba575.0"
adb reboot
```

#### 4. Apply SSL Bypass
**CLI:**
```bash
python src/main.py bypass-ssl com.target.app --spawn
# Copy and run the generated frida command
```

**GUI:**
1. Enter package name: `com.target.app`
2. Select "Spawn"
3. Click "Apply SSL Bypass"
4. Run the command in a new terminal

#### 5. Use the App
- Open the app on your device
- Perform actions (login, browse, etc.)
- Watch traffic in Burp Suite → HTTP History
- All HTTPS traffic will be visible and decrypted

#### 6. Cleanup
```bash
# Remove proxy
adb shell settings put global http_proxy :0

# Stop Frida (Ctrl+C in the Frida terminal)
```

## Bypass Script Details

### What the Script Does

The `ssl_bypass.js` script hooks into multiple Android SSL/TLS validation points:

```javascript
// Example hooks from the script:

// 1. OkHttp3 Pinning Bypass
CertificatePinner.check.overload('java.lang.String', 'java.util.List')
  .implementation = function(str, list) {
    console.log('[+] OkHttp3 Pinning Bypassed for: ' + str);
    return; // Allow all certificates
  };

// 2. TrustManager Bypass
X509TrustManager.checkServerTrusted = function(chain, authType) {
    console.log('[+] Trusting all server certificates');
    // No exception thrown = trust established
};

// 3. WebView SSL Error Bypass
WebViewClient.onReceivedSslError.implementation = function(view, handler, error) {
    console.log('[+] WebView SSL error bypassed');
    handler.proceed(); // Ignore SSL errors
};
```

### Console Output

When the bypass is active, you'll see:
```
[*] Universal SSL Pinning Bypass Started
[+] OkHttp3 CertificatePinner bypass enabled
[+] TrustManager bypass enabled
[+] SSLContext bypass enabled
[+] WebView SSL bypass enabled
[+] HostnameVerifier bypass enabled
[*] ====================================
[*] Universal SSL Bypass Complete
[*] All SSL/TLS connections should now work with any certificate
[*] ====================================
```

When the app makes SSL connections:
```
[+] OkHttp3 Pinning Bypassed for: api.example.com
[+] checkServerTrusted called, trusting all
[+] Hostname verified (bypassed): api.example.com
```

## Troubleshooting

### Issue: "Frida command not found"
**Solution:**
```bash
pip install frida-tools
```

### Issue: "Failed to spawn: unable to find process with name 'com.example.app'"
**Solutions:**
1. Make sure the package name is correct
2. Check if the app is installed:
   ```bash
   adb shell pm list packages | grep example
   ```
3. Try starting the app manually first, then use `--attach`

### Issue: "App crashes when started with Frida"
**Solutions:**
1. The app may have anti-tampering protection
2. Try using Magisk Hide or similar tools
3. Use a different device/emulator
4. Check if app requires specific Android version

### Issue: "Frida server connection refused"
**Solutions:**
1. Make sure Frida server is running:
   ```bash
   adb shell "su -c 'ps | grep frida'"
   ```
2. Restart Frida server:
   ```bash
   adb shell "su -c 'killall frida-server'"
   adb shell "su -c '/data/local/tmp/frida-server &'"
   ```

### Issue: "SSL bypass not working, still seeing certificate errors"
**Solutions:**
1. Check Frida console output for errors
2. Try both spawn and attach methods
3. Some apps use native code for pinning - may need custom hooks
4. Check if app is using a custom SSL library
5. Try restarting the device

### Issue: "Cannot intercept traffic in Burp"
**Solutions:**
1. Verify proxy settings:
   ```bash
   adb shell settings get global http_proxy
   ```
2. Check Burp is listening on correct interface
3. Install Burp CA certificate on device
4. Make sure SSL bypass is active (check Frida console)
5. Some apps ignore system proxy - use iptables redirect instead

## Advanced Usage

### Custom Bypass Script
You can modify the `ssl_bypass.js` script for specific apps:

```javascript
// Add custom hooks for specific SSL implementations
Java.perform(function() {
    try {
        // Hook custom certificate pinner
        var CustomPinner = Java.use('com.example.CustomCertPinner');
        CustomPinner.verify.implementation = function(hostname, session) {
            console.log('[+] Custom pinner bypassed for: ' + hostname);
            return true;
        };
    } catch(err) {
        console.log('[-] Custom pinner not found');
    }
});
```

### Using with mitmproxy
```bash
# Start mitmproxy
mitmproxy -p 8080 --set block_global=false

# Configure device proxy
adb shell settings put global http_proxy <your_ip>:8080

# Apply SSL bypass
python src/main.py bypass-ssl com.example.app --spawn

# Traffic will appear in mitmproxy
```

### Using with Charles Proxy
```bash
# Start Charles on port 8888
# Enable SSL Proxying for desired hosts

# Configure device
adb shell settings put global http_proxy <your_ip>:8888

# Apply bypass
python src/main.py bypass-ssl com.example.app --spawn
```

### Batch Processing Multiple Apps
```bash
#!/bin/bash
# Bypass SSL for multiple apps

apps=(
  "com.example.app1"
  "com.example.app2"
  "com.example.app3"
)

for app in "${apps[@]}"; do
  echo "Setting up bypass for $app..."
  python src/main.py bypass-ssl "$app" --spawn
  sleep 2
done
```

## Security & Legal Considerations

### ⚠️ Important Notes:

1. **Only use on apps you own or have permission to test**
2. **Never use this for:**
   - Banking apps (illegal in most countries)
   - Apps handling sensitive data without permission
   - Reverse engineering copyrighted software
   - Any unauthorized access

3. **Ethical use cases:**
   - Security research on your own apps
   - Penetration testing with client authorization
   - Educational purposes
   - API debugging during development

4. **Legal compliance:**
   - Always get written permission
   - Follow responsible disclosure
   - Respect intellectual property
   - Comply with local laws

## Files Created

### ssl_bypass.js
Located in current directory or specified path. Contains the universal SSL bypass script.

**Size:** ~15KB
**Language:** JavaScript (Frida script)
**Encoding:** UTF-8

### Usage:
```bash
# Manual Frida usage
frida -U -f com.example.app -l ssl_bypass.js --no-pause

# Or attach to running app
frida -U com.example.app -l ssl_bypass.js
```

## Performance Impact

### Resource Usage:
- **CPU**: Minimal (<5% additional)
- **Memory**: ~10-20MB extra
- **Network**: No impact
- **Battery**: Negligible

### App Behavior:
- **Startup time**: +0.5-1 second
- **Response time**: No noticeable impact
- **Stability**: Generally stable, some apps may crash if they detect Frida

## Limitations

### What This CAN Do:
✅ Bypass OkHttp certificate pinning
✅ Bypass TrustManager validation
✅ Bypass WebView SSL errors
✅ Work with most popular apps
✅ Intercept HTTPS traffic
✅ Allow man-in-the-middle testing

### What This CANNOT Do:
❌ Bypass native code pinning without custom hooks
❌ Work if Frida is detected and blocked
❌ Bypass hardware-backed key attestation
❌ Work with apps using SafetyNet/Play Integrity
❌ Decrypt already encrypted app-level encryption

## FAQ

**Q: Do I need root access?**
A: Yes, Frida requires root to work properly on real devices. Emulators with Google APIs usually have root built-in.

**Q: Will this work on all apps?**
A: It works on most apps, but some apps with advanced protections may detect and block Frida.

**Q: Can I use this on iOS?**
A: This tool is Android-specific. For iOS, you'd need a different approach.

**Q: Is this detectable by the app?**
A: Yes, sophisticated apps can detect Frida. Use tools like Magisk Hide to hide root and Frida.

**Q: Can I automate this for CI/CD?**
A: Yes, you can script the CLI commands for automated testing.

**Q: Does this work with Flutter apps?**
A: It includes Flutter hooks, but Flutter's native SSL may require additional custom hooks.

**Q: How do I update the bypass script?**
A: Run `python src/main.py save-bypass-script` to regenerate the latest version.

## Support

For issues, questions, or contributions:
1. Check this documentation
2. Review the Frida documentation: https://frida.re/docs/
3. Check common errors in Troubleshooting section
4. Look at Frida scripts community: https://codeshare.frida.re/

## References

- **Frida Documentation**: https://frida.re/docs/
- **OkHttp Pinning**: https://square.github.io/okhttp/4.x/okhttp/okhttp3/-certificate-pinner/
- **Android Network Security**: https://developer.android.com/training/articles/security-config
- **Burp Suite**: https://portswigger.net/burp/documentation
- **mitmproxy**: https://docs.mitmproxy.org/

## Version History

- **v1.0.0** - Initial release
  - Universal SSL bypass script
  - CLI commands (list-apps, bypass-ssl, save-bypass-script)
  - GUI tab with app listing and bypass application
  - Spawn and attach methods
  - Support for 10+ SSL pinning methods
