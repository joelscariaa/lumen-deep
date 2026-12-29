# Accessibility Statement

Lumen Deep is designed for blind and low-vision players first. This page says what is built, what is assumed, and what is **not yet verified**.

## What is built
- **Eyes-closed play:** all gameplay information is carried by stereo sound and vibration.
- **Spoken briefings** with a skip control, including a listening test of the five pan positions.
- **One sound to follow:** a single identical cue (a small fish's chirp, or a lantern's sleigh bells), positioned by pan, with a double cue for two lanes away.
- **Strong left/right separation:** 90% / 10% ear split.
- **Haptics you control:** off, medium or strong; a Test vibration button; a status line saying whether the browser accepted the request.
- **No position leak:** no on-screen lane indicator during play.
- **Two input methods:** large arrow buttons (and keyboard Left/Right, A/D) or a thumb swipe.
- **Practice range:** four drills and clear spoken feedback, no penalty.
- **No menu time pressure.** A Pause button stops all sound and vibration; leaving the page pauses too, and the dive waits for you.
- **A bite marks each new screen:** a low sound and a short vibration, only in menus, never during live play. With reduced motion the screen changes at once and the sound and vibration stay.
- **Large, clear text:** measured in one browser at 390 by 844: text at least 16 px, buttons at least 48 px, contrast at least 4.5:1 for small text. Page zoom is allowed.
- **Screen-reader support:** labelled buttons and drills, `aria-live` regions for results and status.
- **Fair levels:** a validator guarantees a reachable safe lane on every beat.
- **Motion you control:** camera shake off, soft or full. A reduced-motion system setting turns off shake, blur and scenery movement.
- **Optional bonus actions:** Lure Burst and close calls are never needed to pass a dive, and both are announced by sound.
- **Night mode:** a blindfold-style mode for sighted allies and for equal-footing play.

## Not yet verified (be sceptical until tested)
- Everything about the experience of **real blind and low-vision players**. No such testing has been done. Protocol: [PLAYTEST_PROTOCOL.md](PLAYTEST_PROTOCOL.md).
- Swipe mode together with **TalkBack / VoiceOver** (which reserve one-finger swipes).
- Whether the **90/10** ratio and **1.2 s** vibration window suit different hearing and different vibration motors.
- Mono audio and single-earbud use (the ear split would collapse).
- Contrast, text size and zoom with real low-vision players.

## Known gaps
- **iPhone:** no vibration. A low centred throb stands in for it; this has not been tried on an iPhone.
- **Flashes:** a sting and a Lure Burst brighten the screen briefly; there is no separate flash setting.
- **Fonts:** web fonts load from Google Fonts; offline uses a system fallback.
- **No repeat button** for a sound or the briefing; start the dive again to hear it.

## Request or report an accessibility problem
Open an issue using the *Accessibility or playtest report* template, or email the maintainer (see the repository profile). Please say which device, browser, headphones and assistive technology you used.

Standards reference: the game targets the spirit of WCAG 2.2 and the Game Accessibility Guidelines; it has **not** been formally audited against either.
