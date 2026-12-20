# Change log

Versions follow `MAJOR.MINOR.PATCH` (see VERSIONING.md). Each release is committed as `vX.Y.Z: …` and archived at `versions/X.Y.Z/`.

## 1.18.0 (2026-12-20)
- New Call & Response tab for licks, scale fluency and ear training. Pick a style (blues, rock, folk, country, bluegrass), key, scale and position; the fretboard shows the position with scale degrees. Play a call: a one-bar count-in, a short lick played on a plucked-string sound, then your turn with a click. The lick lights up on the fretboard and in tab as it plays, or stays hidden until you answer for pure ear training.
- Settings: complexity (Easy quarter notes and steps; Medium 8ths and small skips; Hard triplets, 16ths and bigger leaps), length (1 or 2 bars), tempo, click during your turn, and Keep going for hands-free rounds.
- Checking: in the web app, Listen uses the microphone to hear your answer and marks each note right or wrong (right note in another octave counts); a missed lick repeats when Keep going is on. In the Claude version, which cannot use the microphone, you mark your own answer. Scores are kept per style, key, scale and level.
- Library: a "Call and response licks" exercise (Melody & soloing) with a button that opens the tab.

## 1.17.0 (2026-12-20)
- Drums: a wood block. Seven recorded hits in three layers (soft, medium, loud) from Sam Gossner's VSCO "Woodclick" samples (CC0), with a synthesized wood block for the synth kit. Add it to any groove in the editor with "Add a drum".

## 1.16.0 (2026-12-20)
- Colour scheme changed to earth tones, in light and dark: sand and cream neutrals with dark-brown text, a terracotta accent, and focus-area colours of taupe (warm-up), ochre (rhythm), slate teal (scale), olive (melody), plum (fingerstyle) and brick (repertoire). All text colours meet WCAG AA. Checkboxes and sliders follow the accent. Home-screen icon: dark walnut with the amber soundhole.

## 1.15.0 (2026-12-20)
- New colour scheme in shades of blue with complementary accents, in light and dark. Blue is the main accent (buttons, drum grids, highlights); the focus areas keep their own colours: slate for warm-ups, burnt orange for rhythm, ocean blue for scales, teal for melody, indigo for fingerstyle, coral for repertoire. All text colours meet WCAG AA contrast. The home-screen icon is now navy with the amber soundhole, and the archive banner, version list and phone status bar use the new colours.

## 1.14.0 (2026-12-20)
- Drums tab: a playhead. While the drums play, the step that is sounding is outlined in the grid that is playing (Groove A, Groove B or Fill), hits on that step light up brighter, and the playing grid's label turns orange. Works while editing too, and clears when the drums stop.

## 1.13.2 (2026-12-20)
- Fix: in the Claude version, a copy of your routine arriving from your account in the half-second before a change was saved could overwrite that change (for example a groove edit or the switch to 16th notes). Local changes now win until the account confirms them.

## 1.13.1 (2026-12-20)
- Groove editing: "Add 16th notes" doubles the grid of an 8th-note groove (4/4, 3/4 and 6/8) so you can place 16ths; existing hits stay where they were. "Back to 8th notes" returns to the coarser grid once the in-between 16ths are empty. Works while the drums play, and saved grooves keep their grid.

