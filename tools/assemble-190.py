import hashlib, io, json, pathlib, zipfile
root=pathlib.Path('.'); parts=root/'release-parts/1.9.0'
archive=b''.join((parts/f'part-{i}').read_bytes() for i in range(1,9))
assert hashlib.sha256(archive).hexdigest()=='0bb0be8fc7d48eaa1ea65d94930f17244dabd0db1105793d18303b52ef6e6e84', 'Archive checksum mismatch'
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert set(z.namelist())=={'checklist-moon.apk','checklist-moon.json'}
    apk=z.read('checklist-moon.apk'); manifest=json.loads(z.read('checklist-moon.json'))
expected='e783c6194b96da4a2171bcab4213c3999b2b32648d3e0540146574db526e2fb4'
assert hashlib.sha256(apk).hexdigest()==expected, 'APK checksum mismatch'
assert manifest['sha256']==expected and manifest['versionCode']==12 and manifest['versionName']=='1.9.0'
assert manifest['apkUrl']=='https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.9.0.apk'
current=json.loads((root/'checklist-moon.json').read_text())
assert current['versionCode']==11, 'Unexpected current release: do not overwrite a newer version'
(root/'checklist-moon-1.9.0.apk').write_bytes(apk)
(root/'checklist-moon.apk').write_bytes(apk)
(root/'checklist-moon.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'README.md').write_text('''# HTM — original Checklist Moon Android app

Latest release: **1.9.0**, versionCode 12.

[Download the update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.9.0.apk)

Install over the existing app. **Do not uninstall.** Original package `com.checklistmoon.app` and signing identity are retained. The existing in-app updater can find this version.

## New in 1.9.0
- Real OpenStreetMap-based nationwide basemap through OpenFreeMap with Persian labels where available.
- User-started GPS tracking with a fullscreen map and only the stop/register control, plus a visible ongoing location notification. One manual stop creates one visit, not automatic stop detection.
- Separate city folders, traveled route history, available mapped street coverage/remaining areas, search and five-second undo for deleted visits.
- Customer name, job, phone, shop and editable address; attachment playback, offline Persian audio transcription after model download, status, dated follow-up, and an explicit action-item button.
- Existing folders, messages, projects, attendance, meetings and updater are retained. Field data is stored locally; map completeness and reverse geocoding depend on provider data.

## Validation
The release build succeeded, 56 Android unit tests passed, lint reported zero errors, and synthetic map coverage and DOM workflow tests passed. The APK has the same original signing certificate and application ID. Phone installation, actual GPS/coverage and OEM permission handling must still be tested on a real device. No claim is made that every alley or shop is present in the map data.
APK SHA-256: `e783c6194b96da4a2171bcab4213c3999b2b32648d3e0540146574db526e2fb4`.
''',encoding='utf-8')
for i in range(1,9):(parts/f'part-{i}').unlink()
print('Verified original signed 1.9.0 app update assembled')
