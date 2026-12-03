# Lumen Deep: Project Report

*An audio-haptic game for blind and low-vision players, built as a single-file web app.*
REPLAY project, Erasmus Mundus Master in Game Design. Current version: v15 (December 2026).

> **Reading guide.** This is the complete account of the project. Related documents hold the detail: [Game design](GAME_DESIGN.md) · [Architecture](TECHNICAL_ARCHITECTURE.md) · [Testing strategy](TESTING.md) · [Test report](TEST_REPORT.md) · [Failures and fixes](FAILURES_AND_FIXES.md) · [Design reviews](DESIGN_REVIEWS.md) · [Playtest protocol](PLAYTEST_PROTOCOL.md) · [Accessibility](ACCESSIBILITY.md) · [Roadmap](ROADMAP.md).

---

## 1. Summary

Lumen Deep is a three-lane audio-haptic game that can be played entirely with the eyes closed. The player is an anglerfish gliding down a dark trench. Glowing pearls sing a single soft note, panned left or right, and the player steers until the note is centred to catch it. Pink jellyfish are silent; when one is about to reach the player's lane, the phone vibrates and the player swims away. Everything needed to play is carried by **sound and vibration**. The graphics are an optional layer for sighted players, friends and observers.

The project went through two phases. **Phase 1 (Tide & Bell, v1 to v7)** was a plain, accessibility-first prototype that fixed the interaction model. **Phase 2 (Lumen Deep, up to v15)** wrapped the proven mechanic in a deep-sea world with a real-time 3D renderer, a new interface, a second control scheme, a refined stereo model and an endless mode.

Main results:
- A mechanic that works from sound and touch alone, and a level generator that **guarantees a safe, reachable lane on every beat** (validated for all levels and the Endless dive).
- A simulated-player study (100 runs, three skill profiles) in which the version-6 changes, chiefly a new vibration rule, raised the pass rate from **81/100 to 100/100** and cut hits by roughly two thirds. The "left the pearl because of the buzz" misses fell from 108 to 6; the rest of the gain bundles assumed audio improvements (see [Failures and fixes](FAILURES_AND_FIXES.md), A1).
- A single 549 KB HTML file with no dependencies that runs in a phone browser.
- A documented set of defects found and fixed, and a clear list of what is **not yet verified** (real blind players, real-phone performance, TalkBack interplay).

## 2. Background and aims

Most games assume sight. Audio games exist, but many are hard to approach, look like nothing to a sighted friend, or depend on platforms blind players cannot easily reach. The REPLAY project asks for games that bring blind and sighted players to the same experience.

**Aims**
1. Playable with eyes closed and headphones on, in a phone browser, with no install.
2. A mechanic learnable in minutes through a guided practice range.
3. A world that is attractive to sighted players too, so that the game is shareable and not a "special version".
4. Fair: no hit the player could not have avoided with the information given.
5. Honest about what has and has not been tested.

**Constraints**
- Web Vibration API exists on Android Chrome only (not iOS).
- Browsers require a user gesture before audio and vibration start.
- Single deliverable file, so it can be hosted anywhere and opened offline.

## 3. Target players and context of use

Primary: blind and low-vision players using a phone with headphones, possibly with a screen reader. Secondary: sighted players who enjoy blindfold or "night" play, and observers. Because the claims about this audience are important, note again that **no blind participant has yet played the game**; all statements about their experience are design hypotheses until the [playtest](PLAYTEST_PROTOCOL.md) is done.

## 4. Design process

### 4.1 Phase 1: Tide & Bell (v1 to v7)
The first prototype used yellow "orbs" (rewards) and red "balls" (danger) on three lanes. It fixed the core grammar:
- Rewards are **heard** (a ping panned left/right, with a double ping at two lanes away).
- Danger is **felt** (vibration), so the two channels never compete.
- Every beat has at least one safe lane; rewards always sit in a safe lane; hazards never do.

A blind-player *simulation* (see [TEST_REPORT.md](TEST_REPORT.md)) compared version 5 (vibration grows from the moment a hazard appears) with version 6 (vibration only in the last 1.2 s, and never while a pearl is still to be caught in the same lane). Version 5 produced conflicts where the player abandoned a pearl lane because the phone was buzzing. That finding drove the vibration rule that the final game still uses.

