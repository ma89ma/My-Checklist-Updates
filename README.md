# HTM — original Checklist Moon Android app

Latest release: **1.6.0**, versionCode 8.

[Download the original-app update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.6.0.apk)

Install over the existing Checklist Moon/HTM app. The package remains `com.checklistmoon.app` and the original signing certificate is retained. **Do not uninstall to update.** Existing folders, tasks, meeting history, projects, attendance and appearance settings are preserved.

## New in 1.6.0
- Private chat attachments: images, voice, video, PDF/text/ZIP/Word/Excel. Each file supports up to 50 MiB; chat video up to 20 seconds. Visible microphone recording inside the app supports up to five minutes. Selecting or recording does not send until the user presses Send.
- Inline image/audio/video playback after authorized download; documents open in an installed viewer. Private files are not exposed through public download links.
- Explicit project sharing uploads the selected local report and its attachments to the chosen company. Approved coworkers browse Shared company projects; local originals remain.
- Device biometric approval for attendance entry and exit, with an explicit settings switch for manual attendance on unsupported devices. No fingerprint template is collected. This confirms an enrolled device biometric, not an employee identity against a company biometric registry.
- Opt-in background notifications for company messages and the owner's meeting inbox. Android WorkManager checks about every 15 minutes; network, Doze, battery restrictions and force-stop may delay execution. This is scheduled synchronization, not immediate FCM push.

## Existing features
Email/password profiles with a small pencil edit button; company-code membership requests and owner approval; approved coworker contacts; tenant-isolated direct/group text conversations; private company-owner meeting inbox; ranks 1–5 and experience/challenge description panels; local project/attendance records; retained Telegram/Rubika notification-to-action archive; 15 palettes and three display modes.

A company owner cannot read another private conversation without being a participant. File reads require room membership or access to a published same-company project. Native HTTPS streams files, and session tokens stay outside JavaScript. Pending media and drafts are preserved for retries; confirmed meetings clear only an unchanged draft after acknowledgement.

Android requests microphone and notification permissions for their selected feature. Configure a strong biometric in phone security settings before enabling biometric attendance. Enable background notifications in app Settings. Real two-device delivery, microphone, biometric and device-specific background behavior still require acceptance testing on phones. Rubika notification import remains device-dependent; this release does not claim to resolve that separate capture issue. Stored-voice transcription and Google/phone-code login are not implemented.

Successful Android/native, interface and tenant/file security checks:
https://github.com/ma89ma/My-Checklist-App/actions/runs/51446527806

APK SHA-256: `55b859f49f2fd19f938b5ad3267c7b2d646642cd2e99e6c023ed6e5149e8f802`
Signing certificate SHA-256: `b1092e319889e56835d98df3cb404522bdb24ffaadac1e9faf61cdf0a1374c71`
