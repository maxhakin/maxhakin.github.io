# Legacy dev blog: hand-off for publishing

> **Now kept in the website repo.** These posts and their media moved here from the game repo (`Legacy/docs/devblog/`), and this folder is now their source. How the site builds, schedules and publishes them is in the website's own README (the dev blog entry); the hand-off notes below are kept for the naming conventions and the media list.

Four posts, written in Max's voice, ready to publish as a series. A fifth will follow when stage 2 is done. This page is for whoever (or
whichever Claude) publishes them on the website.

## The posts, in order

| # | File | Title | Cover image |
| --- | --- | --- | --- |
| 1 | `01-the-idea-and-the-prototype.md` | Legacy, part 1: where the land decides the war | `media/01-prototype/2026-10-27-attack-forecast.jpg` |
| 2 | `02-the-vertical-slice.md` | Legacy, part 2: one whole age, from the menu to the end screen | `media/02-vertical-slice/2026-11-05-buildings-on-the-map.png` |
| 3 | `03-the-alpha-plan.md` | Legacy, part 3: the plan for the alpha | `media/03-alpha-plan/civics-mockup-round-16-final.png` |
| 4 | `04-alpha-stage-1.md` | Alpha Stage 1: And the game goes on | `media/04-alpha-stage-1/second-age-begins.png` |
| 5 | `05-r10-two-axes.md` | Stage 2, step 1: Two axes and four quadrants | `media/03-alpha-plan/civics-mockup-round-16-final.png` |
| 6 | `06-r06-chronicle.md` | Alpha - Stage 1.6: The chronicle | `media/04-alpha-stage-1/chronicle-deed-card.png` |
| 7 | `07-r08-grand-rivers.md` | Alpha - Stage 1.8: Grand rivers worth settling | `media/04-alpha-stage-1/grand-bridge.png` |
| 8 | `08-r11-culture.md` | Stage 2, step 2: Culture becomes a currency | `media/03-alpha-plan/civics-tier-pick-mockup.png` |
| 9 | `09-r12-civic-tiers.md` | Alpha - Stage 2.3: Civic tiers and picks | `media/09-r12-civic-tiers/civic-pick.png` |
| 10 | `10-r13-civics-map.md` | Alpha - Stage 2.4: The civics map | `media/10-r13-civics-map/civics-map-tiers.png` |
| 11 | `11-r14-governments.md` | Alpha - Stage 2.5: Governments and policy cards | `media/11-r14-governments/government-screen-mockup.png` |
| 12 | `12-r15-revolutions.md` | Alpha - Stage 2.6: Revolutions bring governments | `media/12-r15-revolutions/transition-before-r15.png` |
| 13 | `13-r16-the-court.md` | Alpha - Stage 2.7: The court and heirs from the family | `media/03-alpha-plan/heir-choice-mockup.png` |
| 14 | `14-r17-posts.md` | Alpha - Stage 2.8: Posts, and losing the people in them | `media/03-alpha-plan/court-pane-mockup.png` |

Parts 9 to 14 carry on stage 2's per-step updates from part 8, in order (slugs
`legacy-devlog-r-12-civic-tiers`, `-r-13-civics-map`, `-r-14-governments`, `-r-15-revolutions`,
`-r-16-the-court`, `-r-17-posts`, each prefixed `legacy-devlog`). Each links to the step before by slug.
Parts 13 and 14 reuse part 3's mockups; the court pane and heir screen they show are built in later
steps.

Parts 6 and 7 are closer looks at two stage 1 steps that part 4 summarised (slugs
`legacy-devlog-r-06-chronicle` and `legacy-devlog-r-08-grand-rivers`). They reuse part 4's screenshots
and add one new image each. They were built before stage 2 began, and part 8 (culture) leans on the
chronicle's great deeds, so they come before part 8. Part 5 (R-10) was already published when this
order was fixed, so it stays where it is; it doesn't depend on either.

Parts 5 and 8 are per-step updates within stage 2 (slugs `legacy-devlog-r-10-two-axes` and
`legacy-devlog-r-11-culture`). Part 5 reuses images already uploaded with parts 2 and 3; part 8 adds
three screenshots in `media/08-r11-culture/`. Part 5 links back to part 4 by its slug
`legacy-devlog-alpha-stage-1`.

