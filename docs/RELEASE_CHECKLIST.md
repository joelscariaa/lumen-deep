# Release Checklist

Copy this into a release issue each time.

**Code**
- [ ] `npm test` passes
- [ ] `npm run sim` output matches `tests/results/blind_sim_output.txt` (or the change is explained)
- [ ] `python3 tests/run_gameplay_tests.py` passes on an idle machine
- [ ] No console or page errors on launch, play, result and practice
- [ ] `index.html` is under 1 MB and has no new external URLs

**Behaviour**
- [ ] Vibration pulses only inside the 1.2 s window (bot check)
- [ ] All three levels and the Endless dive validate with 0 issues
- [ ] Arrows and Swipe both work; the position indicator is not drawn in play
- [ ] Settings persist after reload

**Real devices** (see [TESTING.md](TESTING.md))
- [ ] Android Chrome vibration
- [ ] One low-end phone frame-rate check
- [ ] TalkBack in Arrows mode

**Docs**
- [ ] `CHANGELOG.md` updated
- [ ] `docs/TEST_REPORT.md` updated with the new results
- [ ] `docs/FAILURES_AND_FIXES.md` updated with anything found
- [ ] README screenshots still match

**Publish**
- [ ] Tag, GitHub release, Pages deployed, live link checked on a phone
