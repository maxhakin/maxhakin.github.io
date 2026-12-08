---
title: "Alpha - Stage 2.3: Civic tiers and picks"
slug: legacy-devlog-r-12-civic-tiers
date: 2026-12-12
author: Max Hakin
series: "Legacy dev blog"
series_part: 9
summary: "Civics now come in eight tiers across the four ages. When a tier opens, everyone picks one straight away: your own quadrant's free, a neighbour's for culture, the diagonal one closed. Plus a computer settler that tried to found the same city 28 times."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, ai, devlog]
cover_image: media/09-r12-civic-tiers/civic-pick.png
cover_alt: "The civic pick screen in Legacy: Founding, first tier, with four civics side by side, one free, two for 40 culture and one closed."
---

# Alpha - Stage 2.3: Civic tiers and picks

[Two steps ago](legacy-devlog-r-10-two-axes) identity moved to two axes and four quadrants.
[Last step](legacy-devlog-r-11-culture) gave it a currency. This step, R-12, is what both were built
for: choosing civics. Finished on 7 December 2026.

## How civics used to work

In the vertical slice, civics unlocked **by themselves**: go far enough along an axis and you got one.
That meant identity decided everything and you never actually made a choice. You just found out
what you'd unlocked.

## Tiers that open with time

Now civics come in **eight tiers**, two per age. Each tier holds four civics, one for each quadrant.

| Tier | Age | Opens | Price of a neighbour's civic |
| --- | --- | --- | --- |
| 1 | Founding | round 15 | 40 culture |
| 2 | Founding | round 40 | 60 |
| 3 | Kingdoms | the age's first round | 80 |
| 4 | Kingdoms | 25 rounds in | 100 |
| 5–8 | Engines, the Last Age | the same pattern | 130 to 220 |

When a tier opens, **every civilisation picks one of its four civics at the start of its next turn**,
before it does anything else:

- your **own quadrant's** civic is **free**,
- a **neighbouring** quadrant's costs **culture**,
- the **diagonal** quadrant's is **closed** to you.

The other three are missed. A philosopher will be able to recover them later, at a price.

![The civic pick screen: Founding, first tier, four civics, Envoys free, two for 40 culture and Marcher lords closed](media/09-r12-civic-tiers/civic-pick.png)
*The pick in the game. This civilisation is in the Commonwealth, so Envoys is free, Warrior code and
Ancestral rites cost 40 culture it doesn't have yet, and Marcher lords is closed.*

This is where identity and choice meet. Where you stand decides what's free, culture buys a step
sideways, and time keeps bringing new choices. A civic you've taken **stays yours** even if you
later drift into another quadrant.

A few details I settled while building:

- **The price is set when you pick, not when the tier opened.** If your position crosses into another
  quadrant before your turn comes, the prices move with you.
- **You can't put the pick off.** Until you've chosen, your other orders are refused. The free civic is
  always affordable, so the choice never blocks the game.
- **If two tiers are waiting**, you pick them in the order they opened.
- **Each civic taken gives 3 culture points** towards the age's score, however you got it.

## Thirty-two civics

The slice's twelve civics are replaced by the full set of **32** from the design. Founding's eight are
complete, with their effects. Some needed new kinds of effect, such as a combat bonus that only
applies **outside your own land** (raiders), or a yield for each trade deal you have running.

The later tiers' civics use their real effects wherever the rules already have that kind of effect. The
rest are in the data and say "(to come)" until the later ages get their content. Each civic also names
the **policy card** it gives, ready for the next steps.

## Changes from the mockup

The pick screen is round 1 of the civics mockups. Two changes came while building it: your culture is
a line on the screen rather than in the top bar, and each quadrant is **named in words**, not only
shown by colour. One of my rules is that nothing in the game is shown through colour alone.

![Mockup: a tier opens, and you pick one of four civics, one free, two for 60 culture, one closed](media/03-alpha-plan/civics-tier-pick-mockup.png)
*The mockup it was built from.*

## The computer, and what culture is worth

The computer picks straight away. It takes the free civic unless a neighbour's is worth more to it than
the culture it costs, judging effects the same way it judges an heir's characteristics.

Last time I worried the prices were too low, since every civilisation has far more culture banked than
a civic costs. It turned out the price barely matters to the computer. What decides how often it buys
is **how much it values culture**. Valued highly, it bought no neighbours' civics at all in the first
age. Valued lower, it buys about one in most second ages. I've left the prices as designed for now.
Governments and card swaps also spend culture, so I'll judge the prices once those exist, and again
when I play.

In 10 two-age games, the first age's picks were 58 free and 2 bought. In the second age, it was 36
free and 22 bought. And all four quadrants now appear in the picks, Covenant included.

## The settler that wouldn't give up

The most useful find came from the big **release-scale** test games, which play all four ages on a
full-size planet. In one of them, a computer settler asked to found a city **every round from round
54 to 81**, and was refused 28 times: "Too close to another city".

The city in the way was hidden in the fog, so the computer couldn't see why it was being refused, and
nothing told it. The flaw had always been there. This step's changes just led that game to it.

I asked for two fixes:

1. **The computer is now told when a command is refused**, and never tries to found a city on that tile
   again.
2. **Every player can see which tiles are valid city sites**, even when the city that blocks a tile is
   still hidden. Your settler's preview, the screen and the computer all agree with the rules, without
   giving away where the hidden city is.

There have been no refused foundings since.

## Checking it

- **Tests:** tiers open on schedule through a full four-age game, and never in an age that's already
  over. Prices, refusals, waiting picks in order, culture points, and effects that stay after you leave
  a quadrant. All 1,642 tests pass.
- **10 two-age games** and **2 four-age release-scale games:** no refused commands, every replay exact.
- **The smoke test** plays a human pick: the screen appears, End turn is refused, and Take on the free
  civic takes it.

## Next: the civics map

Next is the screen I spent sixteen mockup rounds on in stage 1: the civics map, your whole history
drawn as one curve through time.
