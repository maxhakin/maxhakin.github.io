---
title: "Alpha - Stage 2.6: Revolutions bring governments"
slug: legacy-devlog-r-15-revolutions
date: 2026-12-27
author: Max Hakin
series: "Legacy dev blog"
series_part: 12
summary: "A short step that ties revolutions to the new governments: a revolution you choose lets you take a government in your new quadrant, a forced one imposes it, and your cards are chosen again afterwards."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, devlog]
cover_image: media/12-r15-revolutions/transition-before-r15.png
cover_alt: "Legacy's age-end screen: the first age has ended in a dark age, with the choice to accept a revolution or go on with lasting penalties."
---

# Alpha - Stage 2.6: Revolutions bring governments

A short one. This step, R-15, connects the end of an age to the governments from
[the last step](legacy-devlog-r-14-governments). Finished on 8 December 2026.

## How an age ends

When an age ends, each civilisation chooses how it goes on, depending on how its age went:

- **Choose an heir.** The usual path, which keeps the government.
- **A voluntary revolution**, after a golden age. You jump 30 points along one axis, towards a pole you
  choose.
- **A forced revolution**, after a dark age. You're thrown 30 points away from your strongest pole.
- **Going on with penalties**, the dark age's other option.

![The age-end screen after a dark age: accept the revolution, or go on with lasting penalties under a new ruler](media/12-r15-revolutions/transition-before-r15.png)
*The age-end screen before this step, in a short test game where no government tier had opened yet.
The revolution now also names the government it brings.*

## What changed

A revolution moves you, often into a new quadrant, so it should change your government too.

- **A voluntary revolution names its government.** The screen offers one choice for each pole and
  each government you could take there: any government of a tier that has already opened, in the
  quadrant the jump lands you in. That includes one you missed at the time. It's free, and you hold it
  from then on. You can also keep the government you have.
- **A forced revolution imposes one:** the latest opened government in the quadrant you land in, or
  Chiefdom if no government tier has opened yet.
- **An heir, or going on with penalties, keeps your government.**

Whatever happens, **your cards** that still fit the new government's slots are kept, and the rest are
chosen with a **free swap** in your first turn of the new age. After a revolution changes a human
player's government, the government screen opens on their turn so they can do it straight away.

Like every choice at the end of an age, the new government stays private until everyone has chosen.

## The computer

The computer now adds the best government it could take to what a revolution is worth to it. In 10
two-age games there were **5 revolutions**, all voluntary, at the second age's end. Three brought a new
government: Temple state once, and City league twice (one of those back to a government it had held
before). The other two kept Feudal monarchy. There were no forced revolutions: the three civilisations
with dark ages all chose to go on with penalties instead.

## Checking it

- **Tests** for what a voluntary revolution offers (including a tier that hasn't opened), what it takes,
  what a forced one imposes, governments kept by heirs, cards kept and chosen afterwards, and that it
  all replays. All 1,685 tests pass.
- **10 two-age computer games:** no refused commands, every replay exact.

## Next: people

That completes the identity half of stage 2. Next comes the other half: the **people** who rule.