## 1.13.0 (2026-12-20)
- Drums tab: edit any groove. Edit turns the Groove A, Groove B and Fill grids into buttons; tap a square to cycle off, hit, accent, ghost note. "Add a drum" adds a row for any kit sound. Changes play straight away and are kept (marked "edited") until you reset or save.
- Reset to original restores a built-in groove. Save as new groove asks for a name and stores the edited groove under My grooves in the groove library (and in the Practice tab's groove menu); the original goes back to how it was. Your own grooves can be edited, saved over, undone or deleted.
- Saved grooves and unsaved edits are kept with your routine, so they sync in the Claude version and are included in backups.

## 1.12.2 (2026-12-20)
- Ripple groove: the kick is replaced by a softer cajon bass in all three parts.

## 1.12.1 (2026-12-20)
- Ripple groove corrected to 4/4 (it was written as a 3/4 waltz): soft kick on 1 and 3, brushes, tambourine on 2 and 4; Groove B adds cross-stick, shaker and an extra kick.

## 1.12.0 (2026-12-20)
- Drums: seven new grooves, all using the existing recorded kit. Bluegrass / country: Boom-chicka brushes, Country shuffle, Country rock. Folk / campfire: Ripple (gentle folk), Stomp and tambourine, Shaker and tambourine (hand percussion only), and a 6/8 jig in bodhrán style.

## 1.11.0 (2026-12-13)
- Fingerstyle course: Six String Fingerpicking's Complete Guide to Fingerstyle Guitar (Beginner) is built in. A new "Fingerstyle course lesson" block keeps your place in all 144 lessons (17 sections), links straight to the lesson, gives a practice note for its section, and has a lesson menu with Previous and Next lesson buttons. It starts at Advancing the Thumb with Chords, the first core lesson not yet started.
- Fingerstyle drills: 12 technique drills drawn from the course (first patterns with chords, advancing the thumb, dexterity exercises, pinches, thumb independence, alternating bass in three forms, palm muting, the 15 essential patterns, the bass strum, strumming and fingerpicking together), each linked to its lesson. A new "Fingerstyle drill" block rotates through them the way the strumming drill does.
- Fingerstyle day template: course lesson, fingerstyle drill, Major Scale Maestro and two fingerstyle songs.

## 1.10.0 (2026-12-13)
- Strumming Dynamics drills: points from Justin Guitar's course workbook, in short form. Strum-pattern grids (counts, down/up strokes, missed strokes, muted hits and accents) for Old Faithful, the fill and build examples, backbeat accent, hold, mute and hit, the push (both bars), all-down 8ths with the backbeat, and the two 6/8 patterns. Added the 1–10 volume scale to Volume levels, volume targets to Backbeat accent, the palm-chop option to Muting the backbeat, string targets and palm-mute options to All-down 8ths, where fills and builds belong, and 6/8 vs 3/4. Every Strumming Dynamics drill shows Justin's practice order. The Old Faithful exercise also gets its grid.

## 1.9.1 (2026-12-06)
- Imagine: now follows Justin Guitar's arrangement (Grade 3): intro, verse, pre-chorus and chorus chords as he plays them (including C/E, Dm/C and the E–E7 turn in the chorus), the song form, video chapter times, and a link to the lesson. Seed campfire songs now carry a revision number so updates like this reach routines that already have the song, without removing links you added.
- Imagine drum groove: the description says where to tap the pedal (the G7 bar into the chorus, the last chorus bar back to the verse).

## 1.9.0 (2026-12-06)
- Drums: an Imagine groove (Your repertoire). Verses: soft kick on 1 and 3, snare on 2 and 4, light hi-hat eighths. Groove B lifts the chorus with an extra kick and an open hat into each bar; the fill is a gentle tom roll. Imagine's daily rhythm activity now starts on these drums the first time it comes up.

## 1.8.0 (2026-12-06)
- Drums, recorded kit: cajon bass and slap, brushes, shaker and tambourine are now real recordings too, so every groove (including the folk, campfire and brush grooves) uses recorded sounds. Cajon and brushes come from Freesound, shaker and tambourine from Sam Gossner's VSCO samples; all are public domain (CC0). Credits are on the Drums tab and in kit/salamander/README.md.

## 1.7.0 (2026-12-06)
- Drums: a recorded acoustic kit, now the default, built from the Salamander Drumkit by Alexander Holm (CC BY-SA 3.0). Kick, snare, cross-stick, hi-hats, ride, crash and toms are real recordings with soft-to-hard layers and several takes each, so ghost notes, accents and repeated hits sound played. Brushes, shaker, cajon and tambourine are still synthesized.
- Drums tab: a Kit menu to switch between the recorded kit and the synth kit, with loading status and credits for the samples.

## 1.6.0 (2026-12-06)
- Scale diagrams, Mixolydian and Dorian: now use the same five patterns as the rest. Mixolydian follows the major patterns (Pattern 1 = E shape, root under the 2nd finger) with the ♭7 in place of the 7; Dorian follows the natural minor patterns (Pattern 1 = E shape, the classic box) with the 6 in place of the ♭6. Both get an open position.
- Scale diagrams: a separate 3-notes-per-string option for major, natural minor, Mixolydian and Dorian. The seven positions are listed after the patterns in the Pattern menu.

## 1.5.0 (2026-12-06)
- Scale diagrams, natural minor: five patterns that match the minor pentatonic (Pattern 1 = E shape, the classic box; 2 = D, 3 = C, 4 = A, 5 = G), each with the 2 and ♭6 filled in, plus an open position. Each is the relative major's 17-note pattern in the same place on the neck.

## 1.4.1 (2026-12-06)
- Scale diagrams: minor pentatonic and blues now use Justin Guitar's pattern names by CAGED shape (Pattern 1 = E shape, the classic box with the root under the 1st finger; 2 = D, 3 = C, 4 = A, 5 = G). The shapes themselves were already in this order.

## 1.4.0 (2026-12-06)
- Scale diagrams, major scale: Justin Guitar's five major scale patterns copied note-for-note from his course (17 notes each; Pattern 1 = E shape, 2 = D, 3 = C, 4 = A, 5 = G), plus an Open position. Pattern 4 now includes the two notes the earlier version left out. Major pentatonic patterns are unchanged.

## 1.3.0 (2026-12-06)
- Scale diagrams: the major scale and major pentatonic now use Justin Guitar's five patterns, numbered by CAGED shape: Pattern 1 = E shape (root on the 6th string, 2nd finger), 2 = D, 3 = C, 4 = A, 5 = G. Other scales keep their positions.

## 1.2.0 (2026-12-06)
- Scale diagrams: the Position menu now lists conventional positions. Pentatonic and blues use the five boxes (two notes per string, plus the blue note); major, minor, Mixolydian and Dorian use the seven three-notes-per-string positions. Position 1 starts on the root on the low E string, and each menu entry shows its starting degree and fret range.

## 1.1.0 (2026-12-06)
- New **Tools** tab: interactive circle of fifths (key signatures, chords in the key, common progressions, tap a chord to hear it), scale diagrams (7 scales, any root, note names or degrees, position filter, tap a note to hear it), CAGED chord shapes for any major chord, a key chart with Roman numerals and Nashville numbers, and a capo & transpose helper.
- Every tool can pop out into its own window (it opens from the web app).

## 1.0.0 (2026-12-06)
First numbered release; everything below is included.
- Version number and release date shown in the footer of both the Claude version and the web app; backups record the version.
- Release process, archived versions and rollback (VERSIONING.md).
- Newer data fields survive when an older version opens your data.

## Before 1.0.0

All of this was built in conversation with Claude, starting November 2026.

### 2026-12-06
- Phone layout: tabs on one line, timer caption on its own line.
- Standalone web app: home-screen install, offline support, app icon; GitHub repository and GitHub Pages hosting.
- Backup: download everything as one file and restore it on any device or copy.
- Screen stays awake while practising; iPhone silent switch no longer mutes the click (newer iOS).
- Drum pedal: Click/Drums switch on the metronome and a new Drums tab (pedal, fills, endings, tap tempo, count-in, volume, groove grid). 11 grooves across bluegrass/country, folk/campfire and rock/blues.
- A matching groove for every repertoire song (loads automatically), including Travis-pick folk for Don't Think Twice.
- Guitar At Work strumming drills: eighths to sixteenths, moving accent; both join the strumming-drill rotation and Rhythm day.
- Campfire song: Imagine (John Lennon).

### 2026-12-05
- Daily rhythm block: campfire songs plus ten standard folk/rock/bluegrass/country progressions, one current pick that stays until changed, Next button (also added to drill and song dropdowns).
- Campfire songs section in the Library; adding a song makes it the daily rhythm activity.

### 2026-11-29
- Metronome accents (tap beats), percussive sounds (wood block, hi-hat, shaker, rim, cowbell, djembe), per-beat sounds including rests.
- Each exercise remembers its metronome settings.
- Running time tally per block, auto-tick and green numerals when the plan is met, Total row.
- Daily fretboard notes drill (one string and one two-string set per day), then combined with Major Scale Maestro.

### 2026-11-28
- Justin Guitar Strumming Dynamics drills and a rebuilt Rhythm day; Strumming Machine link on rhythm exercises.
- Lesson links for songs (Friend of the Devil).
- Timer counts up after zero; sessions log actual time; continue a finished block; reopen a saved session.
- Progress calendar laid out Sunday–Saturday.
- Midnight autosave; fix for routine block ids changing on reload.

### 2026-11-27
- First version: Practice, Plan, Library and Progress; block timer, metronome, exercise library, templates, streaks, tempo history.
- Repertoire with automatic rotation, fingerstyle focus, "learning now" tune (Bill Cheatham).
