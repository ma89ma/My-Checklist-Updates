# HTM — original Checklist Moon Android app

Latest release: **1.7.1**, versionCode 10.

[Download the update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.7.1.apk)

Install over the existing app. **Do not uninstall.** Package and original signing identity are retained.

## New in 1.7.1
- Small pencil button on each local attendance record opens entry/exit date and time editing. Changes persist, duration updates, and corrected records show a manual-edit label. Invalid times are rejected without modifying the record; completed shifts cannot be reopened by clearing their exit.
- Small three-dot button beside the Conversations title opens company selection and management, Telegram/Rubika notification archive and the owner meeting inbox. Those controls are hidden on the normal chat-list screen.

## Existing
Offline Persian voice transcription after an explicit first-use 53 MB model download; short video notes; private chat files; explicit project sharing; biometric attendance; company-code membership with manager approval; isolated company conversations and private meeting inbox; original folders, tasks, appearance settings and meeting archive.

Google sign-in and immediate FCM notifications remain disabled until real Firebase/Google configuration is completed. Email/password and periodic background checks remain available.

## Validation
Android unit tests, release lint/build, four UI suites and backend access tests passed for commit `28ff961b42b534fdd6fd475ac19024bce8e0502b`.
Attendance correction persistence/invalid-time rejection and collapsed company-menu behavior were tested. Original APK signing certificate was verified.
APK SHA-256: `77f64f7d44b3f5d05e6ed5b14345f9e37fc0186d32eb7291c819983c48b6598c`.
