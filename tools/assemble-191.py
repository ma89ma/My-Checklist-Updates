import hashlib, io, json, pathlib, zipfile
root=pathlib.Path('.'); parts=root/'release-parts/1.9.1'
archive=b''.join((parts/f'part-{i}').read_bytes() for i in range(1,9))
assert hashlib.sha256(archive).hexdigest()=='316ffd2132c4feccea736904ccb7748865a2d3ece78e97738438b0705e21f022', 'Archive checksum mismatch'
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert set(z.namelist())=={'checklist-moon.apk','checklist-moon.json'}
    apk=z.read('checklist-moon.apk'); manifest=json.loads(z.read('checklist-moon.json'))
expected='63b5e3ccf7ca3bfa1b624979a1e3367ea04b0945dfa1d2e70420378b66c017e6'
assert hashlib.sha256(apk).hexdigest()==expected, 'APK checksum mismatch'
assert manifest['sha256']==expected and manifest['versionCode']==13 and manifest['versionName']=='1.9.1'
assert manifest['apkUrl']=='https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.9.1.apk'
current=json.loads((root/'checklist-moon.json').read_text())
assert current['versionCode'] in (11,12), 'Unexpected current release: do not overwrite a newer version'
(root/'checklist-moon-1.9.1.apk').write_bytes(apk)
(root/'checklist-moon.apk').write_bytes(apk)
(root/'checklist-moon.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'README.md').write_text('''# HTM — original Checklist Moon Android app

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
''',encoding='utf-8')
for i in range(1,9):(parts/f'part-{i}').unlink()
print('Verified original signed 1.9.1 app update assembled')
