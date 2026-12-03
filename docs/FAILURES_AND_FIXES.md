# Failures and Fixes Log

Everything that went wrong during development, how it was found, why it happened and what fixed it. Entries are grouped by area and are honest about what was a game defect, what was a tooling or test defect, and what was a process mistake.

**How each defect was found:** `SIM` simulated-player study · `BOT` headless gameplay bot · `SHOT` screenshot inspection · `REVIEW` feedback from the project owner · `CONSOLE` browser console/page error · `SELF` found while building.

Status: **Fixed**, **Mitigated** (reduced, not removed) or **Open**.

---

## A. Gameplay and design

### A1. Vibration made players abandon pearls: Fixed (found by SIM)
- **Symptom:** In the version-5 simulation (100 runs), 108 pearls were missed because the player left the pearl's lane when the phone started to buzz. 81/100 runs passed; only 5/11 to 6/11 "average" and "novice" runs passed on the two harder levels.
- **Cause:** The vibration grew from the moment a jellyfish appeared and also fired while a pearl was still to be caught in the same lane. A buzz in your lane means "leave". A centred pearl means "stay". The two cues contradicted each other.
- **Fix:** Vibrate only in the last **1.2 s** before impact (`VIB_WINDOW`), and **never while a pearl in your lane is still about to be caught** (the pearl always arrives first, so there is no conflict).
- **Evidence:** Missed pearls due to vibration fell from 108 to 6; total missed pearls 199 to 68; total hits 99 to 34; pass rate 81/100 to 100/100. See [TEST_REPORT.md](TEST_REPORT.md). **Caveat:** the "v6" run in the simulation also assumes better pan perception and fewer lost-lane events from other audio improvements made at the same time, so the full pass-rate gain is not attributable to the vibration rule alone. The 108 to 6 drop is the clean measure of the vibration rule.
- **Game check:** the gameplay bot logs every vibration call; each pulse must start no earlier than 1.2 s before impact and only while a jellyfish is in the player's lane (all pass).

### A2. Hits with no hint of the safe direction: Mitigated (found by SIM)
- **Symptom:** After the fix, 10 hits per 100 runs were on beats where there was no pearl to indicate which lane was safe (single-jellyfish beats). Previously 18.
- **Cause:** A jellyfish alone tells you to leave your lane but not which way.
- **Mitigation:** These beats only appear where the generator knows the player's lane, and the level validator guarantees a reachable safe lane. A **safe-direction hint** (a short directional cue) is on the roadmap.
- **Status:** Open (documented, low frequency).

### A3. Lost lane count: Mitigated (found by SIM)
- **Symptom:** The simulated player sometimes lost track of which lane it was in (71 events in 100 v5 runs).
- **Fix:** A whoosh plus a lane-specific note on each lane change, a soft bump at the edge, and the two-ping signal for far lanes. The simulation models these as fewer lost-lane events (11 events), but that factor is an assumption until tested with real players.

### A4. Level fairness could silently break: Fixed (found by SELF)
- **Risk:** A seeded generator can produce a beat with no safe lane or a safe lane that cannot be reached in the time given.
- **Fix:** The generator places the pearl in a safe lane by construction and checks reach time (`STEP` 0.45 s plus 0.30 s per lane crossed). A separate `validate()` re-checks every beat of every level and the Endless dive. All return **0 issues**.

### A5. "Faster feel" must not mean "harder": Fixed (found by REVIEW)
- **Request:** Make the game feel more fast-paced without raising difficulty.
- **Fix:** Pearls and jellyfish now spawn farther away (`ZF` 60) and travel faster visually, with the same arrival time. Added camera FOV and rumble, speed streaks, edge blur. Difficulty-bearing values (arrival time, gaps) were untouched for the levels.

### A6. Endless dive must ramp, not jump: Fixed (found by REVIEW)
- **Request:** Speed that increases gradually, like a runner game, to about 40 km/h.
- **Fix:** A smoothstep ramp over the first 120 beats for arrival time (4.2 s to 2.1 s) and gap, and a separate spawn-distance ramp. The speed readout is a feel value (`round(speed * 0.6)`), not a physical unit. Milestone flashes at 20, 30, 40 and 50 km/h. The dive generator is validated (0 issues; minimum arrival time 2.1 s).
- **Trade-off, documented:** at top speed sighted players see objects only briefly; blind players are not affected because timing is carried by sound and vibration.

