# Lumen Deep

**An audio-haptic game you can play with your eyes closed.**
You are an anglerfish in a dark trench. Sing-along pearls are rewards you follow by ear, and silent jellyfish are danger you feel through your phone's vibration. Sight is optional.

Part of the *REPLAY* project (Erasmus Mundus Master in Game Design).

![Lumen Deep gameplay](docs/img/04-play-arrows.png)

| Launch | Level select | Practice range | Night mode |
|---|---|---|---|
| ![launch](docs/img/01-launch.png) | ![index](docs/img/02-index.png) | ![practice](docs/img/03-practice.png) | ![night](docs/img/05-play-night.png) |

---

## Play it

- **Live:** `https://<your-github-username>.github.io/lumen-deep/` (after you enable GitHub Pages, see [docs/PUBLISHING.md](docs/PUBLISHING.md))
- **Locally:** open `index.html` in Chrome. There is no build step and no dependencies.

**Best experience:** an **Android phone with Chrome**, headphones on, in the game's own browser tab. Vibration only works there.
- iPhones have no Web Vibration API, so the jellyfish warning cannot be felt there (see [Known limitations](#known-limitations)).
- Desktop works for development; use the on-screen arrows or the keyboard.

## How it plays

| You hear / feel | It means |
|---|---|
| A soft sung note, panned left or right (90% in the near ear, 10% in the other) | A **pearl** in that lane. Steer until the note is centred to catch it. A double ping means it is two lanes away. |
| Nothing, then vibration in the last 1.2 s | A **jellyfish** is in *your* lane. Swim to another lane. |
| Whoosh + lane note | You changed lane. |
| Soft thump | You bumped the edge of the trench. |
| Bright "ting" | Pearl caught. |

Three lanes. Three hearing-rank levels (Basic, Good, Excellent) with a pass requirement each, a **Practice range** with four drills, an **Endless dive** that speeds up past 40 km/h, vibration off/medium/strong, and an **Enter night** blindfold mode (the world goes almost dark and the lure is the main light).

Full details: [docs/USER_GUIDE.md](docs/USER_GUIDE.md) and [docs/GAME_DESIGN.md](docs/GAME_DESIGN.md).

### Controls (choose in Settings)
- **Arrows** (default): two large buttons, left and right.
- **Swipe**: flick left or right with a thumb, one lane per flick, like a runner game. Nothing is drawn on screen in this mode.

## What is in this repository

```
index.html            The entire game (single file, vanilla HTML/CSS/JS + raw WebGL)
docs/                 Report, design, architecture, testing, failures and fixes, reviews, guides
tests/                Headless gameplay test, blind-player simulation, saved results
tools/                Procedural texture generators (Python)
assets/textures/      The generated textures embedded in index.html
.github/              CI, GitHub Pages deploy, issue and PR templates
```

Start with **[docs/PROJECT_REPORT.md](docs/PROJECT_REPORT.md)** for the complete story, then [docs/FAILURES_AND_FIXES.md](docs/FAILURES_AND_FIXES.md) for everything that broke and how it was fixed.

## Run the tests

```bash
npm test                 # structure + level-fairness checks (no browser needed)
npm run sim              # 100-run simulated blind-player study
pip install playwright   # then, with Chrome installed:
python3 tests/run_gameplay_tests.py   # full headless gameplay regression
```

Latest results are in [docs/TEST_REPORT.md](docs/TEST_REPORT.md) and `tests/results/`.

## Honest status

Lumen Deep has been tested with automated bots, a simulated-player study, and design review rounds. **It has not yet been tested with real blind or low-vision players, and it has not been profiled on a range of real phones.** Those are the next and most important steps; the protocol is ready in [docs/PLAYTEST_PROTOCOL.md](docs/PLAYTEST_PROTOCOL.md). If you are a blind player, an accessibility specialist or a game researcher, we would love your help.

## Known limitations

- Vibration needs Android + Chrome (Web Vibration API). iPhone/Safari has none.
- Not verified with TalkBack/VoiceOver *and* swipe mode at once; screen-reader gestures can intercept swipes.
- Headphones are strongly recommended; the 90/10 ear split needs stereo.
- Fonts (VT323, Share Tech Mono) load from Google Fonts; offline play falls back to a system monospace font.
- Heavy WebGL (textures + post-processing) is untested on low-end phones.

Full list: [docs/TEST_REPORT.md#6-open-issues](docs/TEST_REPORT.md).

## Contributing

Playtest reports, accessibility feedback and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

Code: [MIT](LICENSE). Documentation and generated textures: CC BY 4.0 (see [docs/ASSETS_AND_CREDITS.md](docs/ASSETS_AND_CREDITS.md)).
