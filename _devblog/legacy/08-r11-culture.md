---
title: "Alpha - Stage 2.2: Culture becomes a currency"
slug: legacy-devlog-r-11-culture
date: 2026-12-11
author: Max Hakin
series: "Legacy dev blog"
series_part: 8
summary: "Culture is now Legacy's fifth yield, banked like a currency: from city centres, a new forum quarter, legendaries and great deeds. Nothing spends it yet, and the computer had to be taught that it's worth building forums at all."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, economy, ai, devlog]
cover_image: media/03-alpha-plan/civics-tier-pick-mockup.png
cover_alt: "Mockup of a civic tier opening: four civics, one free, two costing 60 culture, one closed."
---

# Alpha - Stage 2.2: Culture becomes a currency

[The last step](legacy-devlog-r-10-two-axes) rebuilt identity on two axes and four quadrants. This
one, gives it a currency.

## A fifth yield

Cities in Legacy produce food, production, wealth and knowledge. Now there's a fifth: **culture**. Unlike
the others, it isn't spent inside the city. It goes into a **bank** for your whole civilisation, and
it stays there. It carries across ages, a captured city takes none of it with it, and it can never go
below zero.

It comes from four places:

| Source | Culture |
| --- | --- |
| Each city centre | +1 a round |
| Each filled job in a **forum** | +2 a round |
| Each crowned / renowned legendary you hold | +2 / +1 a round |
| A great deed in the chronicle: a great siege withstood, a war won, a legendary crowned | +10, once |

The great deeds come from the chronicle I built in stage 1, so it now does more than keep a record.
Holding out against a siege is worth something beyond keeping the city.

A legendary's culture goes to **whoever holds it**. Take a rival's legendary city and its culture comes
with it. Your bank stays yours, though; you can't steal what someone has already banked.

## The forum

The forum is a new quarter, unlocked by **Writing**. It levels up like the other quarters, and each
level adds housing and more jobs, every one worth +2 culture. It's deliberately a match for the
scholars' quarter in cost and size, so choosing between them is a choice between knowledge and
culture, not a choice between a good quarter and a bad one.

On the map, it's a temple: a plinth, columns and a gabled roof, with a marker of a pediment over three
columns. One of the rules I set myself at the start is that **nothing in the game is shown only
through art or colour**, so culture's yield pip is a different shape (a cross), not just a different
colour.

![Three forums on the map, each marked with a pediment over three columns and "Fo 1", beside the cities Brindle and Ashford](media/08-r11-culture/forums-on-the-map.png)
*Forums built by the computer playing my side, round 70. Each is marked "Fo 1" (a forum, level 1);
the cream temple with the plum roof beside Ashford is one of the buildings.*

There's no "culture focus" for a city. A forum job counts the same as any other job with the same total
yield, and if you want your citizens working the forum, you pin them there. I may change this in the future however, especially If I flesh out culture's purpose and uses like I intend to.

You can see your bank and how much it grows each turn in the yields bar along the top, with a
breakdown of where it comes from. Each city's forecast shows its share. Rivals' banks are private.

![The yields bar's culture chip, 164 +11, with its tooltip listing each city's culture](media/08-r11-culture/culture-in-the-yields-bar.png)
*Culture in the yields bar: 164 banked, +11 a turn. The cities with a working forum give 3, the
others 1.*

![Brindle's city panel: 3 culture a turn, 1 from the city centre and 2 from a pinned forum job](media/08-r11-culture/forum-in-the-city-panel.png)
*Brindle's forecast: the city centre gives 1 culture and the pinned forum job 2.*

## Nothing spends it yet

This step only builds the currency. What it buys comes next:

- **Civics:** when a new tier of civics opens, your own quadrant's civic is free and a neighbouring
  quadrant's costs culture. That's the next step.
- **Governments and policy cards**, a few steps later.
- **Philosophers**, who can recover civics you missed, with the officials.

![Mockup: a tier opens, and you pick one of four civics, one free, two for 60 culture, one closed](media/03-alpha-plan/civics-tier-pick-mockup.png)
*The mockup from part 3 of what culture will pay for: a step sideways into a neighbouring quadrant.*

Culture is only for identity. I decided it won't buy production, legacy or anything else, so it stays
a currency with one clear job... for now.

## Teaching the computer to want culture

I gave the computer a weight for culture, the same as it has for knowledge, and ran the games. It
built **no forums at all**.

The reason was the identity system from the last step. Building a scholars' quarter pushes a
civilisation liberal, and the computer values that pull more than a forum's culture. With the
scholars' quarter always winning, the forum never got a look in, however I set the weight per point
of culture.

The fix was to value a city's **first** culture quarter separately. Now each computer city builds one
forum and then judges any more on their merits. In ten games, they built **15 to 19 forums** a game,
about one a city.

It's a good example of systems pushing on each other in ways you don't see until you run them
together. And it's why each step ends with games between computer players, not just tests.

## What the games showed

I ran **10 two-age games** between computer civilisations. Every game reached the end of both ages,
no command was refused, and every replay matched exactly. All 1,630 tests pass.

The most useful thing these games produced is a measure of how much culture civilisations actually
have:

| | Banked | Income a round |
| --- | --- | --- |
| End of the first age | 124–435 (average 250) | 3–14 (average 8) |
| End of the second age | 390–1,365 (average 749) | 3–29 (average 11) |

The planned prices for the first age's civics are 40 and 60 culture. These numbers say every
civilisation could afford a step sideways long before the age ends, and probably more than one. That's
cheaper than I want. My aim is for a culture-minded civilisation to buy about one neighbouring civic
an age. So I'll tune the prices against these numbers when I build the picks in the next step.

Two other things changed a little. Average age points dropped slightly (96 to 93 in the first age,
with 10 golden ages instead of 13). And **Covenant**, the quadrant nobody reached in
the last step's games, now turns up: one civilisation at the first age's end and two at the second.

## Next: civic tiers

Next comes the step culture was built for. Civics will come in **eight tiers** across the four ages.
When a tier opens, every civilisation picks one of its four civics straight away: its own quadrant's
for free, a neighbour's for culture, and the diagonal one closed.
