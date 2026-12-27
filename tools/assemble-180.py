import pathlib,hashlib,io,zipfile,json
root=pathlib.Path('.');parts=root/'release-parts/1.8.0'
archive=b''.join((parts/f'part-{i}').read_bytes() for i in range(1,3))
assert hashlib.sha256(archive).hexdigest()=='eaa7c0179edc3802dc69024b9696455c3d6c5ff82c9154d64151ef1b9c7f92a0','Archive checksum mismatch'
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert set(z.namelist())=={'checklist-moon.apk','checklist-moon.json'}
    apk=z.read('checklist-moon.apk');manifest=json.loads(z.read('checklist-moon.json'))
assert hashlib.sha256(apk).hexdigest()=='2119c7101c8c890d7445a3824e05c89e26fd0e2380d8ff52d5b7f3b83d4836ba','APK checksum mismatch'
assert manifest['sha256']=='2119c7101c8c890d7445a3824e05c89e26fd0e2380d8ff52d5b7f3b83d4836ba' and manifest['versionCode']==11 and manifest['versionName']=='1.8.0'
(root/'checklist-moon-1.8.0.apk').write_bytes(apk)
(root/'checklist-moon.apk').write_bytes(apk)
(root/'checklist-moon.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'README.md').write_text('''# HTM — original Checklist Moon Android app

Latest release: **1.8.0**, versionCode 11.

[Download the update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.8.0.apk)

Install over the existing app. **Do not uninstall.** Original package `com.checklistmoon.app` and signing identity are retained. Update team members' apps too for the new chat behavior.

## New in 1.8.0
- Compact searchable chat list, unread counts, date separators, small company menu, full-height chat and fixed composer.
- Reply to messages; inline photos and photo albums; multiple attachments in one message. Attachment actions live in a small bottom sheet.
- Tap the circular recording button to switch voice/video modes. Hold to open the internal recorder, with timer, pause/resume, cancel and explicit Send. Video notes use a circular camera preview with camera switching where supported.
- Server-enforced shared message pins and unpin. The 20-pin cap is mentioned only when exceeded.
- Delete selected messages or clear chat history for yourself; choose deletion for the other participant or group members when authorized. Success text reflects server acknowledgement.
- Five-second Undo for chat deletion and existing local deletions (folders, tasks, incoming items, draft attachments and meeting answers). Local undo survives immediate app reopening; server expiry is authoritative for shared deletion.
- Select and delete attendance records with undo; the existing small time-edit pencil remains. Local projects can also be deleted with undo.

## Existing
Original folders, action items, Telegram/Rubika notification capture, meeting form/archive, 15 palettes and three modes, email/profile login, company approval/isolation, private manager meeting inbox, project sharing, biometric attendance and offline Persian voice transcription after model download.
Google login and instant FCM push remain disabled until real service configuration is completed. Existing periodic background checks remain available.

## Validation
Release unit tests, lint/build, five browser UI suites and database access/contract tests passed for source commit `9928f43983f2db265469bb4b4057c170a3a270da`.
Tests cover the 20+1 pin case, removal, self/both deletion, failed-delete honesty, five-second undo/expiry, selected attendance deletion, draft preservation, 320px layout, media-node retention and company/private-chat isolation.
The chat database migration was applied to the existing backend. No destructive local database upgrade was introduced. APK signing certificate was verified against the original.
Real microphone/camera, OEM permission handling and installation over the existing app require device acceptance.
APK SHA-256: `2119c7101c8c890d7445a3824e05c89e26fd0e2380d8ff52d5b7f3b83d4836ba`.
''',encoding='utf-8')
for i in range(1,3):(parts/f'part-{i}').unlink()
print('Verified original signed app update assembled')