Each file starts with YAML front matter: `title`, `slug`, `date`, `author`, `series`,
`series_part`, `summary` (for the listing and social cards), `tags`, `cover_image` and `cover_alt`.
Map these to the site's own fields; drop any it doesn't use.

## Naming for the alpha updates

From part 4 on, each post reports one finished stage of the road to alpha (the roadmap in part 3).
They follow one pattern:

- **Title:** `Alpha Stage N: <a short phrase for what the stage brought>`, for example
  "Alpha Stage 1: And the game goes on".
- **Slug:** `legacy-devlog-alpha-stage-N`.
- **File and media folder:** `NN-alpha-stage-N.md` and `media/NN-alpha-stage-N/`, numbered on from the
  series (stage 2 will be `05-alpha-stage-2.md`).
- **Series:** still "Legacy dev blog", with `series_part` counting on (stage 2 is part 5).

## How to publish

1. **Upload everything in `media/`**, keeping the folder names, or rewrite the `media/...` paths in the
   posts to wherever the site stores uploads. Every image and video in the posts is referenced by a
   relative path starting `media/`.
2. **Images:** Markdown `![alt](path)` with the caption as the *italic line directly below it*.
   Render that line as the image's caption (for example a `<figcaption>`), not as body text. Keep the
   alt text; it's written for screen readers.
3. **Videos:** three posts embed an HTML `<video>` (MP4, H.264, no sound, with a poster image). If the
   site's editor strips raw HTML, use its own video block with the same file and poster. Don't autoplay
   with sound; there is none, but keep them muted and user-started.
4. **Links between posts:** later posts link to earlier ones by slug
   (`legacy-devlog-01-idea-and-prototype`, `legacy-devlog-02-vertical-slice`,
   `legacy-devlog-03-alpha-plan`). Change these to the
   real post URLs once known.
5. **Interactive mockup (post 3, optional):** `media/03-alpha-plan/civics-map-interactive-mockup.html`
   is a self-contained page (it loads two Google Fonts and nothing else). Host it as a standalone page
   and keep the link in post 3, or embed it in an iframe about 1100 px wide and 900 px tall. If the
   site can't host HTML, remove the sentence that links to it.
6. **Suggested schedule:** a few days apart, in order (1, 2, 3, 4), so each ends on a reason to read the
   next.
7. **Tense:** part 3 is deliberately written in the future tense (the plan); part 4 reports what was
   done. Keep it that way when editing.
8. **Don't edit the facts.** Dates, numbers and quotes come from the project's own records. Light
   copy-editing for the site's style is fine.

## Media list

**Screenshots from the time.** Every file whose name starts with a date (`2026-10-26-…`) is a real
screenshot taken on that day while the game was being built, pulled from the development history. Keep
the dates in the captions: the posts show the game growing. A few are small close-ups (400 to 700 px
wide); show those at their natural size rather than stretched to the column width.

**Part 1 (prototype, 26–29 October 2026):** `media/01-prototype/`
- `2026-10-27-attack-forecast.jpg`: cover and first image, an attack forecast on the pass.
- `2026-10-26-first-sphere.png`, `2026-10-26-zoomed-in-flat.png`: the first grid on day one.
- `2026-10-26-first-terrain.png`, `2026-10-26-map-painter.png`, `2026-10-26-first-unit-path.png`.
- `2026-10-27-standing-orders.png`, `2026-10-27-hotseat-curtain.png`, `2026-10-27-since-your-last-turn.png`.
- `2026-10-27-formation-positions.png`, `2026-10-27-drag-to-face.png`: small close-ups.
- `prototype-pass-battle.mp4` (30 s, poster `pass-battle-start.png`): recorded from the prototype's
  final code (commit of 29 October), computer against computer.
- `pass-battle-result.png`: that battle's game-over summary.
- `architecture.png` (`.svg` too): diagram, commands in, events out.

