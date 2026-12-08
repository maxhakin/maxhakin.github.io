---
title: "Alpha - Stage 1.6: The chronicle"
slug: legacy-devlog-r-06-chronicle
date: 2026-12-09
author: Max Hakin
series: "Legacy dev blog"
series_part: 6
summary: "A closer look at Legacy's chronicle: every civilisation now keeps a record of its great deeds and its losses, from great sieges withstood to armies destroyed, with cards, a history screen and a history for every unit."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, ui-design, mockups, devlog]
cover_image: media/04-alpha-stage-1/chronicle-deed-card.png
cover_alt: "A great deed card in the game: Eastholm taken, with a castle picture and a Look at Eastholm button."
---

# Alpha - Stage 1.6: The chronicle

[Alpha Stage 1](legacy-devlog-alpha-stage-1) gave the chronicle a few paragraphs. This post takes a
closer look at how it works and the decisions behind it. I built it on 5 December 2026.

## Why a chronicle

One of the pillars of Legacy is **history made by the players**. Not a scripted story, but the things
that actually happened in your game: the city that held out, the army that was wiped out at a ford,
the war you won. The vertical slice already noticed some of these (a city could become a legendary
candidate through its deeds), but nothing kept them. Once a moment passed, it was gone.

Now each civilisation keeps a **chronicle** of its great deeds and its losses, each with the round,
the age, the place and who was involved.

## Where it lives

The first decision was where the chronicle should live. The lighter option was to build it in the
screen's code from the events the player sees. But then it would be lost when you load a game, and
nothing else in the game could read it.

So it lives in the **rules**, like everything else that matters. Each player's chronicle is part of
the game state: saved, replayed and checked with the rest. It's filled from a **data table** that says
which event makes which entry, how important it is, whether others may see it, and how many an age it
may write. That's the same pattern as the identity shifts, and it means adding a new kind of entry is
a line of data, not new code.

That choice is already paying off. In stage 2, great deeds give **culture**, and the culture rules
simply read the chronicle.

**Privacy** follows the game's fog of war. You see your own chronicle in full. Of your rivals', you see
only the public deeds (legendaries crowned, wars won, how they ended the age), and a place only if
you've explored it.

## What counts as a great deed

Some entries are simple: a city founded, taken or lost, a legendary crowned, a tradition earned.
Others needed a definition.

- **A great siege withstood.** My first rule was attacks on a city over a few rounds, but one unit
  poking at a city isn't a siege. So a siege is **at least 3 units of one enemy at war around the city
  centre for 3 rounds or more**, without the city falling. The deed is written once the city has been
  free of them for 2 rounds.
- **A war won.** Each war keeps a tally: 5 for a city taken, 2 for an improvement seized and 1 for an
  enemy unit destroyed. At peace, the side more than 3 ahead has won. Within 3, it ended even. Wars
  with barbarians don't count.
- **An army destroyed** is a loss only when its units fell in a fight. Disbanding an army yourself
  isn't a defeat.

Every row has a cap per age, so a long war can't flood the chronicle.

## Mockup first

As with every new screen, it started as a mockup: a deed's card, a loss's card, the history screen and
an army's own history.

![Mockup of a great deed card: Harrowgate held, a great siege withstood, with Look at Harrowgate and Close buttons](media/06-r06-chronicle/2026-12-05-deed-card-mockup.png)
*The deed card mockup, 5 December. The names and numbers are sample content.*

I liked it, but I already know I'll want to completely redesign these screens later. So the question
was whether to spend time now getting them exactly right, or to build the basics. I built the basics.
The look lives only in the screen code and the words in their own tested layer, so a redesign later
replaces those without touching the rules. What mattered now was that each entry records enough
(round, age, place, who, what kind) for a better screen to show more later.

## The cards

A great moment pops a **card**, and a loss gets its own card in ash and ember. Smaller moments go to the
banner at the top of the screen, as before.

![A great deed card in the game: Eastholm taken](media/04-alpha-stage-1/chronicle-deed-card.png)
*A great deed's card. "Look at Eastholm" takes the camera there.*

![A loss card in ember red and grey](media/04-alpha-stage-1/chronicle-loss-card.png)
*A loss's card, greyed and struck through in ember.*

One thing changed while building. The plan was for a card to pop when the command that caused it was
made. But a loss usually happens in someone else's turn, and in hotseat that's while another player
has the screen. So now an entry pops when **its owner next has the screen**. When you take over after a
rival's turn, you see "Eastholm lost" then, not them.

To keep cards from getting tedious, only one shows at a time ("+2 more" counts the rest), and a
setting lets you choose all cards, losses only or banners only.

## The history screen and unit histories

The chronicle has its own screen, a new wedge on the dial (or J). It lists everything by age, newest
first, with filters for deeds, losses, legendaries, war, cities, armies and ages, and a toggle for your
rivals' public deeds.

![The chronicle history screen with filters and entries](media/04-alpha-stage-1/chronicle-history.png)
*The history screen.*

Units and armies keep their own short history too: their fights, kills, captures and promotions. The
counts are kept whole and the latest 12 lines are listed. It's shown from the History wedge of a
unit's menu, which had been a greyed-out placeholder since the slice.

![A unit's history panel beside its radial menu](media/04-alpha-stage-1/chronicle-unit-history.png)
*A unit's history, opened from its menu.*

## Checking it

- **Every table row** has a test that it writes its entry on its event and only then, and stops at its
  cap. Another test plays a game through the online-ready host and checks that rivals' private entries
  never reach a player. All 1,485 tests pass.
- **A played game:** the smoke test plays a hotseat game where each side takes the other's city, and
  checks the deed card, the loss card, the history screen and its filters, and a unit's history.
- **20 computer games** to the end of the age: no refused commands, every replay matched, and the
  slowest computer turn took 63 ms.

Because the chronicle is part of the checked game state, games saved before this step no longer
replay. That's a price I'll keep paying while the game is in development, and it's why the save
format is versioned.

## Built out of order

The chronicle was meant to come after the second age (R-01), so that entries could carry their age.
But the second age had to wait for the vertical slice's sign-off, and the chronicle didn't really
depend on it. So I built it first, with each entry recording the age as the slice already tracked it.
When the second age landed, the chronicle carried on across ages without any change.
