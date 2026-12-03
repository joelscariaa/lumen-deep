# Design Reviews

A record of the review rounds with the project owner, what was asked, what changed and what it taught us. These are **design reviews, not user studies**: they reflect one person's judgement. A section at the end is reserved for playtests with blind players.

## Review rounds

| # | Request (summarised) | Response | Outcome |
|---|---|---|---|
| 1 | Before touching the game, make one 3D in-game concept image in a deep, green, luminescent, scary-ocean style from four references, plus one more with an "arcane" smooth 2D/3D look | Produced the concept images (an earlier attempt that rendered flat style variants was rejected) | Direction agreed: the textured 3D version |
| 2 | Textures feel pale and unrealistic: add rock walls and coral borders, keep the design style | Realistic wall, seabed and coral textures | Closer, but still "like a mesh" |
| 3 | Remove the black shape at the top; walls and seabed look like a mesh without texture | Removed the silhouette; added real triplanar textures | "Now it's more like it" |
| 4 | Make the fish smaller and more realistic, like a reference angler | New, smaller angler model | Accepted, texture still "mesh-like" |
| 5 | Fish needs a real texture; add motion blur; richer seabed and cliff textures from references; deep-sea lighting from references | Scale texture, rock detail, lighting, motion blur | Camera angle drifted, blur too strong |
| 6 | Restore the earlier camera; only slight blur at the edges; keep only decor that matches the rock and seabed | Camera restored, edge-only blur, decor pruned | Accepted |
| 7 | Replace the stripes with this fish-scale texture; make the lighting from above more realistic | Scale texture, top lighting | Accepted; fish now "rigid" |
| 8 | The fish is not following ocean physics, fins look straight and rigid | Vertex-shader swim animation: body wave and flexing fins | Accepted; "now to the real game" |
| 9 | Port everything into the game; fix fish clipping into walls; recolour the red/white UI to the game palette; redesign the whole UI from the launch page, original and not AI-looking, from three reference images | Clearance function; terminal-style UI | UI direction accepted |
| 10 | Follow two mockups for launch and index layouts; add motion graphics | Mockup-driven layouts, power-on, rise and glitch motion | Accepted |
| 11 | Chamfered ("rotated rectangle") windows everywhere; two control modes in settings (arrows default, swipe); 90/10 ear split; remove the explanation bar during play; pink jellyfish | All implemented | Accepted: "almost ready" |
| 12 | Remove the bottom position indicator while playing (keep only arrows in arrow mode, nothing in swipe mode); make it feel faster without making it harder | Indicator removed; faster visual feel with unchanged timing | Accepted |
| 13 | Make the Endless dive like a runner: gradual speed-up to about 40 km/h | Smooth ramp, speedometer, speed-up flashes, streaks | Delivered as v15 |

## What the reviews taught us
1. **Concept before build** prevents the costliest misunderstandings (round 1).
2. **Reference images carry more than words.** Every round that included a reference converged faster.
3. **Realism must be consistent.** One un-textured element (silhouette, fish, a coral that did not match) broke the whole scene (rounds 3, 5, 6).
4. **Information leaks matter in an audio-first game.** The position indicator (round 12) was a design bug disguised as a UI element.
5. **Speed is a feel, not a rule** (rounds 12 and 13): pace can be raised visually without making the game harder.

## Self-review against the design pillars

| Pillar | Verdict | Evidence |
|---|---|---|
| Eyes-closed first | Met in design; untested with blind players | Bots and simulation use only audio and haptics |
| Fair by construction | Met | Validator: 0 issues in all levels and the dive |
| Learnable in minutes | Unknown | Practice range exists; no learning-time data |
| Beautiful for everyone | Likely met | Positive review rounds 9 to 13 |
| No spoilers | Met after round 12 | Indicator removed |

## Playtest findings (to be added)
*Reserved. Add each session here with date, number of participants, device, headphones, and findings, following [PLAYTEST_PROTOCOL.md](PLAYTEST_PROTOCOL.md).*