### 4.2 Phase 2: Lumen Deep (to v15)
The mechanic was kept and re-themed (orbs became pearls, red balls became silent jellyfish), then built up in response to a sequence of design reviews, summarised in [DESIGN_REVIEWS.md](DESIGN_REVIEWS.md):

The work happened in this order (internal version numbers v8 to v15 were kept only as dated backups, so the stages below are the reliable record):

| Stage | Main change |
|---|---|
| 1 | Concept art in a deep, green, luminescent style, to agree the look before touching the game |
| 2 | First in-game 3D world (a 116 KB build, no textures) |
| 3 | Real textured rock walls, seabed and coral borders; the black silhouette removed |
| 4 | Smaller, realistic angler with a fish-scale texture, edge motion blur, deep-sea lighting from above |
| 5 | Camera angle restored, blur limited to the edges, decor limited to what matches the rock style, swimming animation (fins and body) |
| 6 | Wall clearance so the fish no longer clips rock; the whole interface restyled in a phosphor-terminal look with motion graphics |
| 7 | Mockup-driven layouts, chamfered windows everywhere, two control modes (Arrows, Swipe), 90/10 ear split, explanation bar removed during play, pink jellyfish (v13) |
| 8 | On-screen position indicator removed during play; faster feel at equal difficulty (v14) |
| 9 | Endless dive ramping to about 40 km/h and beyond (v15) |

**Look development (concept images, in order):** the agreed deep-green concept, the textured-world pass, and the angler pass, plus an "arcane" smooth variant that was explored and not used.

| Concept | Textured world | Angler pass | Arcane variant (not used) |
|---|---|---|---|
| ![concept 1](img/concept-1-deep-green.jpg) | ![concept 2](img/concept-2-textured.jpg) | ![concept 3](img/concept-3-angler.jpg) | ![concept 4](img/concept-4-arcane.jpg) |

### 4.3 Design principles that emerged
1. **One identical pearl sound.** Different sounds per lane would force the player to learn a code; a single sound with position conveyed by pan is learned in seconds.
2. **No visual or on-screen cue may give away position before the sound does.** This is why the bottom lane indicator was removed during play (a review finding): sighted observers and low-vision players would otherwise receive information earlier than blind players.
3. **Danger is only signalled when it matters.** One 1.2 s window avoids constant buzzing that tires the hand and masks the audio.
4. **Faster feel without faster rules.** Speed was added mostly visually (spawn distance, FOV, streaks, blur) while arrival timing, and therefore difficulty, stayed the same.

## 5. The game in detail

See [GAME_DESIGN.md](GAME_DESIGN.md). In brief:
- **Lanes:** 3. **Levels:** Basic, Good and Excellent hearing (12, 12, 18 pearls; pass at 8, 9, 14).
- **Scoring:** 100 per catch plus 25 per streak step (capped at four steps); a hit costs 50 points and breaks the streak.
- **Vibration:** off, medium or strong; pulses only inside the 1.2 s window, intensity rising as impact nears.
- **Practice range:** lanes, pearl-following, feeling jellyfish, and both together, plus the Endless dive.
- **Night mode:** the world goes almost dark and the angler's lure is the main light.
- **Endless dive:** speed grows smoothly from about 9 km/h to about 40 km/h by roughly three minutes and beyond; five hits end the run.

## 6. Technical implementation

See [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md). Key points:
- Single file of about 2,000 lines: HTML, CSS, JavaScript and a raw WebGL1 renderer (no libraries, no build).
- Web Audio for all sound, with a custom ear-split (90% near ear, 10% far ear) for pearl pings and a StereoPanner for other cues.
- Procedural geometry (rock, coral, seabed, angler, jellyfish), six embedded procedurally generated textures, a shader-based swim animation and an offscreen composite pass (edge blur, vignette, colour grade, grain).
- Seeded, deterministic level generation with a built-in validator.
- A `window.TB` test hook exposes game state so bots and tests can drive the real game.

## 7. Accessibility

See [ACCESSIBILITY.md](ACCESSIBILITY.md). Highlights: eyes-closed playability, spoken briefings, screen-reader labels, vibration strength setting, a practice range with feedback, no time pressure in menus, and a pause when the tab is hidden. Known gaps are listed honestly there.

## 8. Testing

Summarised here; full detail in [TESTING.md](TESTING.md) and [TEST_REPORT.md](TEST_REPORT.md).

