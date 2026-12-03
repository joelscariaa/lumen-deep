# Contributing

Thank you for helping. The most valuable contributions are **playtest reports from blind and low-vision players** and **accessibility feedback**.

## Ways to help
1. **Play and report.** Use the *Accessibility or playtest report* issue template. Say your device, browser, headphones and any assistive technology.
2. **Report a bug.** Use the *Bug report* template.
3. **Suggest a feature.** Use *Feature request*. Please explain the player problem before the solution.
4. **Send a pull request.** See below.

## Ground rules
- Be kind. See the [Code of Conduct](CODE_OF_CONDUCT.md).
- **Nothing about us without us:** changes aimed at blind players should be informed by blind players. If you are sighted, say what evidence you used.
- Keep the game a **single self-contained file** with no runtime dependencies and no network calls beyond fonts.
- **Do not add any on-screen cue that reveals position before the sound does** during play.
- **Fairness is a requirement.** Every beat must have a reachable safe lane. `npm test` must stay green.

## Development
```bash
git clone https://github.com/YOUR-USERNAME/lumen-deep.git
cd lumen-deep
open index.html            # or double-click it; no build step
npm test                   # static checks (Node 18+)
npm run sim                # simulated blind-player study
pip install playwright     # optional, for the browser test
python3 tests/run_gameplay_tests.py
```
Query flags for testing: `?fast` skips the briefing; `?ts=0.6` scales the game clock. The `window.TB` object exposes game state to tests.

## Pull requests
- One change per pull request, with a clear description and the *why*.
- Update `CHANGELOG.md`; add a line to `docs/FAILURES_AND_FIXES.md` for any bug you fix.
- State what you tested and on which device. Untested changes to audio or vibration will not be merged.
- Screenshots for visual changes.

## Style
Plain JavaScript, no frameworks. Prefer small functions and comments that explain *why*. Keep text spoken to the player short and clear.
