---
title: "Legacy, part 2: The first age, from the menu to the end screen"
slug: legacy-devlog-02-vertical-slice
date: 2026-12-07
author: Max Hakin
series: "Legacy dev blog"
series_part: 2
summary: "How Legacy grew from a battle prototype into a vertical slice: generated planets, cities that sprawl or build upward, roads worn by commuters, identity that moves with your play, and an age that ends in golden or dark. Plus what I learned building it."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, vertical-slice, devlog]
cover_image: media/02-vertical-slice/2026-11-05-buildings-on-the-map.png
cover_alt: "Legacy on 5 November 2026: the cities of Harrowgate, Kelmouth, Ashford and Brindle on green hex land, with buildings, farms and paths between them."
---

# Legacy, part 2: The first age, from the menu to the end screen

In [part 1](legacy-devlog-01-idea-and-prototype) I built a prototype to prove that fighting over
Legacy's terrain is fun. It was. But a 4X isn't just battles, and the core of my pitch, *the land
shapes how you play, and how you play shapes who your civilisation becomes*, hadn't been tested at
all.

So the next phase was a **vertical slice**: one (rough) age of the game, small but complete, playable from the main menu to the end screen. It took me about 2 weeks to complete this slice.

<video controls muted playsinline preload="metadata" poster="media/02-vertical-slice/timelapse-poster.png" style="width:100%;height:auto">
  <source src="media/02-vertical-slice/slice-first-age-timelapse.mp4" type="video/mp4">
</video>

*A whole first age in 40 seconds: three computer civilisations on a generated planet. Recorded this
week from the current build, which plays the slice's content. Cities are founded, footprints spread
over the land, roads appear, and at round 79 the age ends and the results come up.*

## The plan: 28 steps and two design gates

The slice was a much bigger job than the prototype, so I broke it into **28 steps**, each with its own
written spec, and grouped them into milestones I could actually play: *New worlds*, *Settle and grow*,
*Contested land*, *Who you become*, *Full slice*, *Slice done*.

The most important thing in the plan wasn't a feature. It was two **design gates**: sessions with no
code at all, where I sat down and settled the exact rules and numbers before anything got built. Gate A
covered the world, cities, economy and territory; gate B covered identity, civics, ages and legends.
My product spec was deliberately vague in places ("cities sprawl across the map"), and without the
gates I'd have been making up answers on the fly, a different one in each step.

## What got built

### New worlds

Every game is on a new **procedurally generated planet**. Tectonic plates grow across the tile graph,
some become continents, and mountains rise where plates collide. Water is routed downhill to the sea, and a river that would stop on land ends in a lake. Each continent
gets exactly one grand river (*but I really like them so this is subject to change*), fords are rare, and whether you can walk across a continent is left to
chance: a mountain range might split it, with only the odd pass between the halves. My verdict when I
first saw it was "earth-like enough", which I'll take.

![The first generated planet, 29 October 2026: continents, oceans and raised highlands on a globe](media/02-vertical-slice/2026-10-29-first-generated-planet.png)
*The first generated planet, on 29 October 2026, the day the slice started.*

![A closer view of a generated coastline with rivers, highlands and a grand river running to the sea](media/02-vertical-slice/2026-10-29-generated-coastline.png)
*Later the same morning: rivers running downhill to the sea, and highland ranges.*

Fog of war. Unexplored land is hidden. You only know the terrain your units have actually seen.

![A planet almost entirely dark, with only a strip of explored land around two units](media/02-vertical-slice/2026-10-29-exploration.png)
*Exploration: everything your units haven't seen is dark.*

![The new game screen: map size, computer civilisations, seed, barbarians and city-states](media/02-vertical-slice/new-game.png)
*Setting up a new game.*

![Choosing a tribal history and an origin trait, with River folk offered because of the river near the start](media/02-vertical-slice/origins.png)
*Before you play, you choose a tribal history and an origin trait. The traits on offer depend on where
you start: settle by a river and you're offered River folk.*

### Horizontal or Vertical growth? Founding and expanding cities.

Cities are founded by settlers.

![A settler selected, with the tiles its city would claim outlined](media/02-vertical-slice/2026-10-29-founding-first-city.png)
*The first city about to be founded, 29 October: the outline shows the core land it would claim.*

![Harrowgate just founded, with its panel showing population 1, food, jobs and yields](media/02-vertical-slice/2026-10-29-harrowgate-founded.png)
*A few hours later: Harrowgate, the first city, with its jobs and yields.*

Every city has a **core** (its centre, its quarters and a ring around
them) that only it can build on, and a **disputed** zone beyond that, where neighbours can compete to
build improvements.

