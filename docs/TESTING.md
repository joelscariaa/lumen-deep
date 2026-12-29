# Testing Strategy

Testing is layered, from instant static checks to (planned) tests with blind players. Each layer answers a different question and has a different blind spot.

| # | Layer | Question it answers | Tool | Blind spot |
|---|---|---|---|---|
| 1 | Static checks | Are the levels fair and the file self-contained? | `npm test` (`tests/check_static.js`) | Says nothing about how the game feels |
| 2 | Level validator | Does every beat have a safe, reachable lane? | `validate()` in the game | Models reach time, not human perception |
| 3 | Headless gameplay bots | Does the real game run end to end, are vibration pulses inside the 1.2 s window, do drills and the dive work? | `tests/run_gameplay_tests.py` (Playwright + Chrome) | Bots are perfect and software rendering is slow |
| 4 | Blind-player simulation | How might players with human limits fare? | `npm run sim` (`tests/blind_sim.js`) | The perception parameters are assumptions |
| 5 | Visual inspection | Do screens render and lay out correctly? | Screenshots at phone size | One browser, no real GPU |
| 6 | **Real-device checks** | Does it perform and vibrate on real phones? | Checklist below | **Not yet done** |
| 7 | **Playtests with blind and low-vision players** | Can people actually play it, and enjoy it? | [PLAYTEST_PROTOCOL.md](PLAYTEST_PROTOCOL.md) | **Not yet done** |

## 1. Static checks
Run `npm test` (Node only). It loads the real generator and validator from `index.html`, so tests cannot drift from the game. It checks fairness, reward counts, attainable pass marks, rising difficulty within each world, the 1.2 s vibration constant, no external scripts or surprise URLs, file size, and the rules of the bonus actions (a close call only counts inside the vibration window).

## 2. Gameplay bots
`python3 tests/run_gameplay_tests.py` drives the real game through `window.TB`:
- **Level bot:** reads the level's safe lanes and moves in time; the test stubs `navigator.vibrate` and, for every pulse, records time-to-impact and whether a jellyfish was in the player's lane. Requirement: **every pulse starts within 1.2 s of impact and only with a jellyfish in the lane.**
- **Drills:** lanes (movement and quit), small fish (follower bot), jellyfish (dodger bot), together, and the Endless dive (perfect for 45 s, then hands off until five hits end it).
- **Page errors** and console errors are collected and must be empty.

**Run conditions matter.** In software rendering the game runs at only 3 to 9 frames per second, so a timing bot can fail for reasons unrelated to the game. Use the default small viewport and slowed clock, an idle machine, and read the frame-rate note in the file header.

Environment variables: `CHROME_PATH`, `VW`, `VH`, `TS`; `ONLY` picks parts (for example `ONLY=3,4` or `ONLY=drills`) and `THEME=1` runs the drills on the snow road.

## 3. Blind-player simulation
`npm run sim` runs 198 simulated runs (six levels, three profiles: first-time blind player, experienced blind gamer, expert audio-game player) comparing two vibration rules: a baseline that vibrates from the moment a jellyfish appears, and the current 1.2 s rule. The simulated player gets **only** what a blind player gets: the small fish ping (pan and loudness), vibration on/off and strength, whoosh, edge bump, catch tone, miss tone and hit thump. It never sees lanes or objects. Human limits are modelled: reaction time with variance, motor time per tap, pan-judgement error, and losing count of the lane.

Assumptions to remember: reaction times, error rates and the effect of the newer audio cues are **estimates, not measurements**. Use it to compare designs, not to predict real pass rates.

## 4. Visual inspection
Screenshots at 390 by 844 (phone): launch, index, settings, practice, play, pause, result and the Endless dive, also at 360 by 640 and 844 by 390. Used to find layout defects (title overflow, spilling buttons, chamfer fills).

## 5. Real-device checklist (to do)
- [ ] Android Chrome: vibration test passes; pulses felt at medium and strong
- [ ] At least one low-end, one mid-range and one flagship Android phone: frame rate in Level 3 and the Endless dive at 40 km/h
- [ ] Battery and heat after 10 minutes
- [ ] Headphones: wired, Bluetooth (latency), and one earbud
- [ ] Silent mode and Do Not Disturb effects on vibration
- [ ] TalkBack on, Arrows mode; TalkBack on, Swipe mode
- [ ] iPhone Safari: runs, no vibration
- [ ] Real fonts load; offline fallback readable
- [ ] Page backgrounded and returned: the pause screen waits, no stuck vibration
- [ ] The bite sounds and feels different from a jellyfish warning

## 6. Playtests
See [PLAYTEST_PROTOCOL.md](PLAYTEST_PROTOCOL.md). Success measures are defined there before testing, to avoid after-the-fact interpretation.

## Exit criteria for a public release (v1.0)
- Static and gameplay tests green on a clean machine
- Real-device checklist complete
- At least five blind or low-vision participants have played
- No open defect that blocks catching a small fish or avoiding a jellyfish
