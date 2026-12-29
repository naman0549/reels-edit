# Black stage pop-out: the look and how it is built

## Two states
- **Window.** Graphics on a near-black stage, the speaker in a rounded window along the bottom (x 71-1009, top y 1328, runs off the bottom). Head and hat break out over the
  top edge: that overlap is the signature, so the cutout must be clean.
- **Close-up.** The window opens to the full frame in half a second and the speaker fills it for 3 to 6 s, creeping in 5%. Use it for a turn, a claim or a feeling, where there is
  nothing to picture. About three times in 50 s. `close_ups` in reel.json: `[take, seconds, take, seconds]`, open and close.
- Jump cuts in the footage hide in a small eased push with a touch of defocus. No film burns, no white except type and rims.

## Stage
- Near-black plaster (`assets/tex/stage.jpg`) that drifts very slowly, under a faint dot grid (42 px). Never flat black.
- Write graphics at x 100-980, y 440-1230. The engine shows them at 89% (`.fit`), so they end above the caption. A title sits at y 266-390 and is not scaled.
- Every scene floats up slowly the whole time; `cam()` pushes in on the thing being named. Prefer one map the camera travels over to three separate scenes.

## Type
- Inter Tight 720, tracking -.04em, tight lines. **One** light condensed italic word per title (Didot Italic, which comes with macOS, squeezed to .76 wide; Fraunces if it is missing).
- Line two carries a thin glowing line (`under`) or a solid bar (`bar`). Alternate them. The letters fade in left to right while the line runs under them (`letters`).
- Titles say what the scene is, in title case, five words or fewer. `label()` is the same lockup, smaller, beside an object.
- Captions: one or two words, 58 px white, hard swaps on the voice, always just above the head (stage.js follows the measured height). Never on the face or chest.

## Colour
- Orange `#cf420f` bars, `#e8501f` lines and glow, set in reel.json `accent`. One accent.
- Red tint = goes, green tint = stays. Nothing else is coloured except real logos and pictures. Keep the footage's own colour.

## Motion
- Graphics **flicker** on over eight frames (`scene` does it; `flick` for one part), then keep drifting. They leave in a 0.14 s fade. Moves ease in and out, nothing bounces.
- Every part lands on the word it pictures: `at("take", seconds)`, with the seconds `stage cut` prints.

| Helper | Does |
|---|---|
| `scene("#a", t0, t1, {first:true})` | one scene, from t0 to t1. `first` shows it from frame one |
| `cam("#a", t, {x, y, scale}, d)` | moves the camera over a scene. Parts with class `free` drift but do not ride it |
| `letters("#aT", t)` | a title or label arrives, its line or bar with it |
| `flick` `pop` `rise` `fade` `out` | one part arrives or leaves |
| `lit("#a .on", t)` `press("#a", t)` | a tile or step lights up, or gives a small push |
| `draw(".wire", t, d, stagger)` | a line draws itself (`pathLength="1"`) |
| `count("#n", 240, t, d)` | a number counts up, only on whole finished frames |
| `type("#k", t, d)` | types the text in `data-text` |
| `rays("#b", t0, t1)` | the loose rays round a `burst()` tile breathe and turn |

## Objects that suit it
A tile with loose rays (`burst`), cards orbiting a tile on an arc of light, a framed glowing wall of posts, a phone zoom with a counter, a chat box (`composer`), a map of tiles and wires
with a round hub, a scan bar with labels, a sorted grid, a comment bar and a card for the call to action.

More parts in `engine/parts.py`, placed on the usual x 100-980, y 440-1230:
- `ticket(id, x, y, w, "General Admission", "$49", "Your Event", hot)`: a ticket centred on x, y, dark or in the accent colour with `hot=True`. Two in one spot with `rotateX` make one that flips.
- `ptile(id, x, y, s, person(w))`: a person on a tile. `lit("#a .on", t)` turns it the accent colour, `press("#a", t)` gives it a small push.
- `site(id, x, y, w, h, inner)`: a light browser window, with `.btn` buttons and `.ln0` lines of copy. `cursor(w)` clicks in it.
- `step(id, x, y, w, icon, name, note)`: one channel or workflow step. Join them with `path("hot", d)` inside `svg()`, and `draw` it.
- `seats(front, rows)`: a seat map under a stage; tween the fill of `.sv` (front rows) and `.sg`. `bubble(w)` is a text message.

## When the speaker has no hat
Hair can stand higher than a cap, and captions run into it unless the layout gives them room. Set `"tall_hair": true` in `reel.json`. It lowers the speaker in the window, shows graphics
at 86% (end them by about y 1180), keeps raised hands inside the window, hangs close-ups from the top of the footage and puts a soft glow behind dark hair.

## Sound
Voice first. A music bed very low, small ticks on landings, a soft whoosh on each open and close (added for you). -14 LUFS, peak under -1 dBFS.

## What breaks
- A part that rises from below passes behind the caption. Bring it in from above or the side, or start it no lower than y 1230.
- The kit moves `.cam`, `.world` and the title. Put your own transforms on a child, not on those.
- `count` and hard swaps belong on whole finished frames (`fr(t)`), or motion blur mixes two states.
- A chair or wall in the cutout: film with some distance to the wall, or pick another take.
- A picture with a black background shows as a box on the textured stage. Clip it to its own shape (`clip-path`).
- Never count a price up through wrong amounts. Show the real one on its word.
- A highlighter over a page needs the page and the bars in one wrapper with `isolation:isolate`, or it covers the words.
- Text covered on purpose (a pile of buttons) needs `data-layout-allow-occlusion` on what covers it, or `check` fails.
