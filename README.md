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
| `SPEC.md` | Full description of features, data and design, enough to rebuild the tool |
| `CHANGELOG.md` | What changed and when |

## Updating the app

1. Edit `src/woodshed-hour.html`.
2. Run `python3 build.py`.
3. Change `CACHE` in `sw.js` (for example `woodshed-v2`) so phones pick up the new version.
4. Commit and push. GitHub Pages updates within a minute or two.

## Rebuilding it elsewhere

Give an AI assistant `SPEC.md` and `src/woodshed-hour.html` and ask it to recreate or extend the tool. Then restore your latest backup file.
