---
title: "Legacy: The plan for the alpha"
slug: legacy-devlog-03-alpha-plan
date: 2026-12-07
author: Max Hakin
series: "Legacy dev blog"
series_part: 3
summary: "What I'm planning next for Legacy: an alpha with every core system in and working together, from four ages ending in an asteroid strike to a two-axis identity and a court of officials, to prove the game is fun before I fine-tune each system one by one."
tags: [legacy, gamedev, 4x, strategy, godot, csharp, roadmap, ui-design, mockups, devlog]
cover_image: media/03-alpha-plan/civics-mockup-round-16-final.png
cover_alt: "Mockup of Legacy's planned civics map: a coloured curve running through four quadrant panels in 3D, with unlock cards standing along it."
---

# Legacy: The plan for the alpha

[Part 1](legacy-devlog-01-idea-and-prototype) was the idea and the battle prototype.
[Part 2](legacy-devlog-02-vertical-slice) was the vertical slice: one complete age. This post is about
what comes next.

The goal of this next stretch is an **alpha**: every core system of the game in and working as it
should. They don't need to be perfect or pretty. What I want is for them to be in a coherent state,
where I can prove that they complement one another and that the game is fun. Once I've got there, I
can go back and fine-tune each system one by one, on the way to the full release on Steam.

## What the alpha will be

A civilisation's story from its first city, through every age, to the cataclysm that ends the world,
where the greatest legacy wins. In numbers:

- **Four ages:** *Founding*, *Kingdoms*, *Engines* and *the Last Age*. The names will be my own,
  because the world is earth-like but has no borrowed history.
- **About 225 rounds** in a full game, at most 260.
- **One standard planet** of 4,002 tiles, **six civilisations**, a city-state each, and barbarians.

Each age will bring its own technologies, units and buildings: embarking across the sea and a few
warships within Kingdoms. Other ideas I'm excited to implement are **switchback paths** up cliffs, then **tunnels**, then **lifts**, and
**railways** built by an engineer in Engines. Planning, plotting, and interconnecting all these different technologies and civics will be a hard task.

### The ending: an asteroid

When the Last Age begins, everyone will see an asteroid coming, and exactly when it will strike: **50
rounds later**. Each kind of civilisation will have its own way to survive it:

- **The ark** for science,
- **deep shelters** for economy and expansion,
- **the coalition shield** for diplomacy, shared by everyone who pays into it,
- **the archive** for culture.

Projects will be hidden unless you can see the city, so spies will matter, and military
civilisations will have their own endgame: defending their project, and sabotaging or capturing
everyone else's. Survival will be all or nothing, worth about **50 legacy**: enough to decide a close
game, not enough to overturn a dominant one. Your **legacy** will be the sum of your age points across
every age, shown on a public tracker.

And if one civilisation runs away with it? Any two rivals who've met it will be able to **denounce**
it. It will lose legacy, their wars on it will count as justified, and the war that follows can swing
things back, either way.

## Who you become, take two

The slice's identity worked mechanically, but three axes were hard to steer, and the civics screen
(three square charts) was hard to read. For the alpha, I'm going to rebuild identity:

- **Two axes:** **Globalism ↔ Nationalism** and **Liberalism ↔ Conservatism**. Conquest will push you
  nationalist, trade abroad globalist, going wide liberal, building up conservative.
- **Four quadrants** by which side of zero you're on: **Bastion**, **Vanguard**, **Covenant** and
  **Commonwealth**.
- **Time as the third axis.** Civics will come in **two tiers per age**. When a tier opens, you'll
  pick one straight away: your own quadrant's civic free, a neighbouring quadrant's for **culture**
  (which will become a fifth yield and a currency), and the diagonal one closed to you.
- **Governments** will unlock the same way and give **policy card** slots. A government that ends up
  diagonal to where you stand will start straining your stability.
- A **philosopher** will be able to recover a civic you missed.

Every new screen will start as a mockup before I build it in the game. I use Claude as a tool to turn
my ideas into quick interactive HTML mockups, iterate on them round by round, and then implement the
one I'm happy with.

![Mockup: a tier opens, and you pick one of four civics, one free, two for 60 culture, one closed](media/03-alpha-plan/civics-tier-pick-mockup.png)
*Mockup of a tier opening. Standing army will be free because it's your quadrant's, Inquiry and
Sacred kingship will cost culture, and Assemblies will be closed because it's diagonal to you.*

