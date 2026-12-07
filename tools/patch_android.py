import re, pathlib
p = pathlib.Path('android/app/src/main/AndroidManifest.xml')
s = p.read_text(encoding='utf-8')
perms = '''    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE"/>
    <uses-permission android:name="android.permission.CHANGE_WIFI_MULTICAST_STATE"/>
    <uses-permission android:name="android.permission.MANAGE_EXTERNAL_STORAGE"/>
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" android:maxSdkVersion="32"/>
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" android:maxSdkVersion="29"/>
'''
if 'MANAGE_EXTERNAL_STORAGE' not in s:
    s = s.replace('<application', perms + '    <application', 1)
    s = s.replace('<application', '<application android:usesCleartextTraffic="true" android:requestLegacyExternalStorage="true"', 1)
s = re.sub(r'android:label="[^"]*"', 'android:label="انتقال فایل"', s, count=1)
p.write_text(s, encoding='utf-8')
print(s)

# --- force compileSdk 36 for all modules (plugins compiled against 34 fail) ---
import os
kts = pathlib.Path('android/build.gradle.kts')
grv = pathlib.Path('android/build.gradle')
if kts.exists():
    b = kts.read_text(encoding='utf-8')
    if 'compileSdkVersion(36)' not in b:
        snippet = '''subprojects {
    afterEvaluate {
        extensions.findByName("android")?.withGroovyBuilder {
            "compileSdkVersion"(36)
        }
    }
}

'''
        kts.write_text(snippet + b, encoding='utf-8')
    print(kts.read_text(encoding='utf-8'))
elif grv.exists():
    b = grv.read_text(encoding='utf-8')
    if 'compileSdkVersion 36' not in b:
        snippet = '''subprojects {
    afterEvaluate { p ->
        if (p.hasProperty('android')) {
            p.android { compileSdkVersion 36 }
        }
    }
}

'''
        grv.write_text(snippet + b, encoding='utf-8')
    print(grv.read_text(encoding='utf-8'))
