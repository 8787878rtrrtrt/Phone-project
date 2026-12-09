[app]
title = Samsung Galaxy A57
package.name = samsungphone
package.domain = com.mrtime
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,ttf
version = 1.0
requirements = python3,kivy,pillow
orientation = portrait
fullscreen = 1
android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1
