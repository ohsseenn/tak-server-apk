[app]
android.accept_sdk_license = True
android.api = 33
title = TAK Server
package.name = takserver
package.domain = org.tak
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,kivy
orientation = portrait
android.permissions = INTERNET,ACCESS_NETWORK_STATE,WAKE_LOCK
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