### A7. On-screen position indicator gave information before the sound: Fixed (found by REVIEW)
- **Symptom:** A bar at the bottom of the screen showed where objects were during play, so sighted and low-vision players had information earlier than the audio.
- **Fix:** Removed while playing. In Arrows mode only the arrow buttons remain; in Swipe mode nothing is drawn. The arrow buttons stay in the accessibility tree for screen readers.

### A8. Explanation bar sat over the game: Fixed (found by REVIEW)
- **Fix:** The explanation bar is removed once the game starts (after the briefing skip), so it no longer sits on the playfield.

---

## B. Audio and haptics

### B1. Sound location was hard to judge: Fixed (found by REVIEW)
- **Request:** If the sound is on the left, make it come only from the left earpiece (90%) with 10% on the right, and the reverse.
- **Fix:** A custom `earSplit(pan)` built from a ChannelMerger and two gains: 0.9/0.1 for left/right, 0.7/0.7 for centre. Used by the pearl ping. Other sounds still use a StereoPanner.
- **Open question:** whether 90/10 is the best ratio is a playtest question.

### B2. Vibration unavailable on iPhone: Open (platform limit)
- iOS Safari has no Vibration API. The jellyfish warning cannot be felt there. See [ROADMAP.md](ROADMAP.md) for an audio fallback idea.

### B3. Vibration not primed: Fixed (found by SELF)
- Browsers only allow vibration after a user gesture. The first tap calls `navigator.vibrate(0)` to prime it, and the Settings screen has a **Test vibration** button and a status line reporting whether the browser accepted the request.

---

## C. Rendering and 3D

### C1. World looked like an untextured mesh: Fixed (found by REVIEW)
- **Symptom:** Side walls and seabed looked flat and pale. A black shape sat across the top.
- **Fix:** Procedural textures (rock, knobby rock, sand, fish scale), triplanar sampling in the shader, coral borders, and removal of the black silhouette.

### C2. Fish looked like an untextured mesh with painted stripes: Fixed (found by REVIEW)
- **Fix:** A smaller angler, a real fish-scale texture (blue-steel, matching the reference), lighting from above. The texture is procedurally generated (see [ASSETS_AND_CREDITS.md](ASSETS_AND_CREDITS.md)); no third-party photograph is embedded.

### C3. Fish looked rigid, "not moving through the ocean": Fixed (found by REVIEW)
- **Fix:** A vertex-shader swim animation with a travelling body wave and separate fin motion (pectoral, caudal, dorsal, lure/rod, spines) driven by a phase uniform.

### C4. Fish and walls collided; the fish entered the rock: Fixed (found by REVIEW)
- **Cause:** Wall geometry and scenery intruded into the lane space.
- **Fix:** A clearance function clamps the wall offset (at least 3.7 units from the centre line), coral branches that would enter a lane are skipped, boulders and floor corals are pushed outward.

### C5. The world looked "shattered" after adding the composite pass: Fixed (found by SHOT)
- **Cause:** The offscreen framebuffer used a 16-bit depth buffer, which is too coarse, and the depth clear ran while `depthMask` was off, so depth was never actually cleared.
- **Fix:** A DEPTH_STENCIL renderbuffer, and `gl.depthMask(true)` before the depth clear. If the framebuffer cannot be created, the game falls back to drawing directly.

### C6. Coral rendered as huge streaks: Fixed (found by SHOT)
- **Cause:** Single meshes with more vertices than 16-bit indices can address.
- **Fix:** Meshes are split into chunks.

### C7. Camera angle drifted downward: Fixed (found by REVIEW)
- **Fix:** Restored the earlier camera. Motion blur limited to a slight radial blur at the edges. Decor that did not match the rock and seabed style (blue jellyfish, spike shapes) removed or restyled.

### C8. Palette mismatch (red and white in a green world): Fixed (found by REVIEW)
- **Fix:** The whole interface was rebuilt in a phosphor-green terminal palette with an amber accent, and jellyfish were made pink.

### C9. Pearl and jellyfish glow style may not match the textured world: Open
- They keep a soft glow style. Judged acceptable in review but flagged for a later art pass.

---

## D. Interface

### D1. UI looked generic and AI-made: Fixed (found by REVIEW)
- **Fix:** Redesigned from references and then from two mockups: terminal look, chamfered ("rotated rectangle") windows, CRT scanlines, boot-log typing, count-up scores, power-on and glitch motion. Applied to launch, index, practice, play and result screens.