| Layer | What | Result |
|---|---|---|
| Static fairness validator | Every beat has a safe lane, pearls never inside danger, safe lanes reachable in the time given | 0 issues in all 3 levels and the Endless dive |
| Headless gameplay bots | Plays each level, checks vibration timing, runs all drills and the dive | See [TEST_REPORT.md](TEST_REPORT.md) |
| Simulated blind players | 100 runs, three skill profiles, only the cues a blind player receives | v5: 81/100 pass; v6 (current rule): 100/100 |
| Visual and UI checks | Screenshots on a phone-sized viewport at each version | Used to find layout defects (title overflow, buttons spilling) |
| Design reviews | Iterated with the project owner, 13 rounds of feedback | See [DESIGN_REVIEWS.md](DESIGN_REVIEWS.md) |
| **Real blind players** | **Not yet done** | Protocol ready |
| **Real devices** | **Not yet done** | Checklist in [TEST_REPORT.md](TEST_REPORT.md) |

## 9. Problems found and how they were fixed

The full log, with cause, evidence and fix for each item, is in [FAILURES_AND_FIXES.md](FAILURES_AND_FIXES.md). The most instructive ones:
1. **Vibration conflicts** (design): early, growing vibration made players leave a pearl lane. Fixed by a 1.2 s window and a pearl-first rule.
2. **Fish inside the rock walls** (rendering): scenery and walls encroached on the lanes. Fixed with a clearance function and coral culling.
3. **Shattered world after adding post-processing** (rendering): 16-bit depth buffer and a depth-clear state bug. Fixed with a depth-stencil renderbuffer and correct mask state.
4. **Coral drawn as huge streaks** (rendering): too many vertices for 16-bit indices. Fixed by chunking meshes.
5. **Bot failing levels in a test run** (test infrastructure): not a game bug; software rendering ran at about 3 frames per second. Fixed by changing how the tests are run, and documented as a lesson.

## 10. Limitations and risks

- No real-user evidence yet, and the simulation's perception parameters are assumptions, not measurements.
- Vibration is Android-only; iPhone players lose the danger cue entirely.
- Performance on mid- and low-end phones is unknown (heavy WebGL).
- Swipe mode and screen readers can conflict.
- The hit-with-no-hint case on single-jellyfish beats remains; it is rare in the simulation but real.
- Remote fonts and a few visual elements (pearl and jellyfish glow style) were not fully harmonised with the textured world.

## 11. Ethics and safety

- No data is collected or transmitted; only settings and best scores are stored in the browser's `localStorage`.
- Vibration is bounded and can be turned off; the game pauses when the tab is hidden and cancels vibration on pause.
- Playtests with disabled participants must be paid or otherwise fairly compensated, consent-based, and led by or co-designed with blind people. See [PLAYTEST_PROTOCOL.md](PLAYTEST_PROTOCOL.md).
- Flashes and fast motion: the game has no strobing, but the Endless dive has strong radial blur and a speed-up flash; a reduced-motion option is on the [roadmap](ROADMAP.md).

## 12. Future work

See [ROADMAP.md](ROADMAP.md). Priorities: (1) blind-player playtests, (2) real-phone performance and a lite-graphics mode, (3) a pause and repeat control, (4) a safe-direction hint on single-jellyfish beats, (5) a reduced-motion setting, (6) a self-hosted font, (7) iOS fallback cue.

## 13. Conclusion

The core hypothesis, that a three-lane game can be played reliably from stereo pan and a short vibration warning, held up under every check we could run without real players, and the design change that mattered most (the vibration rule) was found by simulation and its timing is checked in the final game. The next step is not more engineering; it is putting the game in the hands of blind players and letting them find what we could not.

## Appendix A: File and version history
Prototype and intermediate versions were kept as dated backups during development (Tide & Bell v2 to v7, Lumen Deep v9 to v14). In this repository their history is represented by the changelog ([CHANGELOG.md](../CHANGELOG.md)) and, once committed, by git.

## Appendix B: Glossary
- **Pan / ear split:** how much of a sound is sent to the left or right ear.
- **Beat:** one spawn event, either a pearl, a jellyfish or both.
- **Safe set:** the lanes where the player takes no damage at a beat.
- **Hearing rank:** the three named level tiers.
- **Chamfered frame:** the angled-corner window style of the interface.
