# HTM — original Checklist Moon Android app

Latest release: **1.7.0**, versionCode 9.

[Download the update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.7.0.apk)

Install over the existing app. Do not uninstall. Package remains `com.checklistmoon.app`; original signing identity is retained.

## Added in 1.7.0
- Record a video note through the phone camera, up to 20 seconds, then explicitly send it. The camera application controls camera selection; supported devices receive a front-camera hint. Video notes display in a circle.
- Convert a stored chat voice message, up to five minutes, to Persian text on this device. The first use explicitly downloads a 53 MB Vosk model (about 110 MB installed). Machine transcripts need review.
- Google sign-in and immediate FCM notification code is included but **disabled until real Firebase/Google service configuration is completed**. Email/password login and opt-in periodic background checks remain available.

## Retained
Private media attachments; explicitly shared company projects; biometric attendance; local folders, tasks, settings and meeting archive; company-code membership with owner approval; isolated company chats and private manager meeting inbox.

## Validation
Android unit tests, lint, release build and four interface suites passed for source commit `d7db44f32fe885e6e571015b8523a88d1f0d9df5`. Added speech-consent/transcript/video-note UI checks passed locally. Backend isolation and video-note/push-access checks passed. Real device acceptance is still required for camera capture and speech decoding.
APK SHA-256: `0e72853f8a735a8a85506eda8abcd029020aab2edc8e2943b5b9ecaecf9cb136`.
Original signer SHA-256: `b1092e319889e56835d98df3cb404522bdb24ffaadac1e9faf61cdf0a1374c71`.
