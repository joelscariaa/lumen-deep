# Technical Architecture

## Overview
One file, `index.html` (about 2,000 lines, 549 KB), containing HTML screens, CSS, JavaScript and six base64-embedded JPEG/PNG textures. No framework, no bundler, no network calls except an optional web-font request.

```
index.html
 ├─ CSS      theme tokens, chamfered frames, CRT overlay, motion classes (several <style> blocks)
 ├─ HTML     screens: #launch, #index, #practice, #play, #result, #explain, settings
 ├─ JS core  settings/persistence, level generator + validator, game loop, scoring
 ├─ JS audio Web Audio graph: pings, whoosh, notes, bump, thump, tings, speech
 ├─ JS world raw WebGL1 renderer (meshes, shaders, composite pass)
 └─ JS UI    screen switching, count-ups, boot log, swipe handling, accessibility labels
```

## Game state
`state` is one of `menu`, `briefing`, `playing`, `result`. Persisted in `localStorage`: `ld1-settings`, `ld1-best`, `ld1-prog`, `ld1-dive`. Nothing leaves the device.

## Level generation (deterministic)
`mulberry(seed)` is a small seeded PRNG. `build(spec)` emits events `{t, type, lanes}` and per-beat metadata `{A, gap, glow, hazards, safeSet, from}`, tracking `prev`, the lanes the player could occupy. A pearl is only placed in a lane reachable within `STEP + PER_LANE × lanes`. `validate(level)` re-derives safety from the events alone and returns a list of issues (empty for all shipped levels and the dive).

The **Endless dive** uses `diveLevel()`, which precomputes 320 beats with a smoothstep ramp `pe` over the first 120 beats: arrival `4.2 − 2.1·pe` seconds, gap `2.7 − 1.5·pe + rand·0.45`, and a spawn-distance factor `zf = 60·(1 + 2.2·pz²(3 − 2pz))`, `pz = min(1, k/45)`.

## Game loop
`requestAnimationFrame`; time is a game clock (`TS` query flag scales it for tests). Each frame: spawn visible objects, compute each object's progress, play pings for the nearest pearl, decide vibration, resolve arrivals (catch, miss, hit), then render.

**Vibration rule:** a jellyfish contributes vibration only if it is in the player's lane, within `VIB_WINDOW` (1.2 s) of arrival, and no pearl in the player's lane is due earlier.

## Audio
- A single `AudioContext` created on the first user gesture.
- `earSplit(pan)`: a ChannelMerger with two gain nodes: 0.9/0.1 or 0.1/0.9 for left/right, 0.7/0.7 at centre. Used by the pearl ping.
- Other cues use a StereoPanner.
- Speech briefings via `speechSynthesis` (rate 1.05) with a skip control; an `aria-live` log mirrors important announcements.
- On `visibilitychange` the loop stops, vibration is cancelled and the context suspends.

## Rendering (raw WebGL1)

| Program | Purpose |
|---|---|
| `PM` | Lit meshes; modes 0 plain, 1 skin (fish scales), 2 fin, 3 rock, 4 coral, 5 seabed |
| `PJ` | Jellyfish bell |
| `PS` | Point sprites (particles, pearls, speed streaks) |
| `PB` | Background |
| `PO` | God rays and hit vignette |
| `PF` | Final composite: radial edge blur, vignette, green grade, grain |

- **Textures:** units 0 rock, 1 sand, 2 knobby rock, 3 fish scales; unit 4 is the offscreen colour target. Sampled **triplanar** by `tp(sampler, p, n)`.
- **Geometry:** procedural helpers `grid`, `sphere`, `tube`, `fan`, `merge`, `upload`, recursive `branch` for coral. Large meshes are chunked to stay within 16-bit indices.
- **Swim animation:** vertex-shader uniforms `uWv` (wave amount), `uPh` (phase), `uFm` (fin id: 1 pectoral, 2 caudal, 3 dorsal, 4 lure, 5 spines), `uZo`.
- **Clearance:** `clr(o)` clamps wall offsets (at least 3.7) so scenery never enters the lanes.
- **Composite pass:** offscreen framebuffer with a DEPTH_STENCIL renderbuffer. If creation fails the game draws directly.
- **Speed feel:** `spK` (0 to 1) drives FOV, rumble, streak sprites and blur strength.

## Controls
`S.ctrl` is `arrows` or `swipe`. `applyCtrl()` toggles `body.ctrl-swipe`. Swipe uses pointer events on `#play`: 26 px threshold, dominant-x check, one lane per gesture. Arrow buttons stay in the DOM (visually hidden in swipe mode) for assistive technology.

## Test hooks
`window.TB` exposes `LEVELS`, `validate`, `PROG`, `BEST`, `DIVE`, `DRILLS`, `startPractice`, `L`, `practice`, `lane`, `state`, `objs`, `setLane`, `begin`, `clock`, `show`, `setNight`, `W`, `diveLevel`, `G`, `VIB_WINDOW`. Query flags: `?fast` (skip briefing), `?ts=N` (time scale).

## Performance notes
- Single draw-heavy pass plus a composite pass. Not profiled on real phones.
- Software rendering in CI runs at roughly 3 to 9 frames per second; tests are written around that (see [TESTING.md](TESTING.md)).
- A "lite graphics" mode is on the [roadmap](ROADMAP.md).

## Browser support
Developed and tested in Chrome. Vibration: Android Chrome only. WebGL1 and Web Audio are required.
