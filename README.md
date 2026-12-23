# HTM — original Checklist Moon Android app

Latest release: **1.5.0**, versionCode 7.

[Download the original-app update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.5.0.apk)

Install over the existing Checklist Moon/HTM app. The package remains `com.checklistmoon.app` and the original signing certificate is retained. **Do not uninstall to update.** Local folders, tasks, meeting history, projects, attendance and appearance settings are preserved.

This release adds company membership requests by company code, approval/rejection by the company owner, approved coworker contacts, private and group text conversations, and a company-owner-only meeting inbox. Company information and conversations are separated on the server; a company owner cannot read a private conversation without being a participant. Company creation requires a server-assigned operator role.

The profile remains email/password based, with first/last name, username, contact number, job, bio, private avatar and a small pencil edit button. A company code does not replace personal login. Confirm email before signing in where requested. Google sign-in remains unavailable.

Meeting answers support ranks 1–5, one main priority, and title/description panels for experience/challenge. Signed-in confirmation clearly identifies the selected company and sends over the internet to its private manager inbox. Acknowledged submissions are archived before clearing an unchanged draft; unknown/failed sends retain the draft and retry identity. There is no automatic SMS fallback. The signed-out legacy SIM SMS path remains explicitly disclosed.

Online chat is currently **text only**, refreshed while the chat is visible. Background push, online photo/video/voice/file messages and stored-voice transcription remain pending. Telegram/Rubika notification capture is a separate retained local archive, not full messenger account access; real Rubika capture remains device-dependent and needs testing.

Local projects, folders and attendance are not automatically uploaded or shared. Real two-device delivery, email onboarding and device-specific picker behavior require acceptance testing on phones.

Successful Android/native, interface and tenant-security checks:
https://github.com/ma89ma/My-Checklist-App/actions/runs/51439831517

APK SHA-256: `048c818bf3b7e31cae90ad706a4c771f3f9569466b78106dd5995bd80c017acc`
Signing certificate SHA-256: `b1092e319889e56835d98df3cb404522bdb24ffaadac1e9faf61cdf0a1374c71`
