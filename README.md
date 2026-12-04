# DAX Interactive website

The website for DAX Interactive, published with GitHub Pages at https://daxinteractive.com (custom domain set in `CNAME`; the GitHub address is maxhakin.github.io).

Plain HTML and one stylesheet (`style.css`); no build step.

## Two audiences

The site serves two separate audiences, and the two halves are kept apart on purpose:

- **Players (public):** the home page, the game pages and their privacy policies. Linked together, indexed by search engines, styled with `style.css`.
- **Clients (private portfolio):** everything under `portfolio/`. A pitch to potential clients, with its own styling. It is not linked from the public pages and is marked `noindex`, so people only reach it from a link shared with them directly. Keep it that way: don't link to it from the public pages.

## Contact emails

| Address | Use | Where it appears |
|---|---|---|
| `support@daxinteractive.com` | Player support and privacy questions | All privacy policies (`quiltz/privacy/`, `stepquest/privacy/`, `mindbodysoul/privacy/`) and `quiltz/support/` |
| `hello@daxinteractive.com` | Client project enquiries (links pre-fill the subject "Project enquiry") | Portfolio pages (`portfolio/`, `portfolio/quiltz/`) |

Don't mix them up: player-facing pages use `support@`, client-facing pages use `hello@`.

## Pages

Public:

- `index.html`: home (extra styles in `home.css`)
- `stepquest/index.html`: about StepQuest
- `stepquest/privacy/index.html`: StepQuest's privacy policy (its address is given to App Store Connect, so don't move it)
- `quiltz/index.html`: about Quiltz (screenshots in `quiltz/images/`)
- `quiltz/privacy/index.html`: Quiltz's privacy policy (its address goes in the game's Settings and App Store Connect, so don't move it). The source draft lives in the game's repo at `PocketPatterns/docs/privacy_policy.md`; keep the two in step.
- `quiltz/support/index.html`: Quiltz's support page (its address goes in App Store Connect as the Support URL, so don't move it). The source draft lives in the game's repo at `PocketPatterns/docs/support_page.md`; keep the two in step.
- `mindbodysoul/index.html`: about Mind, Body, Soul (own style in `mindbodysoul/mbs.css`, which also holds the Home-screen illustration `.mbs-phone`)
- `mindbodysoul/privacy/index.html`: Mind, Body, Soul's privacy policy (its address goes in the app's `MBSPrivacyPolicyURL` and App Store Connect, so don't move it). The source draft lives in the app's repo at `MindBodySoul/docs/privacy-policy.html`; keep the two in step.
- `legacy/index.html`: about Legacy

Client portfolio (unlinked, `noindex`):

- `portfolio/index.html`: client portfolio home (own style in `portfolio/portfolio.css`)
- `portfolio/quiltz/index.html`: Quiltz case study (Quiltz styles plus `portfolio/quiltz/case.css`, screenshots in `portfolio/quiltz/images/`)
- `portfolio/stepquest/index.html`: StepQuest case study (own style in `portfolio/stepquest/case.css`; drawn from the game repo's `StepQuest2/docs/`)
- `portfolio/mindbodysoul/index.html`: Mind, Body, Soul case study (own style in `portfolio/mindbodysoul/case.css`, plus `/mindbodysoul/mbs.css` for the phone illustration; drawn from the app repo's specs and `CLAUDE.md` decision log)
