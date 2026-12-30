# HTM — original Checklist Moon Android app

Latest release: **1.9.1**, versionCode 13.

[Download the update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.9.1.apk)

Install over the existing app. **Do not uninstall.** Original package `com.checklistmoon.app` and signing identity are retained.

## New in 1.9.1
- Neshan-inspired map with real OpenStreetMap/OpenFreeMap tiles, Persian street labels, compact controls, day/night modes and GPS recentering; previous city, route, archive and manual visit features retained.
- Chat voice recording with local live Persian speech recognition after the one-time model download, option to compose editable text or send audio, and expandable transcripts of sent and received voice messages. Circular video messages with preview, elapsed ring, pause and camera switch.
- Per-account notification settings, sender announcement using an installed offline Persian TTS voice, sound, vibration, preview and meeting controls. Immediate background push still requires Firebase configuration; scheduled background checking remains available.

## Validation
The signed release build succeeded, 63 Android unit tests passed, lint reported zero errors, and browser tests verified chat, actual map provider and notification settings. Real-device camera, microphone, GPS, Persian TTS and network delivery still need testing. Map data completeness varies. No private source or signing material is included.
APK SHA-256: `63b5e3ccf7ca3bfa1b624979a1e3367ea04b0945dfa1d2e70420378b66c017e6`.
