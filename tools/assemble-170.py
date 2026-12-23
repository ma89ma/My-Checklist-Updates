import hashlib,json,pathlib,shutil
root=pathlib.Path('.')
parts=root/'release-parts/1.7.0'
apk=root/'checklist-moon-1.7.0.apk'
with apk.open('wb') as output:
    for i in range(1,6):
        with (parts/f'part-{i}').open('rb') as source:
            shutil.copyfileobj(source,output)
expected="0e72853f8a735a8a85506eda8abcd029020aab2edc8e2943b5b9ecaecf9cb136"
if hashlib.sha256(apk.read_bytes()).hexdigest()!=expected:
    raise SystemExit('APK checksum mismatch; publish aborted')
shutil.copyfile(apk,root/'checklist-moon.apk')
(root/'checklist-moon.json').write_text("{\n  \"versionCode\": 9,\n  \"versionName\": \"1.7.0\",\n  \"apkUrl\": \"https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.7.0.apk\",\n  \"sha256\": \"0e72853f8a735a8a85506eda8abcd029020aab2edc8e2943b5b9ecaecf9cb136\",\n  \"notes\": [\n    \"ضبط ویدئومسیج و نمایش دایره‌ای در گفت‌وگو\",\n    \"تبدیل ویس فارسی به متن روی گوشی با دریافت مدل ۵۳ مگابایتی\",\n    \"زیرساخت ورود گوگل و اعلان فوری؛ فعال‌سازی پس از اتصال سرویس واقعی\"\n  ]\n}",encoding='utf-8')
(root/'README.md').write_text("# HTM — original Checklist Moon Android app\n\nLatest release: **1.7.0**, versionCode 9.\n\n[Download the update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.7.0.apk)\n\nInstall over the existing app. Do not uninstall. Package remains `com.checklistmoon.app`; original signing identity is retained.\n\n## Added in 1.7.0\n- Record a video note through the phone camera, up to 20 seconds, then explicitly send it. The camera application controls camera selection; supported devices receive a front-camera hint. Video notes display in a circle.\n- Convert a stored chat voice message, up to five minutes, to Persian text on this device. The first use explicitly downloads a 53 MB Vosk model (about 110 MB installed). Machine transcripts need review.\n- Google sign-in and immediate FCM notification code is included but **disabled until real Firebase/Google service configuration is completed**. Email/password login and opt-in periodic background checks remain available.\n\n## Retained\nPrivate media attachments; explicitly shared company projects; biometric attendance; local folders, tasks, settings and meeting archive; company-code membership with owner approval; isolated company chats and private manager meeting inbox.\n\n## Validation\nAndroid unit tests, lint, release build and four interface suites passed for source commit `d7db44f32fe885e6e571015b8523a88d1f0d9df5`. Added speech-consent/transcript/video-note UI checks passed locally. Backend isolation and video-note/push-access checks passed. Real device acceptance is still required for camera capture and speech decoding.\nAPK SHA-256: `0e72853f8a735a8a85506eda8abcd029020aab2edc8e2943b5b9ecaecf9cb136`.\nOriginal signer SHA-256: `b1092e319889e56835d98df3cb404522bdb24ffaadac1e9faf61cdf0a1374c71`.\n",encoding='utf-8')
for i in range(1,6):
    (parts/f'part-{i}').unlink()
print('Verified original signed APK assembled')
