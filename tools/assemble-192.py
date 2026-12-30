import hashlib,io,json,pathlib,zipfile
root=pathlib.Path('.')
v2=json.loads((root/'checklist-moon-v2.json').read_text())
expected='f06ad5360dfd98328cf03695542e7ccd7b73fbda65ebff084e65436a578c4082'; archive_sha='c0129d64521b5d0b759f0a5e130fd45ef36138ce114fc0f88f1e2dbe6f4237c1'
assert v2['versionCode']==14 and v2['versionName']=='1.9.2' and v2['sha256']==expected and v2['archiveSha256']==archive_sha
assert v2['format']=='apk-zip-parts-v1'
raw=[]
for i,entry in enumerate(v2['parts'],1):
    assert entry['url']==f'https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/update-chunks/14/part-{i}'
    data=(root/f'update-chunks/14/part-{i}').read_bytes()
    assert len(data)==entry['size'] and hashlib.sha256(data).hexdigest()==entry['sha256']
    raw.append(data)
archive=b''.join(raw)
assert hashlib.sha256(archive).hexdigest()==archive_sha
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert z.namelist()==['checklist-moon.apk']
    apk=z.read('checklist-moon.apk')
assert hashlib.sha256(apk).hexdigest()==expected
legacy=json.loads((root/'checklist-moon.json').read_text())
assert legacy['versionCode'] in (11,12,13), 'Do not overwrite current or newer release'
feed={k:v2[k] for k in ('versionCode','versionName','sha256','notes')}
feed['apkUrl']='https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.9.2.apk'
(root/'checklist-moon-1.9.2.apk').write_bytes(apk)
(root/'checklist-moon.apk').write_bytes(apk)
(root/'checklist-moon.json').write_text(json.dumps(feed,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(root/'README.md').write_text('''# HTM — original Checklist Moon Android app

Latest version: **1.9.2** (versionCode 14). Install over the existing app; do not uninstall.

- No fixed five-minute duration limit for recording/transcribing voice notes; compressed live AAC, WAV fallback, per-file server capacity and device space still apply.
- Cumulative 1.9.1 map, speech, circular video and notification improvements.
- VersionCode 14 supports verified multipart self-update. Future signed updates can be advertised through checklist-moon-v2.json without waiting for a GitHub Actions assembly job. Older clients still require the legacy APK/manifest.
- The Android APK retains the original package and signing certificate. Real phone recording, GPS, camera and notification handling should be tested. Firebase instant background push is not yet configured.
- APK SHA-256: `f06ad5360dfd98328cf03695542e7ccd7b73fbda65ebff084e65436a578c4082`.
''',encoding='utf-8')
# Retain immutable parts for v2 clients. Only signed APK bytes and public release metadata are staged.
print('Verified signed 1.9.2 legacy APK assembled.')
