# Versions and releases

## One source, two places

`src/woodshed-hour.html` is the single source of the tool. It runs in two places:

| Where | What it is | Saves practice data in |
|---|---|---|
| **Claude** (the Woodshed Hour artifact) | Where changes are made and tried first | Your Claude account (syncs across devices) |
| **Web app** (https://ericdyoder-lab.github.io/guitarpractice/) | The home-screen app, built from the same source | The device you use it on |

Both show their version in the footer, for example `Version 1.2.0 · 2026-12-14`. If the two numbers match, they're running the same code.

## Version numbers

`MAJOR.MINOR.PATCH`, for example `1.4.2`:

| Part | Goes up when | Example |
|---|---|---|
| **MAJOR** | A big redesign, or the saved-data format changes in a way older versions can't read | 2.0.0 |
| **MINOR** | A new feature, exercise set, song, groove or tab | 1.3.0 |
| **PATCH** | A fix or small adjustment: wording, a sound level, layout | 1.3.1 |

When MINOR goes up, PATCH resets to 0; when MAJOR goes up, both reset.

## Making a change (the release process)

1. **Ask Claude for the change.** Claude edits the source and republishes the Claude version, so you can try it there.
2. **Release.** Unless you say "hold the web release", the same step also:
   - bumps `APP_VERSION` and `APP_RELEASED` in the source;
   - adds an entry at the top of `CHANGELOG.md`;
   - runs `python3 build.py`, which builds `index.html`, gives the offline cache the new version's name, and archives the release in `versions/X.Y.Z/`;
   - commits with the message `vX.Y.Z: <summary>` and pushes.
3. **The web app updates itself.** GitHub Pages publishes within a minute or two. Open the app with a connection (or pull down to reload) and check the footer shows the new version.

If you said "hold", the change stays in Claude only. When you're happy with it, say "release it" and step 2 runs.

## Going back to an earlier version

- **Try an old version first:** every release stays open at `https://ericdyoder-lab.github.io/guitarpractice/versions/` (one link per version). An orange banner marks it as archived. It shares your saved data with the current app, so **download a backup first**.
- **Roll back for good:** tell Claude "roll back to 1.2.0". Claude restores that version's source as a **new** release (for example `1.4.1`, noted in the change log as a rollback of 1.4.0), republishes the Claude version and pushes the web app. Nothing is deleted, so you can always roll forward again.
- **Without Claude:** every release's complete page is in `versions/X.Y.Z/index.html`, and its source is in the commit named `vX.Y.Z: …` (GitHub → Commits). Copy that commit's `src/woodshed-hour.html` into the current source, bump the version, run `build.py`, and push.

## Your data across versions

- Every version reads the same saved data on a device. Newer versions keep any data they don't recognise, so trying an older version won't wipe settings a newer one added (from 1.0.0 onwards).
- A MAJOR release may change the data format. Download a backup before opening an older MAJOR version.
- Backups record the version that made them (`appVersion`).
