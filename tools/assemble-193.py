import hashlib,io,json,pathlib,zipfile
root=pathlib.Path('.')
v2=json.loads((root/'checklist-moon-v2.json').read_text())
expected='0da401dfb41251821adc78f58d89076a2d9efc75dd17f13dd4ab79373308fcbd'
archive_sha='d324f080b97f38e6fe69fbb995879f2c814293a08915bb46b1b704b9d5078f6c'
assert v2['versionCode']==15 and v2['versionName']=='1.9.3' and v2['sha256']==expected and v2['archiveSha256']==archive_sha
assert v2['format']=='apk-zip-parts-v1' and len(v2['parts'])==8
raw=[]
for i,entry in enumerate(v2['parts'],1):
    assert entry['url']==f'https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/update-chunks/15/part-{i}'
    data=(root/f'update-chunks/15/part-{i}').read_bytes()
    assert len(data)==entry['size'] and hashlib.sha256(data).hexdigest()==entry['sha256']
    raw.append(data)
archive=b''.join(raw)
assert hashlib.sha256(archive).hexdigest()==archive_sha
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert z.namelist()==['checklist-moon.apk']
    apk=z.read('checklist-moon.apk')
assert len(apk)==46267703 and hashlib.sha256(apk).hexdigest()==expected
legacy=json.loads((root/'checklist-moon.json').read_text())
assert legacy['versionCode']<15 or (legacy['versionCode']==15 and legacy['sha256']==expected), 'Do not downgrade or replace different same-version APK'
feed={k:v2[k] for k in ('versionCode','versionName','sha256','notes')}
feed['apkUrl']='https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.9.3.apk'
(root/'checklist-moon-1.9.3.apk').write_bytes(apk)
(root/'checklist-moon.apk').write_bytes(apk)
(root/'checklist-moon.json').write_text(json.dumps(feed,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(root/'README.md').write_text('''# HTM — original Checklist Moon Android app

Latest version: **1.9.3** (versionCode 15).

[Download or update HTM](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.9.3.apk)

Install over the existing app; do not uninstall. Both old and new versions can check for updates in the app. New installations use the same signed APK.

- City and visit deletion with restoration, direct voice recording, direct offline voice-to-text.
- Original package and signing identity retained. Firebase instant background push remains unconfigured.
- APK SHA-256: `0da401dfb41251821adc78f58d89076a2d9efc75dd17f13dd4ab79373308fcbd`.
''',encoding='utf-8')
print('Verified signed 1.9.3 legacy APK assembled.')
