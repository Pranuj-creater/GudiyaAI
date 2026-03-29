[app]
title = Gudiya AI
package.name = gudiya.ai
package.domain = org.gudiya
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,html,js,css,json,svg,mp3
version = 2.0
requirements = python3,kivy,flask,flask-cors,requests,python-dotenv,gtts,plyer,certifi,urllib3

orientation = portrait
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# Permissions
android.permissions = INTERNET, RECORD_AUDIO, MODIFY_AUDIO_SETTINGS, CAMERA, FLASHLIGHT, VIBRATE, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, ACCESS_FINE_LOCATION

# (Optional) Icon and Presplash
icon.filename = avatar.jpg
# presplash.filename = avatar.jpg

# Service (to run Flask in background if needed)
# services = GudiyaService:service.py

[buildozer]
log_level = 2
warn_on_root = 1
