# HTM — original Checklist Moon Android app

Latest release: **1.4.0**, versionCode 6.

[Download the original-app update](https://raw.githubusercontent.com/ma89ma/My-Checklist-Updates/main/checklist-moon-1.4.0.apk)

Install over Checklist Moon 1.3.1. The display name is HTM; the package remains `com.checklistmoon.app` and the original signing certificate is retained. Do not uninstall to update. Existing folders, tasks, meeting history, visits, attendance and appearance choices remain local and are preserved.

This release connects the approved email/password account UI and pencil-edit profile to the existing HTMC Supabase project. Profiles include first/last name, username, contact number, job, bio and private avatar. Sessions are stored using Android Keystore-backed AES-GCM encryption. Signup may require email confirmation; return to the app and sign in after confirming. Google sign-in is visibly disabled because its provider is not configured. Real first registration, email delivery and device picker behavior require an on-device check by the user.

Local tasks, visits and attendance are not automatically cloud-synchronized. Online inter-user messaging and the private manager meeting inbox remain pending; the existing clearly disclosed SIM SMS meeting submission is retained.

Build and UI/native tests: https://github.com/ma89ma/My-Checklist-App/actions/runs/51420612343

APK SHA-256: `427785d7bcd17a8ef54dd61d3ca63cf03754a6583c750b04b6adcadc66074590`
Signing certificate SHA-256: `b1092e319889e56835d98df3cb404522bdb24ffaadac1e9faf61cdf0a1374c71`
