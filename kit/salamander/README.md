# Recorded drum kit

## Kit pieces (k s r h o n y c m l)

These samples are from the **Salamander Drumkit** by **Alexander Holm** (2009), licensed under
[Creative Commons Attribution-ShareAlike 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The full licence text is in `LICENSE`.

- Original download: https://archive.org/details/SalamanderDrumkit
- Taken from the Opus copies in the mirror https://github.com/michalslonina/drum-samples-salamander

**Changes made:** 59 of the 536 samples were chosen, mixed to mono, trimmed (leading silence removed, cut to 0.4–3.5 seconds
with a fade-out), levelled per instrument and converted to MP3 by `kit/prep_kit.py`. These modified samples are shared under
the same CC BY-SA 3.0 licence.

File names are `<voice><layer><take>.mp3`. Voices: k kick, s snare, r cross-stick, h closed hi-hat, o half-open hi-hat,
n hi-hat foot (count-in), y ride, c crash, m high tom, l floor tom. Layer 1 is the softest.

## Cajon, brushes, shaker, tambourine and wood block (q w b z t v)

All public domain (CC0 1.0); no credit required, but credited here anyway. Prepared by `kit/prep_extra.py` the same way
(mono, onset-trimmed, cut short with a fade, levelled, MP3).

| Voice | Sounds | Source |
|---|---|---|
| q cajon bass | Cajun Kick Hit 2, 3, 4, 22, 23 (four takes) | carlmartin, Freesound pack "Cajon Kick Sounds" (sounds 158917–158920) |
| w cajon slap | Cajon_Snare, Cajon_Rimshot (accent) | segaface, Freesound pack "Cajón samples" (197314, 197315) |
| w cajon slap | cajonsnare | bikesnbassboi, Freesound 517522 |
| b brushes | 12 single brush strokes on the snare, three dynamic layers | Srirachasocks, "Brushes on Drum Kit Sample Set", Freesound 843460 |
| z shaker | shake1–8 | Sam Gossner, VSCO 1 Percussion "Camo's Shaker" (CC0; github.com/sgossner/VSCO-2-CE, also on Freesound) |
| t tambourine | Tamb1-Hit v1/v2, two takes each | Sam Gossner, VSCO 2 Community Edition (CC0) |
| v wood block | wood_click pp (3), mp and f, f2 and ff (three layers) | Sam Gossner, VSCO 1 Percussion "Woodclick" (CC0; github.com/sgossner/VSCO-2-CE, also on Freesound) |

The Freesound sounds were taken from Freesound's MP3 previews. The VSCO licence text is in `LICENSE-CC0-VSCO`.

## Adding sounds later

When a new groove needs a sound this kit doesn't have, ask Eric for permission before fetching more from these sources
(Salamander Drumkit, Freesound CC0 sounds, VSCO). Prefer CC0 or CC BY sounds, credit them here and on the Drums tab,
and prepare them with the same scripts so levels and trimming match.
