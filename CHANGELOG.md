# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/). Internal build numbers (v2 to v15) were dated backups, so entries are grouped by milestone. Git history starts at the first public release.

## [Unreleased]
### Changed
- Replaced the placeholder GitHub Pages URL in the README with the live game link.

## [15.0.0] - 2026-12-03
### Added
- Endless dive that ramps smoothly from about 9 km/h to about 40 km/h by roughly three minutes, and further after; speed readout, "SPEED UP" flashes at 20/30/40/50, speed-streak sprites, FOV and rumble, stronger edge blur with speed.
- Repository: report, design, architecture, testing, failures and fixes, playtest protocol, CI, issue templates.
### Changed
- Endless dive card text and spoken briefing now say it speeds up past 40 km/h.

## [14.0.0] - 2026-12-03
### Changed
- Removed the on-screen position indicator during play (arrows remain in Arrows mode; nothing in Swipe mode).
- Faster visual pace (spawn distance, speed feel) with unchanged arrival timing.

## [13.0.0] - 2026-12-03
### Added
- Two control modes (Arrows default, Swipe); selectable in Settings.
- 90% / 10% ear split for pearl pings.
- Chamfered window design across all screens; motion graphics (power-on, rise, glitch, count-up, boot log).
### Changed
- Jellyfish are pink. Explanation bar removed once play starts.

## Earlier Lumen Deep milestones (2026-12-03)
- Collision clearance: the fish no longer enters rock walls; wall and coral clearance.
- Phosphor-terminal interface replaces the generic one.
- Swim animation: body wave and flexing fins.
- Fish-scale texture, top lighting, edge-only motion blur, restored camera.
- Textured rock walls, seabed and coral borders; black silhouette removed.
- First 3D world.

## Tide & Bell prototype (2026-12-02 to 2026-12-03)
- v1 to v7: three-lane orb/ball audio-haptic prototype; blind-player simulation; vibration rule changed to the 1.2 s window with pearl-first suppression.

[15.0.0]: https://github.com/joelscariaa/lumen-deep/releases/tag/v15.0.0
