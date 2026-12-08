---
title: "Alpha - Stage 2.5: Governments and policy cards"
slug: legacy-devlog-r-14-governments
date: 2026-12-14
author: Max Hakin
series: "Legacy dev blog"
series_part: 11
summary: "Governments join the civic tiers: pick one at the second tier of each age, fill its slots with policy cards from your civics, and watch for strain if your people drift away from it."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, devlog]
cover_image: media/11-r14-governments/government-screen-mockup.png
cover_alt: "Mockup of Legacy's government screen: Kingship, its slots filled with policy cards, and a warning about strain."
---

# Alpha - Stage 2.5: Governments and policy cards

With civics in place, this step, R-14, adds what they plug into: **governments** and **policy
cards**. Finished on 8 December 2026.

## Governments

Every civilisation starts as a **Chiefdom**, with one military slot and one economic slot.

The second tier of each of the first three ages (tiers 2, 4 and 6) also holds **four governments**,
one per quadrant. Straight after picking that tier's civic, you pick a government the same way:

- your own quadrant's is **free**,
- a neighbouring quadrant's costs **twice the tier's civic price** in culture (120 in the first age),
- the diagonal one is closed.

The government you pick is adopted at once, and you **keep it for good**. You can change back to any
government you've held, but changing costs **5 stability**, which recovers 1 a round.

## Policy cards

Each civic you've taken gives you a **policy card**, and a government gives you **slots** to put them
in: military, economic, diplomatic, and **wildcards** that take any card. Only slotted cards have an
effect.

![Mockup of the government screen: Kingship with Levies in the military slot, Tribute in the wildcard, an empty economic slot and a strain warning](media/11-r14-governments/government-screen-mockup.png)
*The government screen as mocked up in round 1. The game's version follows it, opened with I.*

Changing your cards is **free** in the turn you gain a civic or a government, and at the start of each
new age. Any other time, each card you newly slot costs culture: 5 times the age's number. Moving a card
between slots, or emptying one, is always free.

Slotted cards also **pull your identity**: each moves you 1 towards its pole every 5 turns, up to 10 per
pole per age across all your cards. So your cards aren't only bonuses. They're also a slow way to steer
where your civilisation is heading.

## Strain

Here's what ties it all together. If your position drifts so that your government's quadrant becomes
**diagonal** to where you stand, it starts to **strain** your civilisation: 1 stability a round, up to
10, until you change government or move back. A neighbouring government is fine. Chiefdom never strains.

So a government isn't a choice you make once. It's a commitment that your later actions can pull you
away from.

## Public and private

Everyone can see your government and every government you've held. Your cards are private. When the
game works out what your rivals can do, it counts their government's effects but not their cards,
because you don't know what those are.

## The computer

The computer picks governments as it picks civics: its own quadrant's free, unless a neighbour's is
worth its culture. It fills each slot with the best card it has, and only pays to swap when the gain is
worth more than the culture. If its government goes diagonal, it changes to one it holds that isn't.

In 10 two-age games:

- The governments picked were 20 Bastion, 14 Commonwealth, 8 Covenant and 18 Vanguard, all free.
- There was **one change of government** in all ten games: a civilisation's Kingship went diagonal, and
  after one strained turn it changed back to Chiefdom.
- Cards were set 109 times, and only 4 times did the computer pay culture to do it.

![The civics map at the end of a game, with a government card, Merchant republic, beside a civic card on the curve](media/11-r14-governments/civics-map-government-card.png)
*Governments now get their own card on the civics map, on the left of the curve. Civics stay on the
right.*

## Checking it

- **Tests** for the starting Chiefdom, the government pick waiting after its tier's civic, prices and
  refusals, changing (stability, and keeping the cards that fit), slots and wildcards, free and paid
  swaps, the cards' pull and its cap, and strain building and recovering. All 1,672 tests pass.
- **10 two-age games** and **2 four-age release-scale games:** no refused commands, every replay exact.
  The release-scale games stayed well within the speed budgets: slowest computer turn 167 ms (budget
  1 s), slowest round 513 ms (3 s), loading 1.28 s (2 s).
- **The smoke test** takes a government with its Take button, opens the government screen, chooses a
  card for a slot and sets it.

The screens are built and tested, but I haven't looked them over in the game myself yet.
