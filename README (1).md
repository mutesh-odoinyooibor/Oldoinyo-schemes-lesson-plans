# Scheme & Lesson Plan Builder – Android app

A WebView app that runs your builder fully on the phone (works offline; schemes are kept in the phone's storage).
PDFs/Word files are saved to **Downloads/SchemeBuilder** and offered to open.

## Get the APK (no Android Studio needed)
1. Create a free GitHub repository and upload everything in this folder.
2. Open the **Actions** tab → **Build APK** → **Run workflow**.
3. When it finishes, download **SchemeBuilder-debug-apk** → unzip → install `app-debug.apk` on the phone
   (allow "install unknown apps" when asked).

## Or build in Android Studio
File → Open → this folder → let Gradle sync → Build → Build APK(s).

## Learning outcomes
Outcomes are now chosen in this order:
1. `app/src/main/assets/www/outcomes.js` – curriculum-design outcomes you supply (see below).
2. The lesson notes already inside the app (Agriculture and Integrated Science, Grades 7–9) – each lesson's outcomes
   are written from the exact note section that lesson covers, so outcomes and notes agree.
3. Only if neither exists, the old generic template wording is used.

### Adding KICD curriculum-design outcomes for other learning areas
Fill `tools/outcomes_template.csv` (one row per outcome, copy the "Specific Learning Outcomes" from the KICD design),
then run `python3 tools/build_outcomes.py your_file.csv` and rebuild the APK.
Sub-strand and area names must match the app's library list exactly.
