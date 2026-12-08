---
title: "Alpha - Stage 2.8: Posts, and losing the people in them"
slug: legacy-devlog-r-17-posts
date: 2026-12-17
author: Max Hakin
series: "Legacy dev blog"
series_part: 14
summary: "Officials now take posts: generals with armies, administrators and scientists in cities. Posts pull your identity, and when an enemy destroys one, its official may escape or be taken captive."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, game-design, ai, performance, devlog]
cover_image: media/03-alpha-plan/court-pane-mockup.png
cover_alt: "Mockup of Legacy's court pane: officials in post as administrator, general and philosopher, one idle after escaping, and a captive held."
---

# Alpha - Stage 2.8: Posts, and losing the people in them

[Last step](legacy-devlog-r-16-the-court) gave each civilisation a court. This step, R-17, gives the
court something to do. Finished on 8 December 2026.

## Posts

An official holds one **post** at a time, or is idle. This step builds the first three:

| Post | Where | Effect | Educated for it | Pulls you |
| --- | --- | --- | --- | --- |
| **General** | an army, or a fighting unit on its own | its units +10% attacking and defending | +15% | nationalist |
| **Administrator** | one of your cities | +10% production, +1 contentment | +15%, +2 | conservative |
| **Scientist** | a city with a scholars' quarter | +20% knowledge | +30% | liberal |

**Anyone can fill any post.** An official whose education matches works 50% better, but education never
locks you out. I kept the effects modest on purpose: a post should matter without one official deciding
a war or a city.

Philosophers, envoys, engineers and spies come in later steps, as more posts in the same system.

![Mockup of the court pane: Isolde II as administrator, Aldric as general, Nessa as philosopher, Orrin idle after escaping, and a captive](media/03-alpha-plan/court-pane-mockup.png)
*The court pane as mocked up. This step builds the rules behind it: posts, transit, escapes and
captives. The pane itself comes in a later step; for now, posts show in the city panel, on the map and
on a selected army.*

## Moving people around

- **An official's first post of an age takes effect at once**, so a new court isn't held back.
- **Moving them** to another post is free, but they spend **2 rounds in transit**, with no effect.
- **Posts pull your identity:** each official in post moves you 1 towards their post's pole every 5
  rounds, up to 10 per kind of post per age. A general pushes you nationalist, a scientist liberal. Who
  you put where shapes who you become.

## Losing them

The interesting part is what happens when things go wrong. If an enemy destroys an official's post (a
general's army wiped out, or the city taken), the official **escapes** 2 times in 3 and comes back idle
after 5 rounds. The other time, they're **captured**.

- **The ruler always escapes.**
- **Captives can't be used by their captor.** They're held until the captor **releases** them (they're
  home 2 rounds later), or the age ends. Later, trading them back will be part of diplomacy.
- **Only civilisations take captives.** Officials lost to barbarians or city-states always escape.

One detail needed care: armies in Legacy break up when they're badly hurt, usually
before their last unit falls. So a general would almost never actually be lost. Now **a general stays
with the last unit of their army**, and is lost with it. That keeps a general's loss meaningful.

## Not tedious

A court of six officials, each needing a post after every escape, could become a chore. So the game
**suggests** a post for each idle official: their own education's post first, ranked sensibly (a general
goes to an army at the front, an administrator to your largest city, a scientist to the city with the
most scholars).

The computer uses the same suggestions. It also moves its general to the front when a war starts, and
releases a captive once it's at peace with their civilisation.

## What the games showed

In 10 two-age computer games:

- **81 of 90** officials were in post when each age ended, and **200 posts** were given.
- **82 officials escaped, 8 were captured and 6 released.** Most losses are escapes, as designed.
- Cities sacked rose from 58 to 101 compared with the last step's games.
- **Covenant**, the quadrant that never turned up in the R-10 games, now appears: 5 of 30 civilisations
  were in it at the end of the first age.

## A speed warning

The release-scale benchmark plays a whole four-age game: 250 rounds, 11,542 commands. Everything was
within budget except one number that came close. **Loading a finished game took 1.94 seconds, against a
budget of 2.** Its last snapshot happened to fall 464 commands before the end, twice as far back as in
stage 1, so loading had more to replay. It's on my list of things found but not yet fixed.

## Checking it

- **Tests** for each post's effect (and that it applies only to its own city or army), transit, every
  refusal, the pulls and their cap, escapes and captures over 30 seeds (both outcomes, more escapes, the
  ruler never captured), captives released, generals staying with their last unit, suggestions, and
  replays. All 1,735 tests pass.
- **10 two-age computer games:** no refused commands, every replay exact.

## Next: the philosopher

Next comes the philosopher: an official in a forum who can recover a civic you missed, which is where
culture, civics and the court finally meet.
