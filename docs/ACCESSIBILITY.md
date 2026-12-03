# Accessibility Statement

Lumen Deep is designed for blind and low-vision players first. This page says what is built, what is assumed, and what is **not yet verified**.

## What is built
- **Eyes-closed play:** all gameplay information is carried by stereo sound and vibration.
- **Spoken briefings** with a skip control, including a listening test of the five pan positions.
- **One sound to follow:** a single identical pearl note, positioned by pan, with a double ping for two lanes away.
- **Strong left/right separation:** 90% / 10% ear split.
- **Haptics you control:** off, medium or strong; a Test vibration button; a status line saying whether the browser accepted the request.
- **No position leak:** no on-screen lane indicator during play.
- **Two input methods:** large arrow buttons (and keyboard Left/Right, A/D) or a thumb swipe.
- **Practice range:** four drills and clear spoken feedback, no penalty.
- **No menu time pressure;** the game pauses and cancels vibration when the page is hidden.
- **Screen-reader support:** labelled buttons and drills, `aria-live` regions for results and status.
- **Fair levels:** a validator guarantees a reachable safe lane on every beat.
- **Night mode:** a blindfold-style mode for sighted allies and for equal-footing play.

## Not yet verified (be sceptical until tested)
- Everything about the experience of **real blind and low-vision players**. No such testing has been done. Protocol: [PLAYTEST_PROTOCOL.md](PLAYTEST_PROTOCOL.md).
- Swipe mode together with **TalkBack / VoiceOver** (which reserve one-finger swipes).
- Whether the **90/10** ratio and **1.2 s** vibration window suit different hearing and different vibration motors.
- Mono audio and single-earbud use (the ear split would collapse).
- Low-vision contrast, text size and zoom of the terminal interface.

## Known gaps
- **iPhone:** no vibration, so the danger cue is missing.
- **Motion sensitivity:** no reduced-motion setting yet; the Endless dive has strong radial blur and a speed-up flash.
- **Fonts:** web fonts load from Google Fonts; offline uses a system fallback.
- **No pause/repeat button** during play beyond leaving the level.

## Request or report an accessibility problem
Open an issue using the *Accessibility or playtest report* template, or email the maintainer (see the repository profile). Please say which device, browser, headphones and assistive technology you used.

Standards reference: the game targets the spirit of WCAG 2.2 and the Game Accessibility Guidelines; it has **not** been formally audited against either.
