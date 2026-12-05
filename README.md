# Games — Smart Educational Robot V1 dossier

Open **`index.html`** in any browser. No internet, server, or account needed.
Everything (text, diagrams, films, posters) lives in this folder and works offline.

## What's inside

| Path | What |
|---|---|
| `index.html` | The full dossier: 8 game dossiers, build guide, pilot plan, references |
| `#playlab` (in page) | All 8 demo films + posters + honest IQ guide |
| `assets/demos/gameN-…-demo.gif` | Looping demo film (GIF) for each game — watch, pause, download |
| `assets/videos/gameN-…-demo.webm` / `.mp4` | **Real video files** (WebM + MP4) of the same films — play in any browser/player |
| `assets/posters/gameN-…-poster.png` | Printable A4 poster per game with the 4 how-to-play steps |
| `assets/real/` | Real-test-day section media: real classroom photo (CC BY), historical Binet–Simon IQ plate (CC BY), Test Day storyboard film (WebM/MP4/GIF) + poster |
| `#realtest` (in page) | Real photos, Test Day film, where children are really tested, test-day checklists |
| `#reallife` (in page) | **Real-life gallery:** 6 real classroom photos mapped to games + 18 s photo film (WebM/MP4) |
| `assets/real-life/` | Real photos (CC BY, see `CREDITS.md`), photo-film WebM/MP4 + poster |
| `Smart-Educational-Robot-V1.pdf` | Print/PDF version (regenerate from `index.html` via browser Print) |
| `_part*.html` | Source fragments the page is built from (edit these, then run `./build.sh`) |
| `tools/make_media.py` | Regenerates all GIF films + posters: `python3 tools/make_media.py` |
| `tools/make_videos.py` | Regenerates real WebM/MP4 videos (needs `gst-launch-1.0`): `python3 tools/make_videos.py` |
| `tools/make_testday.py` | Regenerates the Real Test Day storyboard poster + film: `python3 tools/make_testday.py` |
| `tools/make_reallife.py` | Resizes real-life photos + encodes the photo film: `python3 tools/make_reallife.py` (needs `candidates2/*.jpg`) |
| `tools/inject_playlab.py` | Inserts/updates each game's Play Lab block: `python3 tools/inject_playlab.py` |
| `build.sh` | Rebuilds `index.html`: `./build.sh` |

## How each game is played (30-second version)

1. Open the **Play Lab** film for the game and watch it together (loops, 4 steps).
2. Child says the rule out loud in their own words.
3. Do the unscored practice trials.
4. Score only the test block — the Play Lab in each dossier lists the exact
   score to write down and the stop rule.
5. Compare the child to their own previous sessions (same game, same version).

## About "IQ"

The games exercise skills that IQ tests also sample (working memory, speed,
reasoning, attention, flexibility), but **no game here gives an IQ score** —
none is a normed intelligence test. See the honesty table in the Play Lab
section of `index.html`. For a real IQ assessment use a validated test with a
qualified professional.
