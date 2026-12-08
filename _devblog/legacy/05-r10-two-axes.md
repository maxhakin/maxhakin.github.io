---
title: "Alpha - Stage 2.1: Two axes and four quadrants"
slug: legacy-devlog-r-10-two-axes
date: 2026-12-08
author: Max Hakin
series: "Legacy dev blog"
series_part: 5
summary: "The first step of stage 2 rebuilds who your civilisation becomes: two identity axes instead of three, four quadrants, a record of where you stood every turn, and an unexpected computer bug the change shook loose."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, ai, devlog]
cover_image: media/03-alpha-plan/civics-mockup-round-16-final.png
cover_alt: "Mockup of Legacy's planned civics map: a coloured curve running through four quadrant panels in 3D, with unlock cards standing along it."
---

# Alpha - Stage 2.1: Two axes and four quadrants

[Stage 2.0](legacy-devlog-alpha-stage-1) laid the groundwork. Stage 2, **"Who rules"**, is the big one:
identity, culture, civics, governments, and then a whole court of officials. Rather than wait until
the end of the stage, I'm going to write up the steps as they land. This is the first one.

## Why change identity at all

In the vertical slice, a civilisation's identity moved along **three axes**, and civics unlocked by
themselves when you went far enough along them. It worked, but it was hard to steer. With three axes
pulling at once you couldn't tell where an action was taking you, and the civics screen needed three
square charts to show it all.

![The slice's identity screen, with three axes](media/02-vertical-slice/identity-axes.png)
*Before: the slice's three axes.*

So identity now runs on **two axes**:

- **Globalism ↔ Nationalism:** how your people deal with the world. Open, allied and trading abroad,
  or turned inward to the nation, its army and its expansion.
- **Liberalism ↔ Conservatism:** how they change. Spreading wide, reforming and learning, or building
  up, keeping and ordering.

Each runs from −100 to +100. Which side of zero you're on puts you in one of **four quadrants**:

| | Liberal | Conservative |
| --- | --- | --- |
| **Nationalist** | Vanguard | Bastion |
| **Globalist** | Commonwealth | Covenant |

Your quadrant is decided by sign alone, with no neutral band in the middle. That was a deliberate
choice. You're always in exactly one quadrant, so there's always one diagonal quadrant you're furthest
from, and later that's the one whose civics are closed to you. Sitting in the centre can't give you
everything. (Landing exactly on zero keeps you on the side you were last on.)

## What moves you

Every action that says something about your civilisation nudges one axis or the other. The table
behind it has **22 rows**, and I wanted it to read *kinds* of action rather than map the old axes
across one to one. A few examples:

- Declaring a war of expansion or capturing a city pushes you **nationalist**. Declaring a war
  without justification pushes you further, and conservative too.
- Making peace, holding peace and trading with city-states push you **globalist**.
- Founding cities (going wide), researching and building scholars' quarters push you **liberal**.
- Densifying a quarter (building up), farming and earning traditions push you **conservative**.

Every row has a cap per age, and most only fire every few times, so you can't farm your way to a pole
by repeating one cheap action.

Each civilisation's starting tribal history now begins 10 points into one quadrant: **Raiding clans**
(Bastion), **Council of elders** (Covenant), **Wandering traders** (Commonwealth) and
**Star-watchers** (Vanguard). Heirs now lean towards one of the four poles, and a revolution jumps you
30 points along one axis.

## Keeping the history

Here's the part a player won't notice yet. At the start of every one of its turns, each
civilisation's position is now **recorded**. Your own history is yours alone while the game runs, and
everyone's is revealed at the end.

That record is what the **civics map** will draw in a later step: your position every turn as one
curve running through time, coloured by quadrant. I spent sixteen mockup rounds on that screen in
stage 2.0. Now the game is keeping the data it needs.

![Mockup of the planned civics map: a 3D curve through four quadrants](media/03-alpha-plan/civics-mockup-round-16-final.png)
*The civics map mockup from stage 2.0. This step records the positions its curve is drawn from.*

Until the civic tiers arrive in the next step or two, the slice's twelve civics stay as a stopgap.
Each now belongs to a quadrant and unlocks when you're 20 points towards both of its poles, so the
game is playable on two axes in the meantime.

## The bug that wasn't about identity

After the change, one of the computer's economy tests started failing. On one particular seed, a
computer civilisation was going 22 rounds with **no army at all**.

At first it looked like an identity problem, but it wasn't. The new starting positions changed the
random draws, so this game played out differently, and barbarians picked off that civilisation's units
one by one. That exposed two weaknesses in how the computer plans that had always been there:

1. Units queued in slow cities, which wouldn't be finished for ages, counted as its army, so the
   computer thought it was defended.
2. With no army on the map, it still queued settlers first.

Now a queued unit only counts if its city will make it soon, and a civilisation with nothing to fight
with builds a defender before another settler. Neither fix alone was enough to pass the test. Both
together are.

I like bugs like this. The repeatable simulation meant I could replay the exact game, round by round,
and see where it went wrong, rather than guess at it. It does make me realise what a daunting task designing actually smart AI will be, but that's a worry for another day.

## Checking it

- **All the tests pass**, 1,612 of them, including one for each of the 22 shift rows: each fires on
  its event and only then, and stops at its cap for the age.
- **10 two-age computer games:** every game reached the end of both ages, no command was refused, and
  every replay matched its record exactly.
- **Speed is well within budget:** the slowest computer turn took 96 ms, the slowest round 259 ms.

### One thing that didn't come out as planned

In those ten games, **nobody ever ended up in Covenant** (globalist and conservative) by the end of an
age. At the first age's end, 18 of the 30 civilisations were in Commonwealth, 8 in Vanguard and 4 in
Bastion.

The reason is in the numbers: the liberal rows outweigh the conservative ones for the way the computer
plays. Founding cities, researching and building scholars' quarters all add up, so even the Council of
elders, which starts in Covenant, drifts to the liberal side by around round 50.

I haven't changed any numbers for it yet. This shift table is a starting point that I've already
planned to overhaul before the alpha release, and I want to see how it feels when I play myself at the end of
this stage before tuning it.

## Next: culture

The next step gives identity a currency. Culture becomes a fifth yield that you bank, and it's what
will pay for a step sideways into a neighbouring quadrant's civics.
