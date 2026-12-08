---
title: "Alpha - Stage 2.4: The civics map"
slug: legacy-devlog-r-13-civics-map
date: 2026-12-13
author: Max Hakin
series: "Legacy dev blog"
series_part: 10
summary: "The civics map from sixteen rounds of mockups is in the game: your civilisation's whole history drawn as one curve through time. Three rounds of checks, and the one change I took back."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, ui-design, mockups, devlog]
cover_image: media/10-r13-civics-map/civics-map-tiers.png
cover_alt: "Legacy's civics map: four quadrants in a frame seen at an angle, with a panel listing every tier's civics and what each would cost."
---

# Alpha - Stage 2.4: The civics map

In stage 1 I spent [sixteen mockup rounds in one day](legacy-devlog-alpha-stage-1) on a single
screen: the civics map. This step, R-13, builds it. Finished on 8 December 2026.

## What it shows

The civics map replaces two old screens, the slice's civics screen and its identity panel, because
your history *is* your identity.

- The two identity axes run across the floor, and **time runs through them** towards you.
- Your position at every turn is drawn as **one curve**, coloured by the quadrant it passes through.
- Every civic you took stands on the curve as a card, along with each heir's pull and revolution as a
  dashed jump.
- A frame marks where each new age began.
- You can scroll, drag a slider or step from one unlock to the next to travel through your history,
  and turn and tilt the view.

Beside it, **All tiers** unfolds a table of every tier: what you took and how, what you missed and what
a philosopher would charge to recover it, and what each future civic would cost from where you stand
now.

![The civics map at round 13 with All tiers open: two tiers listed, each civic free, priced or closed](media/10-r13-civics-map/civics-map-tiers.png)
*Early in a game, before the first tier: every future civic shows what it would cost from where you
stand.*

![The round 16 mockup of the civics map](media/03-alpha-plan/civics-mockup-round-16-final.png)
*The mockup it was built from (round 16).*

## 3D, drawn by hand

The plan said to build the map in Godot's 3D. But the mockup I'd chosen doesn't use real 3D. It
**projects** a 3D scene onto a flat canvas, with thick smooth lines, dashes, outlined labels and
fading cards. All of that is much easier to get right in 2D. So I decided to build it the same way as
the mockup: one 2D control that does the projection itself. It looks and behaves like the mockup,
without 3D meshes.

To draw the curve, the game now keeps every civic's round, how it was taken and what it cost, and each
heir's pull and revolution. While the game runs, only you can see your own history. Once the game is
over, the end screen has a "Civics map" button for every civilisation, so you can compare how everyone
got where they ended up.

## Three checks

This was the first step where I looked at the built screen and sent it back. My first look had five
changes:

1. The map was see-through, with the hex world showing behind it. **Make it opaque.**
2. **Raise the frame** a little.
3. I could click backwards along the history line but **not forwards**.
4. **The line looked flat.** Make it look more 3D, like a cylinder.
5. **Move the controls** and the All tiers table to the right side of the screen.

All five were made. The line became a shaded tube.

![The civics map with the line drawn as a shaded tube, a civic card standing on it](media/10-r13-civics-map/civics-map-tube-line.png)
*After the first check: opaque, the controls on the right, and the line as a tube.*

At the second look, the line still didn't look 3D to me. I also asked for one more thing: when the
tier table is open and you jump to an unlock on the graph, the table should jump to the **same tier**.
Both were built. The line became a solid shaded band, and the table now follows the graph.

At the third look the line still looked wrong. So I had it **reverted to the original plain line**, and
passed the step as complete. How the line looks can wait for the visual overhaul.

Rather than keep polishing one line, I'll come back to it with the rest of the art. Every other change
from the checks stayed, and the map works.

## Checking it

- **Screen tests** for the words and the data behind the map: the curve's points through all four
  quadrants, age frames, cards, the readout and the tier table. All 1,644 tests pass.
- **The smoke test** opens a civilisation's map at the end of a two-age game, steps back to an earlier
  unlock, clicks a card, closes it and opens another civilisation's.
- **5 two-age computer games:** no refused commands, every replay exact.
