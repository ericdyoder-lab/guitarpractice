# Woodshed Hour

A one-hour daily acoustic guitar practice tool: a block timer that counts into overtime, a metronome with accents and percussive sounds, a drum pedal with style grooves, rotating exercises and songs, and a practice log with streaks and tempo history.

**Open the app:** https://ericdyoder-lab.github.io/guitarpractice/

## Put it on your iPhone

1. Open the link above in **Safari**.
2. Tap the **Share** button, then **Add to Home Screen**.
3. Open Woodshed from the home screen. It runs full-screen and works offline.

Your practice data is saved on the device you use. Nothing you log is stored in this repository.

## Back up and move your data

**Progress → Backup → Download backup** saves one file with your routine, songs, practice log and metronome settings. **Restore from a backup** loads that file on another device or in a rebuilt copy. Keep a recent backup somewhere safe (iCloud Drive, Google Drive, email to yourself).

## Files

| File | What it is |
|---|---|
| `index.html` | The web app (built from `src/`) |
| `src/woodshed-hour.html` | The source page, the same page that runs as a Claude artifact |
| `build.py` | Wraps the source into `index.html` with the home-screen and offline extras |
| `manifest.webmanifest`, `sw.js`, `icons/` | Home-screen install and offline support |
| `kit/salamander/` | The recorded drum kit (Salamander Drumkit by Alexander Holm, CC BY-SA 3.0; see its README) |
| `SPEC.md` | Full description of features, data and design, enough to rebuild the tool |
| `CHANGELOG.md` | What changed in each version |
| `VERSIONING.md` | Version numbers, the release process, and how to roll back |
| `versions/` | Every release, still openable ([list](https://ericdyoder-lab.github.io/guitarpractice/versions/)) |

## Updating the app

The footer shows which version is running. Changes are made in Claude first, then released here as a new numbered version; old versions stay available and any release can be rolled back. The full process is in [VERSIONING.md](VERSIONING.md).

## Rebuilding it elsewhere

Give an AI assistant `SPEC.md` and `src/woodshed-hour.html` and ask it to recreate or extend the tool. Then restore your latest backup file.
