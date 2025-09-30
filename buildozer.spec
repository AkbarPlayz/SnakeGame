[app]
title = Snake Game
package.name = snakegame
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
main.py = main.py
version = 1.0
icon.filename = %(source.dir)s/icon.png
orientation = landscape
android.permissions = INTERNET
requirements = python3,kivy
fullscreen = 1

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.api = 30
android.minapi = 21
android.sdk = 30
android.ndk = 23b
android.ndk_api = 21
android.package_format = apk
dist_dir = bin