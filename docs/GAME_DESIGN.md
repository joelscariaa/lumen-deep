# Game Design Document

## 1. Pitch
You are an anglerfish in a dark trench. Small fish chirp; jellyfish are silent. Follow the chirp, feel the danger, and play with your eyes closed.

## 2. Pillars
1. **Eyes-closed first.** Everything needed is delivered by sound and vibration.
2. **Fair by construction.** Every beat has a safe, reachable lane. Nothing hits you that the information given could not have saved you from.
3. **Learnable in minutes.** One sound to follow, one signal to dodge, and a practice range that tells you how you did.
4. **Beautiful for everyone.** A sighted friend sees a rich deep-sea world, not a "special" mode.
5. **No spoilers.** No on-screen cue may reveal position earlier than the sound.

## 3. Core loop
Listen for a small fish, swim until its chirp is centred, swallow it, repeat. When the phone vibrates, you are in a jellyfish's lane: swim to another lane. Streaks raise the score.

## 4. Mechanics

### 4.1 Lanes and movement
- Three lanes: left, centre, right. The player starts in the centre.
- One lane per input. Edge bump if you push past the edge.
- Whoosh and a lane-specific note confirm every lane change.

### 4.2 Small fish (rewards)
- One identical soft sung note. Position is conveyed only by stereo placement.
- Ear split: 90% of the sound in the near ear and 10% in the far ear; 70/70 when centred.
- A **double chirp** means the fish is two lanes away.
- Ping rate rises as the fish approaches. Only the nearest one is heard, so two never sound at once.
- Small fish always sit in a safe lane.

### 4.3 Jellyfish (danger)
- Silent. Pink.
- **Vibration only in the last 1.2 s** before reaching the player, and **only if it is in the player's lane**.
- Never vibrates while a small fish in the player's lane is still about to be caught.
- Intensity rises as impact nears. Settings: off, medium, strong.
- A hit costs 50 points, breaks the streak, empties the burst charge and plays a thump.

### 4.3b Bonus actions
Both are optional: every beat can be passed without them, and neither tells the player anything they have not already heard or felt.
- **Close call:** leaving a jellyfish's lane in the last 0.7 s, after the vibration has begun. +50, announced once the jellyfish has passed.
- **Lure Burst:** four small fish charge the lure (a chime says it is ready). Using it removes every jellyfish due in the next 1.7 s, +40 each. Levels 2 and 3, Together and the Endless dive.

### 4.4 Beats and fairness
A *beat* is one spawn event. Types: `free` (a small fish only), `gate` (a small fish and a jellyfish in another lane), `wall` (a small fish and jellyfish in both other lanes), `rock1` (a single jellyfish in the player's known lane). The generator tracks where the player could be (`prev`) and only places a small fish in a lane reachable in `STEP` 0.45 s plus 0.30 s per lane crossed. A `validate()` pass re-checks every beat.

### 4.5 Scoring
- Catch: **100 + 25 × min(streak − 1, 4)**.
- Hit: **−50** (not below zero), streak reset.
- Miss (the fish gets away): streak reset, two quiet tail flicks.
- Close call **+50**. Lure Burst **+40** per jellyfish.

## 5. Modes and content

| Mode | Details |
|---|---|
| Level 1: Basic hearing | 12 fish, pass at 8, arrival 4.2 s, gaps 2.4–3.0 s |
| Level 2: Good hearing | 12 fish, pass at 9, arrival 3.2 s, gaps 1.6–2.2 s |
| Level 3: Excellent hearing | 18 fish, pass at 14, arrival 2.6 s, gaps 1.25–1.7 s, jellyfish walls |
| Practice 1: Lanes | Learn whoosh, lane note and edge bump |
| Practice 2: Small fish | Ten slow fish, told how you did |
| Practice 3: Jellyfish | Slow jellyfish that drift at you, to learn the vibration |
| Practice 4: Together | A short gentle run with both, no score |
| Extra: Endless dive | No end; speed ramps past 40 km/h; five hits end it; best score saved |

Levels are called dives in the game. Passing a level unlocks the next (a Settings link, "Unlock all dives", skips this). Each level records a best score and star rating. Each level has a spoken briefing (skippable) with a listening test of the five pan positions.

### 5.1 The second world: the snow road
The snow road changes the story, the picture and most effects. It does not change the rules, the ear split, the double ping or the vibration window, so a player who has learned one world can play the other.

| Level | Details |
|---|---|
| 1: Steady ears | 12 lanterns, pass at 8, arrival 4.0 s, gaps 2.3–2.9 s |
| 2: Storm ears | 14 lanterns, pass at 10, arrival 3.1 s, gaps 1.55–2.1 s |
| 3: Whiteout ears | 20 lanterns, pass at 15, arrival 2.5 s, gaps 1.2–1.65 s, both sides blocked |

- **Lanterns** jingle with sleigh bells, the same length as the chirp, with a low bell inside for ears that miss high sounds.
- **Dangers** are down and still, or rolling in their lane, well before they arrive. Trees fall across the outer lanes only, because a tree cannot reach the centre lane without crossing another. Inside the snow shelter only snowballs appear.
- **Night drive** hides lanterns and dangers. The headlights show the road, never what is on it.

## 6. Controls
- **Arrows (default):** two large buttons; also keyboard Left/Right or A/D.
- **Swipe:** flick left or right with a thumb anywhere on the play area; one lane per flick, 26 px threshold. The arrows are hidden in this mode.
- **Lure Burst:** round centre button, swipe up, Space, Up or W.
- Pause button, Escape or P pauses. The game also pauses when the tab is hidden, and waits for the player.

## 7. Presentation
- **Snow road:** winding road, rocky cliff and open valley, pines, mountains, cabins, a timber shelter, low sun and steady snowfall.
- **World:** deep green trench with layered rock, boulders, coral, kelp, sponges, vents, a whale skeleton and stone arches; light shafts, shadows and moving light on the sand.
- **Angler:** sculpted body, long teeth, translucent fins, glowing lure that lights the rock around it.
- **Impact:** lunge on a catch, camera shake and recoil on a sting, shockwave on a burst. Shake can be softened or turned off.
- **Pace feel:** camera FOV and rumble, streaks and edge blur rise with speed.
- **Night mode ("Enter night"):** the world almost dark with the lure as the main light; a blindfold-style challenge for sighted players.
- **Interface:** each menu is a camera shot of the live anglerfish or car, with large type and fang-shaped buttons that read as icicles on the snow road.
- **Audio:** fish chirp, whoosh, lane notes, edge bump, bite and gulp, miss, hit thump, charge chime, burst boom.

## 8. Difficulty design
Difficulty rises through arrival time, gaps and jellyfish patterns; **visual speed is deliberately decoupled** from difficulty. The Endless dive ramps arrival time from 4.2 s to 2.1 s and the gap from about 2.7 s to 1.2 s over about 120 beats.

## 9. Design risks (to test with players)
- Is 90/10 the best ear split?
- Is 1.2 s enough warning on a slow vibration motor?
- Is the double ping clear enough for two lanes away?
- Does a single-jellyfish beat feel unfair without a direction hint?
- Is the Endless dive's top speed fun or fatiguing?
