
// Universal Android SSL Pinning Bypass Script
// Supports: OkHttp, TrustManager, SSLContext, Conscrypt, Cronet, Flutter, Xamarin, Apache HttpClient, WebView

console.log("[*] Universal SSL Pinning Bypass Started");

// ============================================
// 1. OkHttp 3.x Certificate Pinning Bypass
// ============================================
try {
    var CertificatePinner = Java.use('okhttp3.CertificatePinner');
    CertificatePinner.check.overload('java.lang.String', 'java.util.List').implementation = function(str, list) {
        console.log('[+] OkHttp3 Pinning Bypassed for: ' + str);
        return;
    };
    console.log('[+] OkHttp3 CertificatePinner bypass enabled');
} catch (err) {
    console.log('[-] OkHttp3 CertificatePinner not found');
}

// ============================================
// 2. TrustManager Bypass (Generic)
// ============================================
try {
    var X509TrustManager = Java.use('javax.net.ssl.X509TrustManager');
    var SSLContext = Java.use('javax.net.ssl.SSLContext');
    
    // Create a custom TrustManager that trusts all certificates
    var TrustManager = Java.registerClass({
        name: 'com.sensepost.test.TrustManager',
        implements: [X509TrustManager],
        methods: {
            checkClientTrusted: function(chain, authType) {
                console.log('[+] checkClientTrusted called, trusting all');
            },
            checkServerTrusted: function(chain, authType) {
                console.log('[+] checkServerTrusted called, trusting all');
            },
            getAcceptedIssuers: function() {
                return [];
            }
        }
    });
    
    // Replace TrustManager
    var TrustManagers = [TrustManager.$new()];
    var SSLContext_init = SSLContext.init.overload('[Ljavax.net.ssl.KeyManager;', '[Ljavax.net.ssl.TrustManager;', 'java.security.SecureRandom');
    SSLContext_init.implementation = function(keyManager, trustManager, secureRandom) {
        console.log('[+] SSLContext.init called, replacing TrustManager');
        SSLContext_init.call(this, keyManager, TrustManagers, secureRandom);
    };
    console.log('[+] TrustManager bypass enabled');
} catch (err) {
    console.log('[-] TrustManager bypass failed: ' + err);
}

// ============================================
// 3. SSLContext Bypass
// ============================================
try {
    var SSLContext = Java.use('javax.net.ssl.SSLContext');
    SSLContext.getDefault.implementation = function() {
        console.log('[+] SSLContext.getDefault() called');
        return this.getInstance('TLS');
    };
    console.log('[+] SSLContext bypass enabled');
} catch (err) {
    console.log('[-] SSLContext bypass failed');
}

// ============================================
// 4. Conscrypt SSLEngine Bypass
// ============================================
try {
    var ConscryptEngine = Java.use('com.android.org.conscrypt.ConscryptEngine');
    ConscryptEngine.setUseSessionTickets.implementation = function(useSessionTickets) {
        console.log('[+] ConscryptEngine.setUseSessionTickets bypassed');
        return;
    };
    console.log('[+] Conscrypt SSLEngine bypass enabled');
} catch (err) {
    console.log('[-] Conscrypt bypass not needed');
}

// ============================================
// 5. Cronet Bypass (Chrome Network Stack)
// ============================================
try {
    var CronetEngine = Java.use('org.chromium.net.CronetEngine');
    CronetEngine.enablePublicKeyPinningBypassForLocalTrustAnchors.implementation = function(enable) {
        console.log('[+] Cronet pinning bypass enabled');
        return true;
    };
    console.log('[+] Cronet bypass enabled');
} catch (err) {
    console.log('[-] Cronet not found');
}

// ============================================
// 6. Flutter Bypass
// ============================================
try {
    var HandshakeException = Java.use('io.flutter.plugin.common.MethodChannel$MethodCallHandler');
    if (HandshakeException) {
        console.log('[+] Flutter app detected - attempting bypass');
        // Flutter uses native SSL, need to hook at lower level
    }
} catch (err) {
    console.log('[-] Flutter bypass not needed');
}

