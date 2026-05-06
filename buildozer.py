[app]

title = VibeMatch
package.name = vibematch
package.domain = org.vibematch
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,db
version = 1.0.0

# Include the SQLite database in the APK
source.include_patterns = movies.db

requirements = python3,kivy,pillow

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.ndk_api = 21
android.archs = arm64-v8a

android.presplash_color = #0f0f1a
android.permissions =
android.allow_backup = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1