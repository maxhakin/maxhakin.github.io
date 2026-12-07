---
title: "Alpha Stage 1: And the game goes on"
slug: legacy-devlog-alpha-stage-1
date: 2026-12-07
author: Max Hakin
series: "Legacy dev blog"
series_part: 4
summary: "Stage 1 of Legacy's road to alpha is complete: the game now carries on into a second age, long games load in under a second, the designs for identity and officials are settled (one screen took sixteen mockup rounds), and the chronicle is in."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, performance, ui-design, mockups, devlog]
cover_image: media/04-alpha-stage-1/second-age-begins.png
cover_alt: "Legacy's world map with a banner reading The second age begins, several civilisations' cities spread across a continent."
---

# Alpha Stage 1: And the game goes on

In [part 3](legacy-devlog-03-alpha-plan) I laid out my plan for getting Legacy to alpha, in
stages. The first, **"Groundwork"**, is done. I planned it on 5 December 2026 and signed it
off on 7 December.

![The road to alpha, with stage 1 marked done and stage 2 next](media/04-alpha-stage-1/roadmap-stage-1-done.png)
*One stage down, seven to go.*

Stage 1 was about making the ground solid before piling the rest of the alpha on top of it: get
the game past one age, make long games fast to load, settle the designs that reshape existing
systems, and build the features that didn't need to wait.

## The game goes on

Until now, the end of the first age was the end of the game. Now **the world moves into a second
age** and play carries on. Later ages last 40 to 60 rounds from their start, legends crowned in one
age stay crowned, and everything per-age starts again: age points, targets, the countdown and the
race for legendary status. The winner is whoever has the most points **over every age**.

<video controls muted playsinline preload="metadata" poster="media/04-alpha-stage-1/second-age-begins.png" style="width:100%;height:auto">
  <source src="media/04-alpha-stage-1/two-ages-timelapse.mp4" type="video/mp4">
</video>

*Two whole ages in under 80 seconds: three computer civilisations, 139 rounds. Watch for "The age has
ended" around round 84, then "The second age begins".*

![A banner reading The second age begins over the world map](media/04-alpha-stage-1/second-age-begins.png)
*The moment the game used to end.*

