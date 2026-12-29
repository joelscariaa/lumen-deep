# Technical Architecture

## Overview
One file, `index.html` (about 2,000 lines, 611 KB), containing HTML screens, CSS, JavaScript and three packed 3D models (anglerfish, car, wheel). No framework, no bundler, no network calls except an optional web-font request.

```
index.html
 ├─ CSS      theme tokens, chamfered frames, CRT overlay, motion classes (several <style> blocks)
 ├─ HTML     screens: #launch, #index, #practice, #play, #pause, #result, #explain, #settings
 ├─ JS core  settings/persistence, level generator + validator, game loop, scoring
 ├─ JS audio Web Audio graph: pings, whoosh, notes, bump, thump, tings, speech
 ├─ JS world raw WebGL2 renderer (generated surfaces, shadows, light, effects)
 └─ JS UI    screen switching (`show`), the jaw transition (`bite`), pause, swipe handling, accessibility labels
```

## Game state
`state` is one of `menu`, `briefing`, `playing`, `paused`, `result`. Each screen maps to a camera shot of the same live scene (`SHOTS`, `W.mode`). Persisted in `localStorage`: `ld1-settings`, `ld1-best`, `ld1-prog`, `ld1-dive`. Nothing leaves the device.

## Level generation (deterministic)
`mulberry(seed)` is a small seeded PRNG. `build(spec)` emits events `{t, type, lanes}` and per-beat metadata `{A, gap, glow, hazards, safeSet, from}`, tracking `prev`, the lanes the player could occupy. A small fish is only placed in a lane reachable within `STEP + PER_LANE × lanes`. `validate(level)` re-derives safety from the events alone and returns a list of issues (empty for all shipped levels and the dive).

The **Endless dive** uses `diveLevel()`, which precomputes 320 beats with a smoothstep ramp `pe` over the first 120 beats: arrival `4.2 − 2.1·pe` seconds, gap `2.7 − 1.5·pe + rand·0.45`, and a spawn-distance factor `zf = 60·(1 + 2.2·pz²(3 − 2pz))`, `pz = min(1, k/45)`.

## Game loop
`requestAnimationFrame`; time is a game clock (`TS` query flag scales it for tests). Each frame: spawn visible objects, compute each object's progress, play the cue for the nearest small fish or lantern, decide vibration, resolve arrivals (catch, miss, hit), then render.

**Vibration rule:** a jellyfish contributes vibration only if it is in the player's lane, within `VIB_WINDOW` (1.2 s) of arrival, and no small fish in the player's lane is due earlier.

## Audio
- A single `AudioContext` created on the first user gesture.
- `earSplit(pan)`: a ChannelMerger with two gain nodes: 0.9/0.1 or 0.1/0.9 for left/right, 0.7/0.7 at centre. Used by the chirp and the sleigh bells.
- Other cues use a StereoPanner.
- Speech briefings via `speechSynthesis` (rate 1.05) with a skip control; an `aria-live` log mirrors important announcements.
- On `visibilitychange` the loop stops, vibration is cancelled and the context suspends.

## Rendering (raw WebGL2)
Each frame: shadow map, scene in high dynamic range, light shafts (reduced size), bloom, then the final grade.

| Program | Draws |
|---|---|
| `SNOW`, `PINE`, `PROP`, `CAR` | The snow road: ground, trees, props and dangers, the car |
| `WALL`, `FLOOR`, `DECO`, `FAN` | Rock walls, seabed, everything placed on them (instanced), sea fans |
| `FISH`, `FIN` | The anglerfish and its translucent fins |
| `PREY`, `LEV`, `jelly` | Small fish, the giant overhead, jellyfish |
| `par` | Particles: bubbles, sparks, snow, jelly pieces |
| `sky`, `vol`, `bloom`, `post` | Open water, light shafts, glow, final colour and blur |

- **Surfaces:** eight materials (rock, crust, sand, skin, coral, bone, lace, snow) are generated on the graphics card at start-up as colour and normal texture arrays, and applied from three sides so nothing stretches.
- **Shapes:** `grid`, `ball` and `tube` build meshes, and their faces must point outwards because hidden faces are skipped. `deco()` places copies; `cull()` drops those out of view and uses lighter models far away. The trench repeats every 128 units.
- **Placement:** plants are seated on the wall as it is actually drawn. `TB.W.dbg({plants:1})` returns how many have a gap (`bad`, expected 0).
- **Anglerfish:** sculpted by `tools/build_angler.py` in Blender, embedded by `tools/pack_model.py`.
- **Quality:** tier 2 (full), 1 (medium), 0 (low). Auto starts high and lowers resolution, then tier, when frames run long.
- **Fallback:** without WebGL2, or if the graphics context is lost, the game continues with sound, touch and vibration.

## Two worlds
`S.theme` is 0 (the deep) or 1 (the snow road). `setTheme()` changes words (`TH`), icons, colours (`body.snow`) and the picture (`W.theme`). `LEVELS` 0–2 belong to the deep and 3–5 to the snow road. `nd()` swaps sound effects by world (`SK` lists the pairs). `bed.rev()` drives the car engine through four gears as the run goes on.

- The snow road shares the renderer. `#define AIR` replaces the sea's light and fog with cold air, headlights and a road that bends with distance; lanes near the car stay straight.
- `hS(x, z)` is the one height function for road, cliff and valley, so everything stands on it. `TB.W.dbg({snow:1})` returns how many objects float (`bad`, expected 0).
- `hazard(o)` places a falling tree, snow slide or snowball from its progress to the car.
- It is built in small steps after the deep is ready, or first if it was the last world played.

## Controls
`S.ctrl` is `arrows` or `swipe`. `applyCtrl()` toggles `body.ctrl-swipe`. Swipe uses pointer events on `#play`: 26 px threshold, dominant-x check, one lane per gesture; an upward swipe is Lure Burst. Arrow buttons stay in the DOM (visually hidden in swipe mode) for assistive technology.

## Test hooks
`window.TB` exposes `LEVELS`, `validate`, `PROG`, `BEST`, `DIVE`, `DRILLS`, `startPractice`, `L`, `practice`, `lane`, `state`, `objs`, `setLane`, `begin`, `clock`, `show`, `setNight`, `W`, `diveLevel`, `G`, `VIB_WINDOW`, `lureBurst`, `isNear`, `inBurst`. Query flags: `?fast` (skip briefing), `?ts=N` (time scale).

## Performance notes
- Not yet profiled on real phones. `TB.W.stats` shows the current tier, resolution and frame time.
- Software rendering in CI runs at roughly 3 to 9 frames per second; tests are written around that (see [TESTING.md](TESTING.md)).

## Browser support
Developed and tested in Chrome. Vibration: Android Chrome only. Web Audio is required; WebGL2 is needed for the picture only.
