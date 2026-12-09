---
title: "Alpha - Stage 1.8: Grand rivers worth settling"
slug: legacy-devlog-r-08-grand-rivers
date: 2026-12-12
author: Max Hakin
series: "Legacy dev blog"
series_part: 7
summary: "A closer look at Legacy's grand rivers: freshwater fish to work, and a grand bridge that carries a city across the river and becomes a crossing for everyone, enemies included."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, map-generation, devlog]
cover_image: media/04-alpha-stage-1/grand-bridge.png
cover_alt: "A grand bridge across a grand river beside the city of Harrowgate."
---

# Alpha - Stage 1.8: Grand rivers worth settling

[Alpha Stage 1](legacy-devlog-alpha-stage-1) mentioned grand rivers briefly. This post looks at them
more closely. I built this step on 5 December 2026.

## The problem

Legacy has two kinds of river. Small rivers are passable. **Grand rivers** can only be crossed at fords
and bridges, so they shape where armies can go. That makes them great for battles, but until now they
gave you no reason to build a city beside one. They were walls, not places.

This step gives them two things: something to work, and something to build.

## Freshwater fish

Some stretches of grand river now carry **freshwater fish** (think salmon). Like sea fish, they're
worked by fishing boats: the boats give 2 food, and the fish add 2 more. Boats can't work any other
grand-river tile.

![Two freshwater fish markers on a grand river beside the city of Kelmouth, with a sea fish marker further off](media/07-r08-grand-rivers/freshwater-fish.png)
*Freshwater fish on a grand river below Kelmouth, with a sea fish further off for comparison.*

Fish only appear on stretches with no ford or bridge. Grand rivers are deliberately rare: about two a
planet. Finding one should feel like finding a good spot.However, I enjoy them so much I think I'll increase their frequency.

There was one technical detail I cared about. The planet generator runs in stages, each drawing from
the seeded random generator. If I'd added the fish into an existing stage, every draw after it would
shift and **every generated planet would change**. So the fish have their own stage with its own random
stream, and a test checks that a planet changes only where fish are placed. Same seed, same planet,
now with fish.

## The grand bridge

A city next to a grand river can build a **grand bridge** across it, once it has Masonry. It costs 60
production, or **half on a ford**, where the river is already shallow.

It works like a quarter. The land around it becomes the city's core, so **the city continues across
the river**, and it can build more quarters on the far side. It gives 1 housing and a job worth 1
wealth. I chose a job rather than a flat bonus, so the wealth comes when someone works it.

![A grand bridge across a grand river beside Harrowgate](media/04-alpha-stage-1/grand-bridge.png)
*A grand bridge carrying Harrowgate across its river, labelled on the map like a quarter.*

### A bridge for everyone

The biggest decision was whether other players could use it. I decided yes: once it's built, a grand
bridge is a **crossing for everyone, enemies included**, like any other bridge. It's a real trade-off.
Your city gains land and a new route, but you've also opened a way across a river that used to protect
you. Bridges can't be destroyed yet; that will come later.

Building this meant solving a small puzzle. The terrain map is fixed during a game, and online play
will check that each player has the same one. So a built bridge can't edit the map. Instead, built
bridges are a **layer over the map** that every movement rule reads. And it follows the fog of war:
another player's units only route across your bridge once they've seen it.

## Teaching the computer

The computer builds grand bridges too, with a simple rule: build one where a city sits on a grand
river with land across. At first, with a low weight, it built none in 20 games. With a higher weight,
it built two.

That sounds low, but it's honest. The computer's cities rarely sit on grand rivers: 6 out of about 370
across those games. Bridges will stay rare unless the computer learns to value river sites when it
settles.

## Checking it

- **Tests** for every rule: fish only on grand rivers (over 8 planet seeds), the boats' yield, the
  bridge's core land, housing, job and half cost on a ford, every way a bridge is refused, and routes
  across it for its owner and for others once they've seen it. All 1,445 tests pass.
- **20 computer games** to the end of the age: no refused commands, every replay matched, and the
  slowest computer turn took 60 ms.

## Built early

This step was planned for after the vertical slice was signed off. But it didn't depend on anything the
sign-off would bring, and it didn't touch the parts of the slice still open then, so I built it a day
early. Working in separate branches made that safe: it stayed on its own until the slice was done, then
merged in.