**Part 2 (vertical slice, 29 October to 6 December 2026):** `media/02-vertical-slice/`
- `2026-10-29-first-generated-planet.png`, `2026-10-29-generated-coastline.png`, `2026-10-29-exploration.png`.
- `2026-10-29-founding-first-city.png`, `2026-10-29-harrowgate-founded.png`, `2026-10-29-city-production-panel.jpg`.
- `2026-10-31-barbarian-camp.png` (small close-up).
- `2026-11-01-first-main-menu.png`, `2026-11-01-hud-before-redesign.jpg`, `2026-11-01-hud-after-redesign.png`.
- `2026-11-05-buildings-on-the-map.png` (cover), `2026-11-05-buildings-close-up.png` (small),
  `2026-11-05-roads-worn-by-traffic.png`, `2026-11-05-war-declared.png`.
- At the slice's sign-off (December): `new-game.png`, `origins.png`, `city-radial.png`,
  `identity-axes.png`, `civics-three-axes.png`, `age-transition.png`, `age-end-map.png`.
- `slice-first-age-timelapse.mp4` (41 s, poster `timelapse-poster.png`): a whole first age between three
  computer civilisations, recorded from the current build, which plays the slice's content.

**Part 3 (the plan for the alpha):** `media/03-alpha-plan/`
- Mockups of planned screens: `civics-mockup-round-16-final.png` (cover), `civics-tier-pick-mockup.png`,
  `court-pane-mockup.png`, `heir-choice-mockup.png`.
- `roadmap.png` (`.svg` too): diagram of the eight stages, no progress marked.
- `civics-map-interactive-mockup.html`: the planned civics map mockup, interactive.

**Part 4, Alpha Stage 1 (5–7 December 2026):** `media/04-alpha-stage-1/`
- `two-ages-timelapse.mp4` (78 s, poster `second-age-begins.png`): two whole ages between three computer
  civilisations, recorded from the build at stage 1's sign-off.
- `second-age-begins.png` (cover), `two-ages-end-screen.png`.
- `roadmap-stage-1-done.png` (`.svg` too): the roadmap with stage 1 done and stage 2 next.
- Mockup rounds: `civics-mockup-round-01/02/03/09.png`; `2026-12-05-layered-city-wheel-mockup-cut.jpg`.
- In the game: `chronicle-deed-card.png`, `chronicle-loss-card.png`, `chronicle-history.png`,
  `chronicle-unit-history.png`, `grand-bridge.png`.

**Part 8, R-11 culture (7 December 2026):** `media/08-r11-culture/`, taken from the R-11 build after
70 rounds of the sandbox played by the computer on every side, with a citizen pinned to each forum.
- `forums-on-the-map.png`: three forums and their markers.
- `culture-in-the-yields-bar.png`: the culture chip's tooltip (cropped to the top of the screen).
- `forum-in-the-city-panel.png`: Brindle's forecast with its forum job.

**Part 6, R-06 the chronicle (5 December 2026):** `media/06-r06-chronicle/`
- `2026-12-05-deed-card-mockup.png`: the deed card from the chronicle mockup's round 1 (a design
  mockup; its names are sample content). The in-game shots are part 4's `chronicle-*.png`.

**Part 7, R-08 grand rivers (5 December 2026):** `media/07-r08-grand-rivers/`
- `freshwater-fish.png`: two freshwater fish on a grand river by Kelmouth, taken from the R-11 build
  (a sandbox planet generated with seed 3, round 70). The bridge is part 4's `grand-bridge.png`.

**Parts 9 to 12, R-12 to R-15 (7–8 December 2026):** in-game shots from the smoke test run windowed
during those steps, and one mockup.
- `media/09-r12-civic-tiers/civic-pick.png`: the tier pick, Founding's first tier.
- `media/10-r13-civics-map/civics-map-tiers.png`: the civics map at round 13 with All tiers open;
  `civics-map-tube-line.png`: after the developer's first check, with the line drawn as a tube (later
  reverted).
- `media/11-r14-governments/government-screen-mockup.png`: the government screen from the civics
  mockups' round 1 (a mockup); `civics-map-government-card.png`: the civics map at a game's end with a
  government's card.
- `media/12-r15-revolutions/transition-before-r15.png`: the age-end screen as it was before R-15 (the
  caption says so).

Mockups are design mockups, not in-game screens; the captions say which is which. All art is
placeholder, not final.
