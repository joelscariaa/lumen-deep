# Lumen Deep

### ▶ [Play Lumen Deep now](https://joelscariaa.github.io/lumen-deep/)

**An audio-haptic game you can play with your eyes closed.**
You are an anglerfish in a dark trench. Sing-along pearls are rewards you follow by ear, and silent jellyfish are danger you feel through your phone's vibration. Sight is optional.

![Lumen Deep gameplay](docs/img/04-play-arrows.png)

| Launch | Level select | Practice range | Night mode |
|---|---|---|---|
| ![launch](docs/img/01-launch.png) | ![index](docs/img/02-index.png) | ![practice](docs/img/03-practice.png) | ![night](docs/img/05-play-night.png) |

---

## Play it

**[Play Lumen Deep](https://joelscariaa.github.io/lumen-deep/)**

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
| Rising chime, then a deep boom | Lure charged, then **Lure Burst**: nearby jellyfish are gone. |

Three lanes. Three hearing-rank dives (Basic, Good, Excellent) with a pass requirement each, a **Practice** list with four drills, an **Endless dive** that speeds up past 40 km/h, vibration off/medium/strong, and an **Night dive** blindfold mode (the world goes almost dark and the lure is the main light).

Full details: [docs/USER_GUIDE.md](docs/USER_GUIDE.md) and [docs/GAME_DESIGN.md](docs/GAME_DESIGN.md).

### Controls (choose in Settings)
- **Arrows** (default): two large buttons, left and right.
- **Swipe**: flick left or right with a thumb, one lane per flick, like a runner game. Flick up for Lure Burst.
- **Lure Burst**: catch four pearls to charge it, then press the round centre button (or swipe up, Space, Up, W).

## What is in this repository

```
index.html            The entire game (single file, vanilla HTML/CSS/JS + raw WebGL2)
docs/                 Player guide, game design, architecture, accessibility, testing
tests/                Static checks, headless gameplay test, blind-player simulation
tools/                Anglerfish model builder, earlier texture generators (Python)
assets/textures/      Textures from earlier versions (no longer embedded)
.github/              CI, GitHub Pages deploy, issue and PR templates
```

| Document | Contents |
|---|---|
| [User guide](docs/USER_GUIDE.md) | How to play |
| [Game design](docs/GAME_DESIGN.md) | Rules, modes, scoring and design pillars |
| [Technical architecture](docs/TECHNICAL_ARCHITECTURE.md) | How the code works |
| [Accessibility](docs/ACCESSIBILITY.md) | What is and is not accessible |
| [Testing](docs/TESTING.md) | How the game is tested |
| [Playtest protocol](docs/PLAYTEST_PROTOCOL.md) | Testing with blind and low-vision players |
| [Roadmap](docs/ROADMAP.md) | What comes next |
| [Assets and credits](docs/ASSETS_AND_CREDITS.md) | Licences and sources |

## Run the tests

```bash
npm test                 # structure + level-fairness checks (no browser needed)
npm run sim              # 100-run simulated blind-player study
pip install playwright   # then, with Chrome installed:
python3 tests/run_gameplay_tests.py   # full headless gameplay regression
```

## Known limitations

- Not yet tested with blind or low-vision players; the simulated study only compares designs.
- Vibration needs Android + Chrome (Web Vibration API). iPhone/Safari has none.
- Not verified with TalkBack/VoiceOver *and* swipe mode at once; screen-reader gestures can intercept swipes.
- Headphones are strongly recommended; the 90/10 ear split needs stereo.
- Fonts (Anton, Atkinson Hyperlegible) load from Google Fonts; offline play falls back to a system font.
- Graphics need WebGL2 and are not yet tested on real phones. Without WebGL2 the game still plays by sound and touch. **Graphics: Low** in Settings is the lightest.

## Contributing

Playtest reports, accessibility feedback and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

Code: [MIT](LICENSE). Documentation and generated textures: CC BY 4.0 (see [docs/ASSETS_AND_CREDITS.md](docs/ASSETS_AND_CREDITS.md)).