// ============================================
// 7. Xamarin Bypass
// ============================================
try {
    var ServicePointManager = Java.use('System.Net.ServicePointManager');
    ServicePointManager.ServerCertificateValidationCallback.implementation = function() {
        console.log('[+] Xamarin ServerCertificateValidationCallback bypassed');
        return true;
    };
    console.log('[+] Xamarin bypass enabled');
} catch (err) {
    console.log('[-] Xamarin bypass not needed');
}

// ============================================
// 8. Apache HttpClient Bypass
// ============================================
try {
    var AbstractVerifier = Java.use('org.apache.http.conn.ssl.AbstractVerifier');
    AbstractVerifier.verify.overload('java.lang.String', '[Ljava.lang.String', '[Ljava.lang.String', 'boolean').implementation = function(host, cns, subjectAlts, strictWithSubDomains) {
        console.log('[+] Apache HttpClient verification bypassed for: ' + host);
        return;
    };
    console.log('[+] Apache HttpClient bypass enabled');
} catch (err) {
    console.log('[-] Apache HttpClient bypass not needed');
}

// ============================================
// 9. WebView SSL Error Bypass
// ============================================
try {
    var WebViewClient = Java.use('android.webkit.WebViewClient');
    WebViewClient.onReceivedSslError.implementation = function(view, handler, error) {
        console.log('[+] WebView SSL error bypassed');
        handler.proceed();
    };
    console.log('[+] WebView SSL bypass enabled');
} catch (err) {
    console.log('[-] WebView bypass not needed');
}

// ============================================
// 10. Network Security Config Bypass
// ============================================
try {
    var NetworkSecurityConfig = Java.use('android.security.net.config.NetworkSecurityConfig');
    NetworkSecurityConfig.isCleartextTrafficPermitted.implementation = function() {
        console.log('[+] Cleartext traffic permitted');
        return true;
    };
    console.log('[+] Network Security Config bypass enabled');
} catch (err) {
    console.log('[-] Network Security Config bypass not needed');
}

// ============================================
// 11. HostnameVerifier Bypass
// ============================================
try {
    var HostnameVerifier = Java.use('javax.net.ssl.HostnameVerifier');
    var AllHostsValid = Java.registerClass({
        name: 'com.test.AllHostsValid',
        implements: [HostnameVerifier],
        methods: {
            verify: function(hostname, session) {
                console.log('[+] Hostname verified (bypassed): ' + hostname);
                return true;
            }
        }
    });
    
    var HttpsURLConnection = Java.use('javax.net.ssl.HttpsURLConnection');
    HttpsURLConnection.setDefaultHostnameVerifier.implementation = function(hostnameVerifier) {
        console.log('[+] Setting custom HostnameVerifier (trust all)');
        this.setDefaultHostnameVerifier(AllHostsValid.$new());
    };
    console.log('[+] HostnameVerifier bypass enabled');
} catch (err) {
    console.log('[-] HostnameVerifier bypass failed: ' + err);
}

// ============================================
// 12. OkHttp 2.x Bypass (Legacy)
// ============================================
try {
    var CertificatePinner2 = Java.use('com.squareup.okhttp.CertificatePinner');
    CertificatePinner2.check.overload('java.lang.String', 'java.security.cert.Certificate').implementation = function(str, cert) {
        console.log('[+] OkHttp2 Pinning Bypassed for: ' + str);
        return;
    };
    console.log('[+] OkHttp2 CertificatePinner bypass enabled');
} catch (err) {
    console.log('[-] OkHttp2 not found');
}

console.log('[*] ====================================');
console.log('[*] Universal SSL Bypass Complete');
console.log('[*] All SSL/TLS connections should now work with any certificate');
console.log('[*] ====================================');
