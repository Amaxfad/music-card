[app]

title = MusicCard
package.name = musiccard
package.domain = org.example

version = 1.0.0

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,mp3

requirements = python3,kivy,pygame,android

orientation = portrait
fullscreen = 1

android.permissions = INTERNET, READ_EXTERNAL_STORAGE

android.minapi = 21
android.ndk = 23b
android.sdk = 30

icon.filename = 
presplash.filename = 

author = Dmitry
email = dimonbromll@gmail.com
description = Musical greeting card

log_level = 2

warn_on_root = 1