Cities grow in two directions. **Outward** is cheap, but it eats farmland and gives you a longer
border to defend. **Upward**, raising a quarter's density, gets more out of the same tiles, but costs
more and needs technology. Replacing a good farm with a market quarter is a real decision.

To grow a cities inner land (the undisputed land only you can utilise) you have to build out the cities core, as can be seen in the screenshot below. This is done by building **Quarters**, adjacent to your city's core (your city centre, and any connected quarter). Technologies / Civics will expand your inner land in the future, as well as your claim on disputed lands.

![Harrowgate at round 50 with a long text panel listing everything it could build](media/02-vertical-slice/2026-10-29-city-production-panel.jpg)
*That evening, production and quarters worked, but everything was a wall of text. Every system shipped
playable first, with plain UI, and the look came later.*

![The same land on 5 November with buildings drawn on the map: Harrowgate, Kelmouth, Ashford and Brindle](media/02-vertical-slice/2026-11-05-buildings-on-the-map.png)
*A week later, buildings appeared on the map. They're drawn from their context (tile, neighbours,
level), so a future art pass can replace the look without touching the rules.*

![Close-up of Kelmouth's mines and houses](media/02-vertical-slice/2026-11-05-buildings-close-up.png)
*Close up: Kelmouth's mines and the houses of Harrowgate's quarters.*

Every quarter and improvement needs **people** to work it. A farm gives housing and jobs, a mine gives
only jobs, and a neighbourhood gives mostly housing.

### Roads nobody plans

This is one of my favourite systems. There are no road-building workers. Instead, **people wear paths
into the land.** Every round, each worker walks from the city centre to their job, and trade routes
add their own traffic. A few journeys make a trail, tens make a dirt path, and hundreds make a road.
Roads that stop being used slowly return to nature.

Roads matter: iron only counts while its mine is connected to your cities, and an improvement far from
its city with no road or river only yields half.

![Near Kelmouth, labels show a trail, a dirt path and a road worn into the land](media/02-vertical-slice/2026-11-05-roads-worn-by-traffic.png)
*A trail, a dirt path and a road, all worn by traffic. Nobody built them.*

### Contested land, war and peace

Moving onto a rival's improvement in peacetime is a **provocation** that gives them a grievance.
Grievances are what make a war *justified*. Declaring war without one costs stability and pushes your
identity towards militarist. In war, hold an enemy improvement for a full turn and it's yours.

![A banner reading "Northreach declares war!" over the map](media/02-vertical-slice/2026-11-05-war-declared.png)
*Getting the news.*

The world also has **barbarian camps**, which grow stronger and send out raiders, and
**city-states** you can trade with.

![Close-up of a barbarian camp labelled Camp 3 next to three units](media/02-vertical-slice/2026-10-31-barbarian-camp.png)
*A barbarian camp, 31 October.*

### A new interface

Partway through I had to revamp the HUD, even if just a little, as it was bumming me out: a yields bar along the top, an end-turn button in
one corner and a dial in the other. Clicking a city or a unit opens a **radial menu** around it, with
the wedges flying out one after another. I based the animation on a reference video I'd found.

![The first main menu: New game, Continue, Load, Settings, Quit](media/02-vertical-slice/2026-11-01-first-main-menu.png)
*The first main menu, 1 November. Until then the slice was only played from the Godot editor.*

![Before the redesign: the game with a plain text panel and buttons, round 30](media/02-vertical-slice/2026-11-01-hud-before-redesign.jpg)
*The HUD on the afternoon of 1 November, before the redesign.*

![After the redesign: a yields bar along the top, a dial bottom left, an end-turn circle bottom right and a card-based tech tree](media/02-vertical-slice/2026-11-01-hud-after-redesign.png)
*The same game later that day, after the redesign, with the new tech tree open.*

![A city's radial menu: improvements, buildings, train, stats and population](media/02-vertical-slice/city-radial.png)
*A city's radial menu as it stood at the slice's sign-off, with its build queue on the right.*

### Who you become

This was the part I most wanted to prove. Civilisations start almost blank, with three identity axes
(**authority–liberty**, **militarist–diplomatic**, **tradition–progress**). Your actions move you along
them: wars, peace, captures, quarters, techs. Each source has a cap, so no single action can be farmed.

![The identity panel showing three axes and the latest shift: +3 diplomatic for making peace](media/02-vertical-slice/identity-axes.png)
*The identity panel at sign-off. Making peace just nudged this civilisation three points towards diplomatic.*

Twelve **civics** unlock for good when your position reaches them. You can't buy one outside your
position; you have to become it.

![The slice's civics map: three square charts, one per pair of axes, with twelve civics around them](media/02-vertical-slice/civics-three-axes.png)
*The slice's civics map at sign-off. It works, but as you'll see in part 3, it's the screen I've since redesigned
most.*

### The end of an age

The age ends on a countdown once most of the world has reached the next age's technology. Each
civilisation's **age points** (military, science, culture, economy, diplomacy) are compared against a
target, and its age is **golden, normal or dark**.

- **Golden or normal:** choose one of three heirs, each with a leaning and two characteristics.
- **Dark:** accept a revolution that throws your identity across an axis, or carry on with lasting
  penalties.

![The transition screen after a dark age: accept the revolution, or go on with lasting penalties](media/02-vertical-slice/age-transition.png)
*A dark age. Accept the revolution, or let Elowen succeed and live with a dark legacy.*

## Legends

Another design element of the game that I'm really excited about, *Legends*. Grand strategy games often play along with earths histories, using wonders and great people that we already know. Whenever I would play however I would want to set my own path, make my own history. This is where the idea for Legends came from.

The game is designed to respond to great deeds throughout the world; armies with a mythic battle record, a city that survives a great siege, a bridge that facilitates bountiful trade. All of these become candidates through their deeds during the age, and the best are crowned at the end of each age, and become *Legends* in their own right.

Legendary units and buildings gain unique bonuses and mechanics. (this bit is to be implemented in the future but you get the intention)

![The world map at the end of an age, with several civilisations' cities and borders](media/02-vertical-slice/age-end-map.png)
*The end of an age in a computer-only game, with the whole map revealed.*

## Lessons learned

**1. Decide before you build.** The design gates were the best decision of the slice. Every time a
spec left a question open, I made the call once, it was written down, and every later step
built on it.

**2. The repository is the memory.** I started every step as if I were coming back to the project
cold: from the project's context, the step's own spec and the progress log, and nothing else. Anything
a later step would need went into those documents rather than staying in my head. It felt bureaucratic
at first, but it meant that when I reached step 23 I knew exactly what I'd decided in step 9.

**3. Good foundations have a running cost, and it's worth paying.** Every new kind of state (cities,
roads, identity) had to reach the fingerprint, the player views, the save format and the tests. That
cost something in every step. In return, every game I've ever played still replays bit for bit, and
problems surfaced as failing tests instead of strange bugs weeks later.

**4. Let the computer play thousands of turns.** The arena from the prototype grew into a full-game
arena: 20 computer-only ages checked after each change. It settled two of the prototype's open
questions with numbers rather than feelings:
- **Rivers:** standing in a ford is now −35% and attacking out of a small river −20%. A careless charger
  now beats the river's defender 4 times in 10, down from 10.
- **Randomness:** damage varies by ±10% instead of ±5%, so seeds actually produce different battles.

It also showed me what numbers *can't* fix: archers dominate because of a rule (no damage back), not
their strength, which makes sense. Archers rule!

**5. Measure speed early.** I set budgets at the start (a computer turn under 1 second, a round under
5, loading a game under 5) and checked them all the way through. When loading crept up to 3 seconds,
the profile showed it was almost all fingerprinting, and a faster fingerprint brought it down to 1.5.
At sign-off, the slowest computer turn took 67 milliseconds.

**6. Play the whole game earlier.** My biggest mistake. I left full playtests until the very end, and
when I finally played three full games I did it to explore rather than to win. I went **dark in all
three**, stayed at two cities while each computer reached six, and got the slice's first ever
revolutions. They were useful games, but they couldn't fully answer my questions. Of the five questions
I set for the slice, I gave a clear yes to the first ("do you choose city sites because of the
terrain?"). The others are still open, and I've carried them into the alpha.

**7. "Good for now" is an honest sign-off.** My verdict was "it seems good for now". The loop works
end to end, it's fast, and it's exact. What's missing is the part that makes identity *feel* like
yours, and playing it showed me what that needs.

## Ideas that grew out of playing

Playing the slice is where most of my new ideas came from. On 5 December I wrote them all down in one
go:

- **Officials.** The ruler and their family and courtiers, placed in roles: generals, scientists, city
  administrators, envoys, spies. They should matter, and they should be people.
- **Two identity axes with time as the third.** Three axes made civics hard to steer. Instead: two
  axes, civics that unlock at set times, and the quadrant you're in deciding what you can take.
- **Culture as a currency**, for buying civics from a neighbouring quadrant.
- **A chronicle.** When something great or terrible happens (a city survives a siege, an army is
  wiped out), a card should pop up, and the civilisation should keep its history.
- **A grand bridge** to carry a city across a grand river, and **freshwater fish** to make grand rivers
  worth settling.
- **Real trade** between cities, with markets and traders.
- **Coalitions against a runaway leader**, so one civilisation storming ahead in legacy can be
  denounced and fought.

All of them went into the plan for the alpha, which is part 3.
