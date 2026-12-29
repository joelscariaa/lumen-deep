# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/).

## 18.0.0 - 2026-12-29
### Added
- **The snow road:** a second world with three new levels. You drive a supply car up a mountain pass in a storm and pick up the lanterns the wind blew down. **Go to the snow road** on the menu switches worlds, and the game remembers the choice.
- Dangers for the road: snow slides, rolling snowballs and falling trees. Like the jellyfish they are silent, and felt only in the last 1.2 seconds.
- Winding road, cliffs, pine forest, mountains, cabins, a timber snow shelter, falling snow, wheel spray, headlights and a speed reading.
- **Night drive:** everything is dark except the car's own lights.
- **Small fish instead of pearls** in the deep. They swim up to your lure, and the anglerfish drags them in and swallows them. New chirp, bite and miss sounds go with them.
- A full sound set for the snow road: sleigh bells on the lanterns, engine start, an engine that climbs through four gears, sliding tyres, snowbank, lantern pick-up, near miss, crash with breaking glass, truck horn, roof lamp switches, car door between screens, indicator clicks and wind.
- Practice, How to play and the voice guide have their own words in each world. Each world keeps its own unlocked levels and endless best.
- `tools/build_car.py` builds the car.
### Changed
- Settings wording fits both worlds: **Move with**, **Buttons**, **Unlock all levels**.

## 17.0.0 - 2026-12-28
### Added
- **In the jaws:** every menu is now a camera shot of the live anglerfish. The open mouth holds the Dive button; a locked dive has a shut mouth; Pause is its eye.
- **The bite:** each change of screen is a snap of the jaws with a low bone sound and a short vibration. It never happens during live play, so it cannot be mistaken for a jellyfish warning.
- **Pause** button (also Escape or P) with keep diving, start again, settings and leave the dive. Three ticks sound before a dive goes on.
- Settings can be opened from Pause.
### Changed
- New type (Anton and Atkinson Hyperlegible), larger text and buttons, and page zoom is allowed.
- Levels are now called dives, on screen and in the voice guide.
- Leaving the page pauses the dive, and it waits for the player instead of restarting by itself.
### Removed
- The terminal look, its boot log and its embedded pictures.

## 16.0.0 - 2026-12-28
### Added
- **Lure Burst** (Levels 2 and 3, Together, Endless dive): four pearls charge the lure, then one press bursts every jellyfish about to arrive. Large centre button, swipe up, Space, Up or W.
- **Close call:** leaving a jellyfish's lane in the last 0.7 s earns 50 points, announced only after it has passed.
- Lunge and bite on a catch, recoil and drifting jelly pieces on a sting, falling rocks and a giant passing overhead.
- Settings: **Camera shake** (off, soft, full) and **Graphics** (low, auto, high).
- On devices without a vibration motor, the danger warning is also a low centred throb.
- `tools/build_angler.py` and `tools/pack_model.py` build the anglerfish model.
### Changed
- New renderer (WebGL2): sculpted anglerfish, layered rock walls, solid boulders, corals, kelp, sponges, vents, a whale skeleton and stone arches, with real shadows, light shafts, moving light patterns on the sand, bloom and film-style colour.
- Every sound effect is new. The pearl note, its 90/10 ear split and the double ping follow the same rules as before.
- Auto graphics lowers its resolution, then its detail, to stay near 60 frames per second.
- Reduced-motion system settings also turn off camera shake, blur and scenery movement.
### Removed
- Embedded texture images; surfaces are now generated when the game starts.

## 15.0.0 - 2026-12-03
### Added
- Endless dive that ramps smoothly from about 9 km/h to about 40 km/h by roughly three minutes, and further after; speed readout, "SPEED UP" flashes at 20/30/40/50, speed-streak sprites, FOV and rumble, stronger edge blur with speed.
### Changed
- Endless dive card text and spoken briefing now say it speeds up past 40 km/h.

## 14.0.0 - 2026-12-03
### Changed
- Removed the on-screen position indicator during play (arrows remain in Arrows mode; nothing in Swipe mode).
- Faster visual pace (spawn distance, speed feel) with unchanged arrival timing.

## 13.0.0 - 2026-12-03
### Added
- Two control modes (Arrows default, Swipe); selectable in Settings.
- 90% / 10% ear split for pearl pings.
- Chamfered window design across all screens; motion graphics (power-on, rise, glitch, count-up, boot log).
### Changed
- Jellyfish are pink. Explanation bar removed once play starts.