### D2. Title overflowed when the fallback font was wider: Fixed (found by SHOT)
- **Fix:** `clamp()` font sizes and `white-space: nowrap`.

### D3. Result buttons spilled past their frame: Fixed (found by SHOT)
- **Fix:** `.rcard .stack { width: auto }`.

### D4. Chamfer fill painted over text and secondary buttons: Fixed (found by SHOT)
- **Symptom:** The briefing caption and alternate buttons were filled solid green by the chamfer's inner fill.
- **Fix:** Explicit `::before` overrides for those elements.

### D5. Custom fonts could not be verified: Open
- VT323 and Share Tech Mono load from Google Fonts. The test environment had no network access, so the fallback font was the one tested. Verify on a real device and consider self-hosting.

### D6. Swipe mode vs screen readers: Open
- TalkBack and VoiceOver reserve one-finger swipes. Not yet tested. Arrow buttons remain available for screen-reader users.

---

## E. Code defects found while building

(The depth-clear state bug is entry C5.)

| ID | Symptom | Cause | Fix |
|---|---|---|---|
| E1 | "TB is not defined", page blank | An extra `)` in `wallX` after wrapping with `clr()` caused a syntax error | Removed the stray `)` |
| E2 | `Assignment to constant variable` in the fish geometry | A `const tail` was reassigned | Renamed the second variable (`tl`) |

---

## F. Test and tooling failures

These were **not game bugs** but they matter, because they can mislead.

### F1. Level bot "failed" levels in a test run: Fixed in the test (found while preparing this report)
- **Symptom:** On a phone-sized viewport the bot caught 7 of 8 required pearls on level 1 and 6 of 9 on level 2, and the "together" drill showed 4 of 10, even though the levels are passable in the simulation and the validator finds no fairness issues.
- **Cause:** The test browser uses software (SwiftShader) rendering, which ran at about **3.5 frames per second** at 390 by 800. At a game clock of 2x, one frame covered about 0.57 s of game time, longer than the bot's 0.55 s planning window, so it physically could not react in time. A first run was also overlapped with screenshot rendering on the same machine, which made it worse.
- **Fix:** Run bot tests on a small viewport (about 9 frames per second) with a slowed game clock (`ts` below 1), and on an otherwise idle machine. Documented in the test file header. Real phones render far faster, but that is **unverified**.
- **Lesson:** a bot result is only meaningful if frame time is well below the bot's reaction budget. The test now reports this assumption.

### F2. `?fast` skipped the briefing, so the skip button never appeared: Fixed
- **Fix:** The test clicks the skip control through `evaluate` on a non-fast load.

### F3. Image post-processing script crashed on broadcasting: Fixed
- **Fix:** Added a trailing axis to the haze array. (Tooling only.)

### F4. Long tests timed out: Mitigated
- **Fix:** Tests run in the background with generous timeouts and write results to a file.

### F5. No network in the build sandbox: Accepted
- Package installs and web fonts were unavailable, so only already-installed tools were used and fonts were never loaded in tests.

---

## G. Process mistakes

### G1. Rendered flat style variants in 3D after being asked for an in-game concept: Fixed
- **What happened:** A request for a 3D in-game concept was answered with flat 2D style variants. The project owner objected strongly.
- **Lesson and fix:** Stopped, asked, and produced one 3D in-game concept image to confirm understanding before touching the game. Concept first, game second, became the working pattern.

### G2. Adding realism in several passes: Accepted
- Textures, fish, lighting and camera were corrected in successive reviews rather than all at once. Reviews were cheap, so this was kept, but a shared reference board at the start would have saved two rounds.

---

## Summary table

| Area | Found | Fixed | Mitigated | Open |
|---|---|---|---|---|
| Gameplay and design | 8 | 6 | 2 | 0 (A2 documented) |
| Audio and haptics | 3 | 2 | 0 | 1 |
| Rendering and 3D | 9 | 8 | 0 | 1 |
| Interface | 6 | 4 | 0 | 2 |
| Code | 2 | 2 | 0 | 0 |
| Test and tooling | 5 | 3 | 1 | 1 (accepted) |
| Process | 2 | 1 | 0 | 1 (accepted) |

*Counts are of the entries above. A2 is both mitigated and open; it is counted once, under mitigated.*
