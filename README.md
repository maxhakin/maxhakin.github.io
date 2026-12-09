# DAX Interactive website

The website for DAX Interactive, published with GitHub Pages at https://daxinteractive.com (custom domain set in `CNAME`; the GitHub address is maxhakin.github.io).

Plain HTML and CSS; no build step. `style.css` is shared by every public page, and a few pages add their own stylesheet on top (listed below). To preview locally, run `python3 -m http.server 8765` in the repo folder and open http://localhost:8765 (absolute links like `/style.css` need a server, not a file opened directly).

## Two audiences

The site serves two separate audiences, and the two halves are kept apart on purpose:

- **Players (public):** the home page, the game pages and their privacy policies. Linked together, indexed by search engines, styled with `style.css`.
- **Clients (private portfolio):** everything under `portfolio/`. A pitch to potential clients, with its own styling. It is not linked from the public pages and is marked `noindex`, so people only reach it from a link shared with them directly. Keep it that way: don't link to it from the public pages.

## Contact emails

| Address | Use | Where it appears |
|---|---|---|
| `support@daxinteractive.com` | Player support and privacy questions | All privacy policies (`quiltz/privacy/`, `stepquest/privacy/`, `mindbodysoul/privacy/`) and `quiltz/support/` |
| `hello@daxinteractive.com` | Client project enquiries (links pre-fill the subject "Project enquiry") | Portfolio pages (`portfolio/` and each case study under it) |

Don't mix them up: player-facing pages use `support@`, client-facing pages use `hello@`.

## Pages

Public:

- `index.html`: home (extra styles in `home.css`)
- `stepquest/index.html`: about StepQuest
- `stepquest/privacy/index.html`: StepQuest's privacy policy (its address is given to App Store Connect, so don't move it)
- `quiltz/index.html`: about Quiltz (screenshots in `quiltz/images/`)
- `quiltz/privacy/index.html`: Quiltz's privacy policy (its address goes in the game's Settings and App Store Connect, so don't move it). The source draft lives in the game's repo at `PocketPatterns/docs/privacy_policy.md`; keep the two in step.
- `quiltz/support/index.html`: Quiltz's support page (its address goes in App Store Connect as the Support URL, so don't move it). The source draft lives in the game's repo at `PocketPatterns/docs/support_page.md`; keep the two in step.
- `mindbodysoul/index.html`: about Mind, Body, Soul (own style in `mindbodysoul/mbs.css`, which also holds the Home-screen illustration `.mbs-phone`). The illustration is drawn in HTML and CSS from the app's real Home screen as redesigned on 6 December 2026, in the app's colours and its Outfit typeface; redraw it here and in the case study when the app's Home changes. The home page card and the portfolio card show the app icon's three circles.
- `mindbodysoul/privacy/index.html`: Mind, Body, Soul's privacy policy (its address goes in the app's `MBSPrivacyPolicyURL` and App Store Connect, so don't move it). The source draft lives in the app's repo at `MindBodySoul/docs/privacy-policy.html`; keep the two in step.
- `legacy/index.html`: about Legacy, its roadmap and a list of development updates
- `legacy/updates/<dd-mm-yy>.html`: the first, older development update, with its pictures in `legacy/resources/1/`. New updates go on the dev blog instead.
- `dev-blog/`: the dev blog, for players, fellow developers and possible employers (own style in `dev-blog/dev-blog.css`). `dev-blog/index.html` is its front page, `dev-blog/legacy/index.html` lists the Legacy posts, each post is `dev-blog/legacy/<post>/index.html`, their pictures and videos are in `dev-blog/legacy/media/`, and `dev-blog/feed.xml` is an Atom feed. These pages are generated: the posts are Markdown files in `_devblog/legacy/` (with their pictures and videos in its `media/`; its README has the naming conventions), turned into pages with `python3 _tools/build_devblog.py`. To fix wording on the page itself, run `python3 _tools/devblog_editor.py` (or double-click `_tools/Dev Blog Editor.command`, a copy of which can live on the Desktop: it starts the editor in a Terminal window and opens the page; close the window to stop it), open http://localhost:8767/dev-blog/legacy/, pick a post and press **Edit text**: click any paragraph, heading, list or caption to edit its Markdown, or hover over a block for buttons to move it up or down, add a block below it (text, heading, list, quote or picture, picked from `media/` or uploaded) or delete it. Every change is written back into the post's file and rebuilds. The editor also shows scheduled posts (built into `_tools/.preview/`, which git ignores, so they can't be committed early) and tags every post as **Scheduled** with its day, and **Edited** or **Not edited**: a post counts as edited once you save a change to it in the editor, or press the button under its title; the marks are kept in `_devblog/legacy/edited.json`. It runs on this computer only; the live site never gets the editor or the tags. Or edit the Markdown file and run the script again; while editing, add `--watch` (`python3 _tools/build_devblog.py --watch`) and it rebuilds on every save, so reloading the page shows the change. To publish a new post, put its `.md` file and media in `_devblog/legacy/`, add its file name to `_tools/legacy_posts.txt` (posts not listed there are drafts and are left out), run the script, and commit the result; the script also keeps the list of posts on `legacy/index.html` up to date (between its `devblog posts` comments). To schedule a post, give it a future `date:` and commit and push it as usual: the build leaves it out until that day, and the GitHub Action `.github/workflows/devblog-daily.yml` rebuilds four times a day (06:23, 09:23, 12:23 and 15:23 UTC, since GitHub sometimes skips scheduled runs) and publishes whatever has come due (run it by hand from the Actions tab to publish at once). The repo is public, so a scheduled post's Markdown and pictures can be read on GitHub before its day, though not on the site. Don't hand-edit the generated pages; change the Markdown or the script and rebuild. (`_tools/` and `_devblog/` start with an underscore, so GitHub Pages doesn't publish them.)

Other files at the root:

- `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`: the DAX logo, linked from every page's `<head>`. The home page also shows `favicon.svg` beside the studio name.
- `app-ads.txt`: Google AdMob's seller verification for Quiltz and Mind, Body, Soul. It must stay at the root of the domain.
- `CNAME`: the custom domain for GitHub Pages.

Client portfolio (unlinked, `noindex`):

- `portfolio/index.html`: client portfolio home (own style in `portfolio/portfolio.css`)
- `portfolio/quiltz/index.html`: Quiltz case study (Quiltz styles plus `portfolio/quiltz/case.css`, screenshots in `portfolio/quiltz/images/`)
- `portfolio/stepquest/index.html`: StepQuest case study (own style in `portfolio/stepquest/case.css`; drawn from the game repo's `StepQuest2/docs/`)
- `portfolio/mindbodysoul/index.html`: Mind, Body, Soul case study (own style in `portfolio/mindbodysoul/case.css`, plus `/mindbodysoul/mbs.css` for the phone illustration; drawn from the app repo's specs and `CLAUDE.md` decision log)

## Keeping pages in step

- When a game's source draft (privacy policy or support page, see above) changes, copy the change here and update the "Last updated" date on the page.
- The portfolio's figures (builds, tests, milestones, phases) are snapshots; check them against each game's repo before sharing the portfolio with a client.