![The end screen after two ages: Northreach wins, with each civilisation's points over every age](media/04-alpha-stage-1/two-ages-end-screen.png)
*The end screen now counts every age: "194 age points (102 before the second age)".*

## Long games that load in under a second

This one is invisible to a player, but without it the full game couldn't work.

Legacy saves a game as its starting setup plus **every command anyone ever gave**. Loading means
replaying them all, which guarantees the game you load is exactly the game you saved. That was fine
for one age. But a full game will be four ages and over 10,000 commands, and replaying a
game that size took **36 seconds** (88 on a busy machine).

So the save now also keeps a **snapshot** of the whole game every 10 rounds. Loading starts from the
latest snapshot and replays only the commands after it. Each snapshot is checked against the game's
fingerprint, and if one is damaged or doesn't match, it's skipped and the whole record replays as
before, so nothing is ever loaded wrong. I wrote tests that change every single field of the game
state one at a time and check each survives a snapshot.

| | Before | After |
| --- | --- | --- |
| A two-age game (139 rounds), loaded in the game | 3.7–5.2 s | **0.68 s** |
| A full-sized game (four ages, 256 rounds, 10,710 commands), the rules' part | 36 s | **0.92 s** |

I also set the speed budgets the whole game has to meet, and every later stage will re-check
them: a computer turn under 1 second, a whole round under 1 second typically and 3 at worst, and
loading a full game under 2 seconds for the rules and 5 in the game.

## Settling the designs

Three design gates settled the rules and numbers before any of it gets built:

- **The game's shape:** four ages, about 225 rounds, the standard planet with six civilisations,
  the asteroid and its four survival routes, and what's in and out of the alpha.
- **Identity, civics and government:** how a civilisation's identity will work from stage 2 on,
  with two identity axes and four quadrants in place of the slice's three axes, along with civic
  tiers, culture, governments, policy cards and revolutions. The design has 32 civics, 12 governments
  and a policy card for every civic. The two axes will get a post of their own.
- **Officials:** the court, posts, heirs, marriages, captives and great people.

### Sixteen rounds on one screen

Every new screen starts as a mockup. I use Claude as a tool to turn my ideas into quick interactive
mockups, iterate on them round by round, and keep a log of every round: what it looked like, what I
changed and why. The civics map took **sixteen rounds in one day**, and it's the best example of why
I work this way.

**Round 1** was a sensible quadrant chart with my position and my rivals', beside a table of the
eight tiers.

![Mockup round 1: a 2D quadrant chart with the civilisations' positions, beside a table of eight tiers](media/04-alpha-stage-1/civics-mockup-round-01.png)
*Round 1: correct, readable, and not what I wanted.*

Looking at it, I knew what I actually wanted: a graph with a third axis of time. The identity
axes would run across the floor, with time running through them, and a point for my position every turn, so the
history looks like **a 3D curve you can scroll through**, with each unlock shown on it.

![Mockup round 2: the curve rising through a 3D box with time going up](media/04-alpha-stage-1/civics-mockup-round-02.png)
*Round 2: the curve exists, but time runs upwards and the graph is boxed in by the panels.*

Next I turned time to run horizontally, towards the viewer at about 45°, with the unlock cards
standing on the graph and the graph filling most of the screen. Then I flipped it to run left to
right, and gave the example a history that passes through all four quadrants, so I could see what
crossing between them looks like.

![Mockup round 3: time running towards the viewer, the curve passing through quadrant frames](media/04-alpha-stage-1/civics-mockup-round-03.png)
*Round 3: time now runs towards you, with the curve moving through each round's quadrant frame.*

The middle rounds were about **making it read as 3D**: a shadow of the curve on the floor, turning
the view so the axes face the camera more, a centre line along time, removing a dot per turn so the
curve is one smooth line, and squeezing the scale so the same moves swing further across the frame.

![Mockup round 9: the curve with a shadow on the floor and a centre line through time](media/04-alpha-stage-1/civics-mockup-round-09.png)
*Round 9: the floor shadow and the centre line are in. The per-turn dots go in the next round.*

Then came the controls: turning it sideways and tilting it upwards but never below level, a second
shadow on the side wall, and a button to switch the shadows off. Along the way I decided this one
screen should **replace both** the old civics screen and the identity panel. Round 16, with the graph
nudged a little closer to the centre, is the one I'll build in stage 2 (it's the one in
[part 3](legacy-devlog-03-alpha-plan)).

The officials mockups changed the plan in a different way. Seeing the marriage proposal as its own
dialog, I realised I wanted it to sit in the deal screen alongside everything else you can trade. So
marriage became a term of a deal, and that screen will come with diplomacy in stage 4.

## The chronicle

Each civilisation now keeps a record of its great deeds and its losses: cities founded, taken and
lost, wars won and lost, legends crowned, traditions earned, armies destroyed, and **great sieges
withstood**. My rule for a siege is at least three enemy units around a city for three rounds
without it falling; one unit poking at a city isn't a siege.

Great moments pop up as a card, smaller ones as a banner, and a history screen lists everything by
age, filterable, with your rivals' public deeds alongside. Units and armies keep their own history
too. The look is deliberately "the basics for now": the words and visuals are kept apart from the
rules, so I can redesign the screens later without touching the game logic.

![A great deed card: Eastholm taken, with a castle picture and a Look at Eastholm button](media/04-alpha-stage-1/chronicle-deed-card.png)
*A great deed's card.*

![A loss card in ember red and grey](media/04-alpha-stage-1/chronicle-loss-card.png)
*A loss gets the same card in ash and ember.*

![The chronicle history screen with filters for deeds, losses, legendaries, war, cities, armies and ages](media/04-alpha-stage-1/chronicle-history.png)
*The history screen.*

![A unit's history panel beside its radial menu](media/04-alpha-stage-1/chronicle-unit-history.png)
*Every unit and army keeps its own history.*

Stage 1 also made grand rivers worth settling beside, which will get a post of its own.

## The stage check

To close the stage, I ran **20 two-age games** between computer civilisations and checked them
against the budgets:

- **All 20 reached the end** of both ages, with **no refused commands** and **every replay exact**.
- **Speed:** the slowest computer turn took 178 ms (budget 1 s), the slowest round 394 ms (3 s) and
  the median round 50 ms. Loading a finished game took 205 ms on average.
- **A lot happened:** 69 wars, 52 cities taken and 122 legendaries crowned across the 20 games.
- **The second age bites.** Computer-only games of the slice never produced a dark age. In these
  second ages, 20 civilisations went dark. For now the second age simply repeats the first age's
  content, so I'll look at this again when the later ages get their own content in stage 5.

I also checked that everything stage 2's plans rely on exists in the code, and made a few small
clarifications to those plans.

**What I didn't do:** play a full two-age game myself. I've decided to keep building and play one at
the end of stage 2 instead, when the new identity and the court are in, and to ask the slice's open
questions again then. It's a trade-off: I'm taking the risk of building longer before playing, in
exchange for a playtest that tests something new.

## What I took from it

- **Fix the foundations before adding to them.** A save system that took over half a minute to load
  would have shaped every decision after it. Fixing it first, with a fallback that can't load a game
  wrong, was the right order.
- **Settle the design, then mock it, then build.** The design gates meant every rule had one answer
  before any code. The mockups meant the screens did too.

## Next: who rules

Stage 2 is fully specified and starts now. It will bring the two identity axes, culture, civic
tiers, the 3D civics map, governments and policy cards, then the court of officials, their posts, philosophers, envoys,
marriages and great people. At the end of it, I'll play a two-age game with all of it in, and write
the next update, Alpha Stage 2.
