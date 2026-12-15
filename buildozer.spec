[app]
title = TAK Server
package.name = takserver
package.domain = org.tak
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0
orientation = portrait
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.archs = arm64-v8a
android.accept_sdk_license = True
android.api = 33
android.build_tools = 33.0.2
android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/25.2.9519653

[buildozer]
log_level = 2
warn_on_root = 1
