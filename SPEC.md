# Woodshed Hour: specification

This document describes everything the tool does, how its data is shaped, and why it was built the way it is. With this file and `src/woodshed-hour.html`, a developer or an AI assistant can rebuild, port or extend the tool from scratch.

## 1. Purpose

A personal practice console for one hour of acoustic guitar a day. The player is an advanced beginner working on:

- **Rhythm and musicality**: steady time, strumming dynamics, bluegrass rhythm (boom-chuck, bass runs, G run), standard folk/rock/country progressions and simple "campfire" versions of favourite songs.
- **Major scale fluency** (Justin Guitar's *Major Scale Maestro* course) and learning the notes on the fretboard.
- **Fiddle-tune melodies** from Bryan Sutton's bluegrass guitar course (ArtistWorks).
- **Fingerstyle** (alternating-thumb / Travis picking).
- **A small repertoire** of songs and tunes to keep in rotation.

Aesthetic and taste: folk, acoustic, bluegrass/country and classic rock. Sparse and organic. Percussion should be "felt, not heard".

## 2. Structure

One self-contained HTML page (no build tools, no frameworks). Six tabs:

| Tab | Job |
|---|---|
| **Practice** | Today's hour as a setlist, the block being played (timer, metronome/drums, instructions), session logging |
| **Drums** | Full drum-pedal controls and the groove browser |
| **Tools** | Circle of fifths, scale diagrams, CAGED shapes, key chart, capo & transpose; each can pop out |
| **Plan** | Edit the routine (blocks, minutes, order) and load templates |
| **Library** | Every exercise as a card, campfire songs, repertoire, custom exercises |
| **Progress** | Streak, minutes, calendar, time by focus, repertoire freshness, tempo history, practice log, backup |

Visual identity: "a practice console". Fonts Bricolage Grotesque (display), IBM Plex Sans (body), IBM Plex Mono (numbers). Palette tokens on `:root` with full dark-mode versions: earth tones: terracotta accent (light #9A4C29, dark #E08A5C) on sand and cream neutrals with dark-brown ink, one colour per focus area (warm-up taupe, rhythm ochre, scale slate teal, melody olive, fingerstyle plum, songs brick); all text colours meet WCAG AA. Home-screen icon: dark walnut with an amber soundhole. The hour is drawn as a guitar neck: one segment per block, a fret line every 5 minutes, a playhead.

## 3. Focus areas (categories)

`warmup`, `rhythm` ("Rhythm & time"), `scale` ("Major scale"), `melody` ("Melody & soloing"), `finger` ("Fingerstyle"), `play` ("Songs & musicality").

## 4. Exercises

Each exercise: `id, cat, name, src (source label), min (default minutes), tempo (track BPM?), bpm (default), desc, tip`, optional `url` + `linkLabel`, `course`, `rotate`, `daily`, `chords`, `beats` (default metronome meter), `song`, `links`.

Every rhythm-category exercise also links to Justin Guitar's Strumming Machine.

### Built-in library (abridged)

- **Warm-up**: chromatic finger walk; one-minute chord changes; open-string picking with the click.
- **Rhythm & time**: boom-chuck in G/C/D; bass runs; the G run; Old Faithful strumming; subdivision ladder; click on 2 and 4.
  - *Strumming drills* (`course:'dyn'`, Justin Guitar *Strumming Dynamics* course, each links to its lesson): switching strum patterns, fills, builds, volume levels, backbeat accent, holding the backbeat, muting the backbeat, percussive backbeat hit, the push, all-down 8ths and palm mute, 6/8 strumming.
  - *Guitar At Work drills* (`course:'strum'`, YouTube "Strumming Drills - Essential Right Hand Technique", linked at the drill's timestamp): eighths to sixteenths on one chord (76 BPM, 2 bars each then 1 bar each, never speed up); moving accent (accent walks through all eight eighth-note positions, 4 then 2 then 1 bar each).
  - *Chord progressions* (`course:'prog'`, shown with a chord chart): I–IV–V boom-chuck (G C D); I–V–vi–IV; I–vi–IV–V; 12-bar blues shuffle in A; I–♭VII–IV (D C G); country waltz in 3/4; ragtime changes (G E7 A7 D7); bass walks between G, C, D; minor descent (Am G F E); vi–IV–I–V.
- **Major scale**: *Major Scale Maestro + fretboard notes* (combined 15-minute block, see §7); scale pattern with the click; sequences in thirds; say the degrees; scale on one string; connect two patterns; standalone 5-minute *Fretboard notes in C major*.
- **Melody**: fiddle-tune melody (follows the "learning now" tune); melody by ear; improvise over a backing track; land on chord tones; call and response.
- **Fingerstyle**: steady thumb; Travis pattern through the changes; pinches and even arpeggios.
- **Songs & musicality**: play a song start to finish; record and listen back; jam over a backing track; tune as a jam.

Custom exercises can be added in the Library (name, focus, minutes, source, description, track tempo).

## 5. Rotating blocks

Some blocks pick what to play instead of being fixed:

| Block id | Name | Picks from | Rule |
|---|---|---|---|
| `rp` | Repertoire run-through | repertoire songs, style `flat` | longest since last played; not one already used elsewhere in today's routine |
| `fr` | Fingerstyle song run-through | repertoire songs, style `finger` | same |
| `dr` | Strumming drill | `course` `dyn` + `strum` | longest since last done |
| `rs` | Daily rhythm: songs & progressions | campfire songs (newest first), then progressions | **one current pick that stays until changed**; adding a campfire song makes it current |
| `m1` | Fiddle-tune melody | the song marked "learning now" | fixed until the player changes it |

Rotation blocks show a dropdown to choose a different item and a **Next →** button that advances one item per click (cycling). Per-day picks are stored in the day's run state (`run.song`, `run.drill`); the daily-rhythm pick is stored in the routine (`rhythmCur`).

## 6. Repertoire and campfire songs

- **Repertoire** (`routine.songs`): `{id, name, style:'flat'|'finger', note, links[], groove?}`. Seed list: Big Sciota, Friend of the Devil (two YouTube links), Bill Cheatham (flatpick); The Boxer, Landslide, Pancho & Lefty, Don't Think Twice It's All Right (fingerstyle). One song can be marked **learning now** (`routine.learning`, default Bill Cheatham); the fiddle-tune block then becomes that song. Each song also appears as its own exercise (`song:<id>`). Progress shows last played, run count, and flags songs untouched for 10+ days.
- **Campfire songs** (`routine.campfire`): `{id, name, links[], chords, strum, note, bpm?, added}`. They live in the daily rhythm block. Added in the Library or seeded in code (`SEED_CAMPFIRE`, merged once per id via `routine.cfSeen`, becoming current). Current seed: *Imagine (John Lennon)*: verse C Cmaj7 F; pre-chorus F Am Dm F G G7; chorus F G C E7; steady down-strums, ~75 BPM.

## 7. Daily fretboard notes

From a YouTube lesson on learning the fretboard through the C major scale. Each day (rotating by date) gives:

- **One string**: natural notes with fret numbers (e.g. D string: D0 E2 F3 G5 A7 B9 C10 D12). Walk them open to 12th fret and back, saying each name; 4 picks per note, then 2, then 1.
- **One two-string set**: C-D-E (1-2-3) on one string, F-G-A (4-5-6) on the next, B (7) one fret below C. Sets: A+D 3rd fret; D+G 10th; low E+A 8th; G+B 5th (the F-G-A half moves up one fret onto the B string); B+high E 1st; A+D 15th.

Standalone block: 0–2 min string, 2–4 min set, 4–5 min improvise in the set (current step highlighted). Combined with Major Scale Maestro: the same string/set shown as "today's fretboard focus" without timings. Rule: there is no "8" in the scale; returning to C is 1 again.

## 8. Routine and templates

Routine = ordered blocks `{id, exId, min}` (target 60 minutes; the Plan tab shows over/under). Templates (each 60 min):

- **Balanced hour**: warm-up 5, strumming drill 5, daily rhythm 5, MSM + fretboard 15, fiddle tune 10, fingerstyle song 10, repertoire 10.
- **Rhythm day**: open-string warm-up 5, eighths→sixteenths 5, moving accent 5, backbeat accent 5, the push 5, strumming drill 5, daily rhythm 10, repertoire 15, fretboard 5.
- **Scale & solo day**, **Fingerstyle day**, **Tune day**.

## 9. Practising (Practice tab)

- **Timer** per block counts down; at zero it **chimes once and counts up** as overtime (shown "+m:ss" in accent colour) until the player presses Mark done / Finish block. Space bar starts/pauses.
- **Actual time** is banked per block (`run.played`, seconds) whenever the clock stops; a done block can be **continued** to add time; Restart clears its time.
- **Today's hour list**: each row shows `played / planned` live; the box ticks itself when played ≥ planned and the played numerals turn green. A **Total** row shows actual vs planned for the hour.
- **Logging**: feel rating (Rough … In the pocket), notes, Save session. Minutes per block = actual time if timed (≥30 s), else planned minutes when ticked without the timer.
- **Reopen** a saved session from Progress: its blocks load into Practice (today's work is set aside), time can be added, then Save changes (updates the same entry) or Discard.
- **Midnight autosave**: unsaved practice from a finished day becomes a session (`auto:true`), either at midnight if the page is open or on next open. Blocks played ≥30 s count as done.

## 10. Metronome

- Tempo (30–260), time signature (2/4, 3/4, 4/4, 6/4), sound, accents, per-beat sounds.
- **Accents**: tap beat circles to toggle; remembered per time signature (default beat 1).
- **Sounds** (synthesized with Web Audio): beep, wood block, hi-hat (open on accents), shaker, rim click, cowbell, djembe (bass on accents, tone otherwise), and per beat also "silent (rest)".
- **Per-exercise memory**: tempo, meter, sound, accents, per-beat sounds, click/drums mode and groove are saved per exercise (songs by song id, rotating drills by drill id) in `routine.metro[key]`.
- Exercises can set a default meter (`beats`); songs can set a default groove (`groove`), which switches the metronome to drums the first time.

## 11. Drum pedal

Inspired by hardware drum pedals; original implementation.

- **Kit** (synthesized): kick, snare, cross-stick, hi-hat, open hat, ride, crash, brushes, shaker, cajon bass, cajon slap, tambourine, tom, floor tom, wood block, sticks (count-in).
- **Recorded acoustic kit** (default; `wh.kit` = `acoustic` or `synth`): 90 samples: 59 from the Salamander Drumkit by Alexander Holm (CC BY-SA 3.0), 31 public-domain (CC0) samples from Freesound and VSCO, in `kit/salamander/` as mono MP3 named `<voice><layer><take>.mp3`, prepared by `kit/prep_kit.py`. Recorded voices: kick, snare (ghost/MP/F/FF layers), cross-stick, closed hat, half-open hat, ride, crash, high and floor toms, hi-hat foot for the count-in. Since 1.8.0 also cajon bass and slap (Freesound, CC0: carlmartin, segaface, bikesnbassboi), brushes (12 strokes in three layers cut from Srirachasocks' brush kit set, Freesound, CC0) and shaker and tambourine (VSCO by Sam Gossner, CC0), prepared by `kit/prep_extra.py`. Every voice is now recorded; the synth kit remains as an option and fallback. `SAMPLE_SPEC` in the page lists each voice's layers (takes + a gain that evens layers out). Velocity picks the layer (ghost → softest, accent → hardest) and scales the gain; takes rotate at random without repeating; a closed hat chokes a ringing open hat; playback starts at each sample's detected onset so MP3 padding doesn't delay hits. Samples go through a gentle compressor into the drum bus. The kit loads when the Drums tab opens or drums start; until it has loaded (or if it fails) the synth kit plays. Pages under `versions/` load the kit from `../../kit/`. The service worker keeps the kit in its own cache (`woodshed-kit-1`) across releases.
- **Fingerstyle course** (`SSF_COURSE`: sections of [title, practice note, [[lesson id, title]]], 144 lessons of Six String Fingerpicking's Complete Guide to Fingerstyle Guitar, Beginner). Block `fc` (`rotate:'ssfc'`) plays the lesson at `routine.ssfCur` (default `SSF_START`) as exercise `ssf:<lessonId>` built by `ssfEx()`, with a grouped lesson menu and Previous / Next lesson buttons. Course drills are `course:'ssf'` exercises; block `fd` (`rotate:'ssf'`) rotates through them like the strumming drill (`DRILL_KIND`, `isDrill(e,kind)`).
- **Call & Response tab** (`#v-ear`, `renderEar`): settings in `routine.ear` {root, type, pos, style, bpm, bars, level, show, loop, listen, click, stats{"style|root type|Llevel": {tries, right}}}. `earPool` takes the position's notes (one per pitch) from `scalePositions`; `earMakeLick` builds a rhythm from per-level cells (`earRhythm`, triplets only for swung styles) and a pitch walk (max step 1/2/4 pool notes by level, style-specific direction and repeats), landing on the nearest root (or 5th in folk/country) approached by step. Sound: Karplus-Strong buffers per MIDI note (`ksBuf`), swing puts off-beat 8ths at 2/3. Playback: 4-click count-in, the call, the response bar(s) with a click (unpitched ticks while listening). Listening (web app only: no `window.claude` and `getUserMedia` present): autocorrelation pitch detection every 23 ms (`detectPitch`, 75–1100 Hz, clarity ≥ 0.85), a note is counted after 3 stable frames or a new onset; graded by longest common subsequence against the call, octave errors allowed, OK when every note matches in order with at most 2 extras.
- **Strum grids**: an exercise may carry `pats: [{l, s, a?}]`. `s` has one character per eighth (8 or 12 slots) or 16th (16 slots): `D` down, `U` up, `X` muted hit, `.` the hand moves but misses. `a` marks accents with `>`. Rendered by `strumGrid()` as a row of arrows over the counts. Strumming Dynamics drills (course `dyn`) also show the course practice order (`SD_ORDER`).
- **Campfire songs** carry an optional `rev`; when a seed song's `rev` is higher than the saved copy's, its chords, strum, note and groove are refreshed and new links are added (user links kept).
- **Campfire songs** can name a default groove (`groove` on the song; seeded songs pass it through `cfEx`). Imagine defaults to the Imagine groove.
- **Groove editing**: `grooves()` = built-in `GROOVES` + `routine.grooves` (saved, style "My grooves", ids `u-…`), with unsaved edits from `routine.grooveEdits[id] = {A,B,F}` layered on (flag `edited`). Edit mode makes the grids buttons (cycle `.` → `x` → `X` → `o`); Reset deletes the edit; Save as new copies the edited groove into `routine.grooves` and clears the edit on the source; own grooves can be saved over or deleted.
- **Groove format**: `{id, style, name, sig, steps, beats, desc, A, B, F}`; each part maps instrument letters to step strings (`X` accent, `x` normal, `o` ghost, `.` rest). Steps per beat = steps/beats (8 = eighths, 16 = sixteenths, 12 = shuffle triplets, 6 for 3/4 and 6/8).
- **Grooves**: Bluegrass/country (two-beat, train beat, country two-step, country waltz); Folk/campfire (cajon strum, brush ballad, folk 6/8, folk-rock cajon); Rock/blues (rock beat, half-time, blues shuffle); **Your repertoire** (Big Sciota fiddle reel, Friend of the Devil country-folk, Bill Cheatham old-time stomp, The Boxer brushes→big snare, Landslide barely-there, Pancho & Lefty country ballad, Don't Think Twice Travis-pick folk, Imagine piano ballad).
- **Pedal logic**: tap = start (optional one-bar count-in) → groove A; tap = fill on the next bar, then switch to the other groove with a crash; double-tap (within 400 ms) = ending bar (crash + kick) then stop. Groove changes while playing wait for the bar line.
- **Drums tab**: big pedal button, phase and bar display, beat lights, Fill/End/Stop, tempo with tap tempo, count-in toggle, kit choice (recorded or synth) with loading status, drum volume, step-grid view of grooves A and B, groove browser.
- **Hands-free**: Page Down / Right arrow = pedal, Page Up / Left arrow = stop (Bluetooth page-turner foot switches send these); on the Drums tab also Down/Up arrows and Space.

## 12. Tools

- **Circle of fifths**: outer ring major keys, inner ring relative minors; selecting a key highlights the six-chord wedge (the key, its neighbours and their relative minors) and shows its key signature, diatonic chords (I ii iii IV V vi vii°, or i ii° III iv v VI VII) and common progressions (I–IV–V, I–V–vi–IV, I–vi–IV–V, ii–V–I, vi–IV–I–V). Tapping a chord plays it.
- **Scale diagrams**: major, natural minor, major/minor pentatonic, blues, Mixolydian, Dorian on any root; correctly spelled notes; labels as notes, degrees or none; conventional positions (major scale: an open position (frets 0–4, each string stopping below the next open string) plus Justin Guitar's five 17-note patterns stored as fret templates relative to the root (`JG_MAJOR`: Pattern 1 = E shape, 2 = D, 3 = C, 4 = A, 5 = G); natural minor: an open position plus five patterns matching the minor pentatonic boxes (Pattern 1 = E shape), each being the relative major's Justin pattern in that spot (minor 1 = major 5, 2 = 1, 3 = 2, 4 = 3, 5 = 4); major pentatonic, minor pentatonic and blues: the five two-notes-per-string boxes with Justin Guitar's CAGED numbering (minor Pattern 1 = E shape, the classic box); Mixolydian: an open position plus the major patterns with the 7 lowered a fret to ♭7; Dorian: an open position plus the natural minor patterns with the ♭6 raised a fret to 6; major, natural minor, Mixolydian and Dorian also list seven 3-notes-per-string positions after the patterns (menu ids `3n1`–`3n7`; Position n starts on the nth scale note on the low E string); every pattern and position is placed as low on the neck as it fits); tap a note to hear it.
- **CAGED chord shapes**: the C, A, G, E and D shapes of any major chord, ordered up the neck, as chord boxes and on a fretboard, with R/3/5 labels.
- **Key chart**: all 12 major or minor keys in circle order with signatures and diatonic chords; Roman numerals and Nashville numbers.
- **Capo & transpose**: capo fret for each open-chord shape family (C A G E D) in a song's key, and a chord-chart transposer (keeps chord qualities and slash chords; spells with sharps or flats to suit the new key).
- **Pop-out**: each tool opens alone at `?tool=<id>&s=<settings>` on the web app (in the Claude version the link goes to the web app). Pop-out windows show only the tool. Tool settings are remembered per device (`wh.tools`).

## 13. Data model

### Routine (one document)

```
{
  blocks: [{id, exId, min}],
  custom: [exercise],            // user-made exercises
  songs: [{id, name, style, note, links[], groove?}],
  learning: songId | null,
  metro: { [exerciseKey]: {bpm, beats, sound, acc[], snd[], mode, groove} },
  campfire: [{id, name, links[], chords, strum, note, bpm?, added}],
  cfSeen: [seedId], rhythmCur: activityId | null,
  fbAdded, fbMerged, rsAdded     // one-time migration flags
}
```

### Session (one document per session, id `s-<timestamp>`)

```
{ id, ts, date:'YYYY-MM-DD', minutes, feel:1-5|null, notes, auto?,
  blocks: [{exId, name, cat, min (actual), planned, done, bpm, song}] }
```

For rotating blocks, `exId` records what was actually played (e.g. the drill id, `cf:<id>` or `pg3`), so history and tempo charts follow the real activity.

### Day state (browser storage `wh.run`)

`{day, idx, remaining, running, endAt, done{}, bpm{}, played{}, song{}, drill{}, notes, feel, chimed, reopen?}`, keyed by block id. Reset each day (after autosave).

### Preferences (browser storage)

`wh.accents`, `wh.beatSounds`, `wh.sound`, `wh.groove`, `wh.drumVol`, `wh.countIn`, `wh.kit`, `wh.tab`. Caches: `wh.routine`, `wh.sessions`.

### Storage modes

- **Inside Claude** (artifact): routine and sessions live in the artifact database under the viewer's private path `data/users/<id>/` (docs `routine` and `s-*`), synced across devices; browser storage mirrors it.
- **Standalone web app**: browser storage only. Moving between devices uses **Backup**.

### Backup file

`woodshed-hour-backup-YYYY-MM-DD.json`: `{app:'woodshed-hour', version:1, exported, routine, sessions, prefs}`. Restoring replaces the routine and adds/updates sessions by id.

## 14. Phone behaviour

Screen wake lock while the timer or metronome runs; `navigator.audioSession.type = 'playback'` where supported so iPhone's silent switch does not mute the click; installable to the home screen (manifest, icons, offline service worker).

## 15. Regenerating the tool

Give an AI assistant this spec plus `src/woodshed-hour.html` and ask it to rebuild or port the page. To restore your data, open the rebuilt tool and use **Progress → Backup → Restore** with your latest backup file.
