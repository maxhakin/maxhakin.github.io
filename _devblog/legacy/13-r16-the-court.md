---
title: "Alpha - Stage 2.7: The court and heirs from the family"
slug: legacy-devlog-r-16-the-court
date: 2026-12-16
author: Max Hakin
series: "Legacy dev blog"
series_part: 13
summary: "Civilisations now have people: a named ruler from a ruling house, a court that grows with the ages, and heirs who are new descendants arriving with a court of their own."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, procedural-generation, devlog]
cover_image: media/03-alpha-plan/heir-choice-mockup.png
cover_alt: "Mockup of Legacy's heir choice: three descendants of Isolde II, each with a leaning, education, characteristics and a court of five officials."
---

# Alpha - Stage 2.7: The court and heirs from the family

Up to now, Legacy's civilisations have been run by nobody in particular. At the end of an age you
chose between three nameless heirs. This step, R-16, gives every civilisation **people**. Finished on
8 December 2026.

## A ruling house

Each civilisation starts the game with a **ruler** from its own **house**. The ruler has a name, an
education, two characteristics and a line of background, and the ruler's characteristics act on the
whole civilisation while they rule.

Around the ruler is a **court** of officials that grows with the ages:

| Age | Officials | Ruler | Family | Courtiers |
| --- | --- | --- | --- | --- |
| Founding | 1 | 1 | – | – |
| Kingdoms | 2 | 1 | 1 | – |
| Engines | 4 | 1 | 2 | 1 |
| The Last Age | 6 | 1 | 3 | 2 |

Everything about them is generated, and seeded like the rest of the game:

- **Names:** given names stay different within a court. A ruler named like an earlier one of the house
  takes a regnal number ("Isolde II").
- **Relations** are neutral words (child, sibling, cousin, grandchild), because the names don't carry a
  sex.
- **Educations:** one of eight, each matching a post that comes in the next step. Within a court they're
  all different where possible. Engineering and covert educations only appear from the Engines age.
- **Backgrounds** are a line naming one of your own cities, or "the old camp" before you have one.

## Heirs are descendants

At the end of an age, the ruler and the whole court step down together. The heirs on offer are **three
new descendants** of the house (a child, grandchild or great-grandchild of a past ruler), because the
game plays through centuries. Each heir arrives **with the next age's court already attached**, so
choosing an heir means choosing the people you'll govern with for the whole next age.

![Mockup of the heir choice: Edda, Rhodri and Elowen, each with a leaning, education, characteristics and a court of five](media/03-alpha-plan/heir-choice-mockup.png)
*The heir choice as mocked up. The built game uses neutral relations ("grandchild of Isolde II") and
shows the courts in the age-end screen. Its own screen comes in a later step.*

A **revolution**, or going on with penalties after a dark age, gives you no choice: a descendant is
imposed, with their court. One detail I settled: an imposed ruler gives no +10 pull towards their
leaning, because the revolution's own jump already moves you.

## Keeping old games the same

I wanted the rulers to change as little as possible except their effects. So the first rulers are drawn
from the **scenario's own random stream**, the one tribal histories use, not the game's main generator.
That means the first age plays out the same as before, except for what the rulers' characteristics do.
The prototype's battle scenarios have no court at all, so they're untouched.

That made it possible to measure the rulers' effect cleanly. Over the same 10 seeds, before and after:

| First age | Before | With rulers |
| --- | --- | --- |
| Age points per civilisation | 98 | 100 |
| Best | 109 | 111 |
| Golden ages | 12 of 30 | 15 of 30 |

A small push upwards, and nothing broken by it.

## The computer

When the computer weighs its heirs, it now counts the whole court: each official whose education fits
what it needs is worth more. That means military officials while it's at war, and administrators once
it has three cities or more.

## Checking it

- **Tests** for court sizes by age, educations, regnal numbers, the first rulers, what you and others
  can see (others see your ruler and how many officials you have, not the court in full), heirs with
  their courts, imposed rulers, and that it all replays and survives a save. All 1,704 tests pass.
- **10 two-age computer games:** no refused commands, every replay exact.

## Next: posts

For now, the officials just exist. Next, they get jobs.
