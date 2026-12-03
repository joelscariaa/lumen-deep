# Assets and Credits

## Code
Original work, MIT licensed. No third-party JavaScript libraries are used.

## Textures
The textures embedded in `index.html` (rock, knobby rock, sand and fish scales) are **generated procedurally** by the scripts in `tools/` (NumPy and Pillow noise, strata and emboss). No photograph is embedded or redistributed. The generated source images, including variants tried during development, are in `assets/textures/` under **CC BY 4.0**.

## Reference material (not included)
Style direction came from reference images supplied by the project owner (deep-sea game screens, an angler-fish illustration, rock and lighting references, a fish-scale photograph, terminal-style interface mockups). These were used for **look-and-feel direction only**. They are not in this repository, and the game does not reproduce any of them. If you add any third-party artwork later, list it here with its licence.

## Fonts
- **VT323** and **Share Tech Mono**, loaded from Google Fonts. Both are licensed under the SIL Open Font License 1.1. Consider self-hosting (see [ROADMAP.md](ROADMAP.md)).

## Audio
All sounds are synthesised at runtime with the Web Audio API. No audio files, samples or recordings are included.

## Spoken briefings
Generated at runtime by the player's own browser speech synthesis. No recorded voice is included.

## Tooling used in development
Playwright (headless Chrome) for tests, Node.js for the simulation, Python with NumPy and Pillow for textures and screenshots. Built with the assistance of Claude (Anthropic).

## Project context
REPLAY project, Erasmus Mundus Master in Game Design.
