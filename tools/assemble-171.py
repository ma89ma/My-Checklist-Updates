import pathlib,hashlib,io,zipfile,json
root=pathlib.Path('.');parts=root/'release-parts/1.7.1'
archive=b''.join((parts/f'part-{i}').read_bytes() for i in range(1,3))
assert hashlib.sha256(archive).hexdigest()=='d30704df6766d83440a0d950591b7e297f81c1843e6e24dea1f7d2c5523a9bfc','Archive checksum mismatch'
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    apk=z.read('checklist-moon.apk')
    manifest=json.loads(z.read('checklist-moon.json'))
assert hashlib.sha256(apk).hexdigest()=="77f64f7d44b3f5d05e6ed5b14345f9e37fc0186d32eb7291c819983c48b6598c",'APK checksum mismatch'
assert manifest['sha256']=="77f64f7d44b3f5d05e6ed5b14345f9e37fc0186d32eb7291c819983c48b6598c" and manifest['versionCode']==10
(root/'checklist-moon-1.7.1.apk').write_bytes(apk)
(root/'checklist-moon.apk').write_bytes(apk)
(root/'checklist-moon.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'README.md').write_text("# HTM — original Checklist Moon Android app\n\nLatest release: **1.7.1**, versionCode 10.\n\n[Download the update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.7.1.apk)\n\nInstall over the existing app. **Do not uninstall.** Package and original signing identity are retained.\n\n## New in 1.7.1\n- Small pencil button on each local attendance record opens entry/exit date and time editing. Changes persist, duration updates, and corrected records show a manual-edit label. Invalid times are rejected without modifying the record; completed shifts cannot be reopened by clearing their exit.\n- Small three-dot button beside the Conversations title opens company selection and management, Telegram/Rubika notification archive and the owner meeting inbox. Those controls are hidden on the normal chat-list screen.\n\n## Existing\nOffline Persian voice transcription after an explicit first-use 53 MB model download; short video notes; private chat files; explicit project sharing; biometric attendance; company-code membership with manager approval; isolated company conversations and private meeting inbox; original folders, tasks, appearance settings and meeting archive.\n\nGoogle sign-in and immediate FCM notifications remain disabled until real Firebase/Google configuration is completed. Email/password and periodic background checks remain available.\n\n## Validation\nAndroid unit tests, release lint/build, four UI suites and backend access tests passed for commit `28ff961b42b534fdd6fd475ac19024bce8e0502b`.\nAttendance correction persistence/invalid-time rejection and collapsed company-menu behavior were tested. Original APK signing certificate was verified.\nAPK SHA-256: `77f64f7d44b3f5d05e6ed5b14345f9e37fc0186d32eb7291c819983c48b6598c`.\n",encoding='utf-8')
for i in range(1,3):(parts/f'part-{i}').unlink()
print('Verified original signed app update assembled')
