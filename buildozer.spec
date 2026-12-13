[app]
title = English Happy Adventure
package.name = englishhappy
package.domain = org.englishhappy
source.dir = .
source.include_exts = py,txt,png,ogg,md,csv
source.exclude_dirs = .venv,venv,.git,.buildozer,bin,tests,__pycache__
source.exclude_patterns = make_*.py,test_*.py
version = 3.0.0
requirements = python3,kivy==2.3.1
icon.filename = %(source.dir)s/assets/icon.png
orientation = portrait
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.minapi = 23
android.debug_artifact = apk
[buildozer]
log_level = 2
warn_on_root = 1
