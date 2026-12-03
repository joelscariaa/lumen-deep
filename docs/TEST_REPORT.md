# Test Report

**Build tested:** v15 (`index.html`, 548,752 bytes) · **Date:** 2026-12-03
**Environment:** headless Google Chrome with SwiftShader software rendering (no GPU), Linux, Playwright, Node 22. No real phone, no real vibration motor, no real headphones.

> **Scope warning.** Everything here is automated or simulated. **No blind or low-vision player has played this build**, and no real-device checks have been done. Read the results with that in mind.

## 1. Summary

| Layer | Result |
|---|---|
| Static checks (`npm test`) | **18 / 18 passed** |
| Fairness validator, 3 levels and the Endless dive | **0 issues** |
| Gameplay bot, Levels 1 to 3 | **Passed**: 12/12, 12/12, 18/18 pearls; 0 hits; page errors: none |
| Vibration timing | **Passed**: all pulses within 1.2 s of impact and in a jellyfish's lane (max first-pulse time-to-impact 1.19 s) |
| Practice drills 1 to 4 | **Passed** (details below) |
| Endless dive | **Passed**: ran to completion, scored, best saved, 0 fairness issues, no page errors |
| Simulated blind-player study (100 runs) | v6 rule: **100/100 pass** (v5: 81/100) |
| Real devices | **Not done** |
| Blind and low-vision playtests | **Not done** |

## 2. Static checks (`tests/results/static_checks_output.txt`)
For each level: validator reports 0 issues; exact pearl count (12, 12, 18); attainable pass mark (8, 9, 14); events only in lanes 0 to 2. Plus: arrival time shortens each level; `VIB_WINDOW = 1.2`; no external scripts; no unexpected URLs (only the font host); file under 1 MB (536 KB); test hook present.

## 3. Gameplay bot (`tests/results/gameplay_test_output.txt`)

Run on a 200 by 400 viewport with the game clock at 0.6 (see the "Test conditions" note).

| Level | Pearls caught | Required | Hits | Vibration pulses | Pulses outside rule | Page errors |
|---|---|---|---|---|---|---|
| 1 Basic hearing | 12 / 12 | 8 | 0 | 7 | 0 | none |
| 2 Good hearing | 12 / 12 | 9 | 0 | 18 | 0 | none |
| 3 Excellent hearing | 18 / 18 | 14 | 0 | 32 | 0 | none |

"Pulses outside rule" counts any vibration that started more than 1.2 s before impact or with no jellyfish in the player's lane.

**Practice drills**

| Drill | Result |
|---|---|
| 1 Lanes | Lane moves and edge clamp correct (ended in lane 2 after the scripted moves); quitting returns to the practice menu |
| 2 Pearls | "You caught 10 of 10" |
| 3 Jellyfish | "You were hit 0 of 6 times" |
| 4 Together | "You caught 10 of 10 pearls and were hit 0 times" |
| Extra: Endless dive | Perfect play for 45 s of game time, then hands off: ended after five hits with 25 pearls and 3,450 points; new best saved; dive validator 0 issues |

### Test conditions and a lesson (important)
An earlier run of the same test at phone size and a faster clock showed the bot *missing* pearls (7 of 8 needed on level 1, 6 of 9 on level 2, 4 of 10 in "together"). That was **not a game defect**: software rendering ran at about **3.5 frames per second**, so one frame spanned more game time than the bot's planning window. After switching to a small viewport (about 9 fps) and a slowed clock, the same game and the same bot passed everything. See [Failures and fixes F1](FAILURES_AND_FIXES.md).

Consequences for how to read these numbers: they show the game logic, timing rules and drills work; they do **not** show real-phone frame rates, which are unmeasured.

## 4. Simulated blind-player study (`tests/results/blind_sim_output.txt`)

Method: 100 runs, three levels, three profiles (first-time blind player, experienced blind gamer, expert audio-game player), two designs compared. The simulated player receives only audio and haptic cues. See [TESTING.md](TESTING.md).

**Pass rate by level and profile (runs passed / run)**

| Config | v5: pass | v5: pearls caught | v5: hits per run | v6: pass | v6: pearls caught | v6: hits per run |
|---|---|---|---|---|---|---|
| L1 average | 11/11 | 96% | 0.0 | 11/11 | 96% | 0.0 |
| L1 expert | 11/11 | 96% | 0.2 | 11/11 | 95% | 0.0 |
| L1 novice | 12/12 | 90% | 0.3 | 12/12 | 92% | 0.2 |
| L2 average | **6/11** | 74% | 0.8 | 11/11 | 95% | 0.1 |
| L2 expert | 11/11 | 98% | 0.2 | 11/11 | 99% | 0.0 |
| L2 novice | **8/11** | 73% | 1.3 | 11/11 | 92% | 0.7 |
| L3 average | **5/11** | 74% | 2.5 | 11/11 | 95% | 0.6 |
| L3 expert | 11/11 | 99% | 0.2 | 11/11 | 99% | 0.1 |
| L3 novice | **6/11** | 75% | 3.6 | 11/11 | 92% | 1.4 |

**Totals over 100 runs**

| Measure | v5 | v6 (current rule) |
|---|---|---|
| Runs passed | 81 | **100** |
| Missed pearls | 199 | 68 |
| of which "left the pearl lane because of vibration" | **108** | **6** |
| of which "misjudged direction or distance" | 91 | 62 |
| Total hits | 99 | 34 |
| Hits with no pearl to hint a safe direction | 18 | 10 |
| Lost-lane events | 71 | 11 |

**Interpretation.** The headline is the 108 to 6 drop in "left the pearl because of vibration": the 1.2 s window and pearl-first rule removed that conflict. The v6 configuration in the simulation also assumes better pan perception and fewer lost-lane events because of other audio changes made at the same time, so the full 81 to 100 gain is not attributable to vibration alone. The perception and reaction parameters are **estimates**; use the study to compare designs, not to predict how real people will score. The remaining weak spot is "no pearl to hint a safe direction" (10 hits).

## 5. Visual checks
Phone-size screenshots of launch, index, practice, play and night mode are in `docs/img/` and in the README. Fonts were the fallback in all of them (see open issue 3 below).

## 6. Open issues

| # | Issue | Severity | Next step |
|---|---|---|---|
| 1 | No testing with blind or low-vision players | **High** | Run [the protocol](PLAYTEST_PROTOCOL.md) |
| 2 | Real-phone performance and vibration feel unmeasured | **High** | Real-device checklist in [TESTING.md](TESTING.md) |
| 3 | Custom fonts unverified (no network in test environment) | Low | Check on a device; self-host |
| 4 | Swipe mode with TalkBack/VoiceOver untested | Medium | Test; consider an alternate gesture |
| 5 | Hits on single-jellyfish beats have no direction hint | Medium | Safe-direction hint (roadmap) |
| 6 | iPhone cannot vibrate | Medium (platform) | Audio fallback (roadmap) |
| 7 | Simulation parameters are assumptions | Medium | Calibrate from playtest data |
| 8 | No reduced-motion setting | Medium | Roadmap |
| 9 | Pearl and jellyfish glow style not fully matched to the textured world | Low | Art pass |
| 10 | CI browser job not yet run on GitHub runners | Low | Marked non-blocking until it has |

## 7. How to reproduce
```bash
npm test
npm run sim
pip install playwright
python3 tests/run_gameplay_tests.py    # on an idle machine; slow: several minutes up to tens of minutes with software rendering
```
