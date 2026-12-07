---
title: "Legacy, part 1: where the land decides the war"
slug: legacy-devlog-01-idea-and-prototype
date: 2026-12-07
author: Max Hakin
series: "Legacy dev blog"
series_part: 1
summary: "The idea behind Legacy, a turn-based 4X on a spherical hex planet, what I think makes it different, and the prototype I built to answer one question: is fighting on this terrain fun?"
tags: [legacy, gamedev, 4x, strategy, godot, csharp, prototype, devlog]
cover_image: media/01-prototype/2026-10-27-attack-forecast.jpg
cover_alt: "The Legacy prototype on 27 October 2026: red and blue units face each other across a ridge of grey cliffs, with an attack forecast showing high ground +20%."
---

# Legacy, part 1: where the land decides the war

I've played strategy games for most of my life: Civilization, Humankind, Old World, Crusader Kings.
Over the years I kept running into the same itch none of them quite scratched, so I've started
building the game I want to play. It's called **Legacy**, and this is the first of a few posts about
how it's going. First up was building a prototype.

![The prototype on 27 October 2026: red infantry on high ground above a cliff, blue infantry below, and a forecast showing the defender's +20% for high ground](media/01-prototype/2026-10-27-attack-forecast.jpg)
*The prototype on 27 October 2026, the day after I started. Before you attack you see exactly what
will happen: this attack is a bad idea, because the defender has the high ground (+20%) and two
army-mates beside it (+20%).*

## The itch

In most Civ-style games, **combat is shallow**: you stack the bigger number and walk it at the enemy.
The **civilisations are costumes** for real-world history: you pick "Rome" and get Rome's bonuses
whatever you do with them. And **your identity rarely changes** because of how you play.

Grand-strategy games like Crusader Kings get the personal story right, with rulers, heirs, marriages
and betrayals, but there's very little happening on the map itself.

Legacy aims for a gap somewhere between the two. My one-line pitch for it is:

> **The land shapes how you play, and how you play shapes who your civilisation becomes.**

Three pillars, in order of priority:

1. **Tactical terrain and warfare.** Height, cliffs, rivers, bridges and chokepoints decide battles.
   Buildings grow into the land rather than sitting on top of it.
2. **Player-made history.** An earth-like world with no borrowed history. Your civics grow out of how
   you play, a revolution can break the pattern at a cost, and legends are earned by deeds rather than
   picked from a list.
3. **The dynasty.** Inspired by the aristocracy of Dune. A ruling family whose heirs and courtiers rule, fight and marry across the ages.
   It gives the story faces and names.

## What makes it different

**A real planet.** The map is a hex grid wrapped around a sphere, made by subdividing an icosahedron.
That always leaves exactly **12 pentagon tiles**, which the generator tucks away in the oceans where it
can. Zoomed in, the map looks completely flat. Zoomed out, it curves gently back into a globe.

![The very first build: a plain green hex sphere with one tile selected and its six neighbours highlighted](media/01-prototype/2026-10-26-first-sphere.png)
*Day one, 26 October 2026: 4,002 tiles on a sphere, one selected with its six neighbours. The two
small red tiles are pentagons.*

![The same grid zoomed in, now looking like a flat hex map](media/01-prototype/2026-10-26-zoomed-in-flat.png)
*The same planet zoomed in. A shader redraws it around the camera, so up close it's a true flat map.*

**Height matters.** There are five land levels plus water. Any two neighbouring tiles more than one
level apart have a **cliff** between them, and cliffs can't be crossed without a path or a climbing
unit. High ground gives a clear combat bonus, and it blocks sight: a unit in a valley can't see past
the walls of the pass.

**Rivers take up space.** Small rivers can be waded. **Grand rivers** fill the whole tile and can only
be crossed at the occasional ford or at a bridge, so a river line is something you plan around.

**Armies of three.** An army is three units standing on three separate tiles, moving as one shape.
One order marches the whole army: it stretches into a column to squeeze through a one-tile pass, then
fans back out into a wedge, line or triangle on the other side. The units have to stay connected, and
two units on either side of a cliff are only linked through a third. That third unit is now the weak
point, and breaking an army's formation is a real tactical goal.

**Who you become.** Civilisations start almost blank. Your position on a set of identity axes moves
with what you actually do (wars, trade, building upward or outward) and decides which civics you can
take. At the end of each age you pick an heir, or a revolution picks one for you.

**An ending everyone builds towards.** Every game ends in a cataclysm. The civilisation with the
greatest legacy across every age wins, and surviving the cataclysm is worth a large bonus. Unless, of course, you achieve world domination.

## Built to last from day one

I come from Godot and GDScript, and Legacy is my first big project in C#. I'm building it in
**Godot 4 with C#**, and I set a handful of rules at the very start that I don't break,
because they're what will make multiplayer, replays and a learning AI possible later without a rewrite:

![Diagram: Godot, the computer players and the tests all send commands into the rules library, which sends back events and replays](media/01-prototype/architecture.png)
*Commands in, events out. Godot never changes the game directly.*

- **All the game rules live in their own C# library with no Godot in it.** Godot only draws the game,
  plays sound and takes input.
- **Every player action is a command.** Moving an army or declaring war is a message the rules check
  and apply. For multiplayer, the same commands will eventually travel over the network.
- **Every change produces a typed event** ("unit moved", "battle resolved"). Godot animates from
  events, and the same log powers replays and debugging.
- **The simulation is exactly repeatable.** The rules use integer maths only and one seeded random
  generator, so the same seed and the same commands always give the same game, on any machine. Every
  turn is fingerprinted, and a replay that drifts by one bit fails loudly.
- **Each player sees only their own view.** Fog of war is built into the rules rather than the
  rendering, so the computer opponents can't cheat either.

## The prototype: one question

A 4X is a huge project, so I started with the smallest thing that could tell me whether the idea works.
The prototype had to answer one question:

> **Is tactical combat on this terrain fun?**

That meant the map, terrain, units, armies, combat, two players taking turns on one screen, and a
basic computer opponent. No cities, economy or diplomacy. I wrote down what success would look like
before building anything:

- Do players deliberately use height, cliffs, fords and bridges?
- Can a smaller, well-placed force beat a larger, careless one?
- Do three-unit armies feel better than moving single units?
- Can you read the battlefield at a glance?
- Does a battle last a satisfying number of turns?
- Is breaking an enemy's formation a real goal?

I built it in nine milestones in the last days of October 2026, each one ending in something I could run
and see.

1. **Setup:** the solution, the rules library, tests, and a Godot project that talks to it.
2. **The spherical grid**, with tests proving there are exactly 12 pentagons and every neighbour link
   works both ways. A vertex shader redraws the planet around wherever the camera is looking, so up
   close it's a true flat map, with no curvature.
3. **Terrain:** heights, cliffs, sea cliffs, small and grand rivers, fords, bridges and waterfalls,
   plus a little in-game painter for making test maps.
4. **Units and movement**, with pathfinding that respects all of the above, and a preview of the path
   before you commit.
5. **Armies:** marching in a column through a one-tile pass and redeploying on the far side.
6. **Combat**, with a forecast shown before you attack. A test runs 2,000 generated fights and checks
   that every result lands inside the forecast.
7. **Hotseat turns and fog of war**, with a curtain between players and a report of what happened
   while you were away. A whole scripted skirmish replays to an identical fingerprint.
8. **A basic computer opponent** that plays only through commands and only sees what its player sees.
9. **Playtesting and tuning.**

![The first terrain on 26 October: grey highland tiles with dark cliff edges, a small river and a grand river](media/01-prototype/2026-10-26-first-terrain.png)
*Terrain on day one: heights, cliffs (the dark bands), a small river running off the highland and a
grand river along the coast.*

![The map painter, listing problems such as a river flowing uphill](media/01-prototype/2026-10-26-map-painter.png)
*The in-game map painter. It checks the map as you paint and lists the problems, like a river that
flows uphill.*

![The first unit move: a path drawn along the valley with the turn stops marked](media/01-prototype/2026-10-26-first-unit-path.png)
*The first unit to move: the path is shown before you commit, with where each turn ends.*

![A standing order: an army's route drawn around the ridge, 16 turns to go](media/01-prototype/2026-10-27-standing-orders.png)
*Long marches are kept as standing orders and carried on each turn. This army has 16 turns to go.*

![The hotseat curtain: Player 1's turn, pass the screen, everyone else look away](media/01-prototype/2026-10-27-hotseat-curtain.png)
*Hotseat with fog of war: a curtain falls between turns so you can't see your opponent's units.*

![The map under fog of war, with a note: since your last turn, your archers were hit](media/01-prototype/2026-10-27-since-your-last-turn.png)
*When the curtain lifts, a short report tells you what happened while you were away.*

<video controls muted playsinline preload="metadata" poster="media/01-prototype/pass-battle-start.png" style="width:100%;height:auto">
  <source src="media/01-prototype/prototype-pass-battle.mp4" type="video/mp4">
</video>

*The prototype's "pass battle", computer against computer, recorded from the prototype's final code
(29 October 2026). Red holds the pass with five units; blue comes at it with seven. Red wins after 21
rounds, with 71% of its attacks made from high ground.*

The milestone test for combat was exactly the fantasy I was chasing: **three infantry on the hills at
the end of a pass against five careless attackers.** The defenders win under every random seed. Move
the same fight onto flat ground and the five win in three rounds. The terrain was doing its job.

![The game-over summary: Player 2 wins after 21 rounds, 71% of attacks from high ground](media/01-prototype/pass-battle-result.png)
*The end of that battle. The summary counts how each side fought: blue made 0% of its attacks from
high ground, red 71%.*

## What playtesting showed

I played against the computer and watched it play itself over dozens of games, using two tools I
added for this: a report that turns saved games into statistics, and an "arena" that runs batches of
computer-only games to check whether a change to the numbers helps.

**The terrain works.** In my first game I never once attacked uphill and fought where I could flank,
winning in 11 rounds. The computer, though, could be **teased off its high ground** and beaten on the
flat, because it judges each attack on its own merits rather than the value of the position as a whole.
That's a job for a smarter, planning AI later, and I've kept it on the to do list.

**Moving armies felt clunky at first**, so most of the playtest sessions went into reworking the
controls:

- Swapping two units used to take three moves through a spare tile. Now it's one command.
- A march across a ford used to cost the whole army its turn. Now each unit pays only for its own
  steps.
- Choosing a formation became "formation first, then positions": pick the shape, see it at the
  destination however many turns away, then cycle who stands where.
- Facing became **drag to face**: press on the destination, drag towards where the army should look,
  and release.

![Close-up: see-through markers showing where each unit of an army will stand in its formation](media/01-prototype/2026-10-27-formation-positions.png)
*See-through markers show where each unit will stand when the march ends.*

![Close-up: a wedge previewed at the destination with the message "no room to form a wedge facing that way"](media/01-prototype/2026-10-27-drag-to-face.png)
*Drag to face, with the preview saying when there's no room for the shape you asked for.*

**The arena found things I'd never have felt in a handful of games:**

- **Rivers gave defenders almost nothing.** A careless charger crossing the river beat the computer
  defending it six times out of six.
- **Archers dominated**, making about two-thirds of all attacks while being a third of the units,
  because they take no damage back.
- **The damage roll was too narrow** (±5%). In one scenario, seven of ten seeds produced the same game.

I didn't fix all of these in the prototype. I wrote them down and carried them into the next phase,
where the river and the randomness got fixed (more on that in part 2).

## Cleaning up before building on top

Before moving on I did a code health review of the whole prototype. Nothing had broken the rules
above, but I split up the files that had grown too big, merged duplicated helpers, and built the
**snapshot player views and the single "game host" doorway** that make online play possible without
a rebuild. To prove it, every computer-only game now also runs through a loopback that turns
everything into JSON text and back, the way it would over a network, and gives identical
fingerprints. A headless **smoke test** plays every scenario through the real game in about 15 seconds
and fails on any error.

## What I took from it

- **Write the question down first.** Having six concrete success questions stopped me from building
  "a bit of everything".
- **Statistics beat impressions** for balance, but they can't tell you whether the controls feel good.
  You need both.
- **The foundations were worth it.** Replays that must match bit for bit caught bugs I'd never have
  found by playing.

The answer to the prototype's question was **yes**: fighting over this terrain is fun, with armies
that read clearly and a smaller force that can hold a pass. So the next question was much bigger: can
the whole loop work, from founding a city to the end of an age? That's part 2.