The screen I'm most excited about is the new **civics map**. It will replace both the old civics
screen and the identity panel, because your history *is* your identity: your civilisation's position
every turn, drawn as one curve running through time in 3D, coloured by quadrant, with every civic,
government, heir and revolution marked on it.

![Mockup of the planned civics map: a 3D curve through four quadrants with unlock cards, a round slider and controls](media/03-alpha-plan/civics-mockup-round-16-final.png)
*The civics map I'm planning to build. Scroll to travel back through your history.*

You can try the mockup yourself: [interactive civics map mockup](media/03-alpha-plan/civics-map-interactive-mockup.html).
Drag to turn it and scroll to travel through time.

## A court of officials

The slice gave you three nameless heirs at the end of the age. The alpha will give your
civilisation **people**:

- **A court that grows with the ages:** one official in Founding, two in Kingdoms, four in Engines,
  six in the Last Age. They'll be your ruler, their family and courtiers, and they'll serve for one
  age.
- **Any official will be able to take any post** (general, city administrator, scientist,
  philosopher, trade or political envoy, engineer, and later spy), but their education will make one
  kind of post work 50% better.
- **How you use them will move your identity.** A court full of generals will pull you nationalist.
- **Heirs will come from the family.** At each age's end you'll choose between three descendants, and
  each will arrive with the next age's court attached.
- **Marriage alliances** from the second age will bind two ruling families: no war on each other, and
  each joining at once if the other is attacked. Proposals will sit in the deal screen alongside
  everything else you can trade.
- **Officials can be captured** when their army falls or their city is taken, then kept, released or
  traded back.

![Mockup of the court pane: officials listed by post on the left, the selected official's education, traits and possible posts on the right](media/03-alpha-plan/court-pane-mockup.png)
*Mockup of the court pane. One button will accept the suggested posts for every idle official, so the
court never becomes a chore.*

![Mockup of the heir choice: three descendants side by side, each with their own court of five](media/03-alpha-plan/heir-choice-mockup.png)
*Choosing an heir will mean choosing their court too.*

## A living world

Beyond identity and the court, the alpha will add:

- **A chronicle.** Each civilisation will keep a record of its great deeds and its losses: cities
  taken and lost, wars won, legends crowned, great sieges withstood. Great moments will pop up as a
  card, and a history screen will list them by age.
- **Grand rivers worth settling:** freshwater fish, and a **grand bridge** that carries a city across
  its river.
- **Cities and trade:** building will employ people, so a city can work on several things at once.
  Markets will open trader slots, and trade routes will run city to city, wearing roads between them.
- **Diplomacy and war:** alliances, deals made of terms ("50 iron if you join this war"), war goals,
  envoys and spies.

## The road there

The alpha is several times the size of the slice, so I've split the work into stages. Each one will
open with a design gate, where I settle the rules and numbers before building, and end with a check,
just as the slice did. Stages 1 to 7 build the alpha; stage 8 is the fine-tuning that comes after it. I expect stage 8 to be the biggest of all, but we will cross that bridge when we come to it.

![The road to alpha: seven stages to build the alpha, then an eighth for fine-tuning and Steam](media/03-alpha-plan/roadmap.png)
*Seven stages to alpha, then fine-tuning for release.*

1. **Groundwork:** take the game past one age, make long games load fast, design the game's shape,
   identity and officials, and build the chronicle and the grand rivers.
2. **Who rules:** the two axes, culture, civic tiers, the 3D civics map, governments and cards, then
   the court, posts, philosophers, envoys, marriages and great people.
3. **Cities and trade.**
4. **Diplomacy and war.**
5. **The ages:** Kingdoms, Engines and the Last Age, boats, tunnels, railways and the legacy tracker.
6. **The endgame:** the asteroid and the four ways to survive it.
7. **The strategic AI:** computer opponents that judge positions instead of single attacks, fixing the
   weakness the prototype found.
8. **After alpha:** fine-tune each system one by one, then the tutorial, final art and audio, balance,
   and the release on Steam.

## What I'll be watching for

The alpha will have its own success questions on top of the slice's:

- Do officials feel like people, and does where you place them matter?
- Do players steer their civics deliberately, and does their government feel earned?
- Do wars have aims, and do alliances and coalitions change who fights whom?
- Does a runaway leader get checked without the game feeling rigged?
- Does every kind of civilisation have a meaningful way through the cataclysm?
- Do late-game turns stay quick?

The last one matters most to me. The players I'm making this for will forgive complexity and long
games. They won't forgive tedium.

Next up is stage 1. I'll write again when it's done.
