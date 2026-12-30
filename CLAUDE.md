# Homes by Maryam — project guide for Claude

This repo is the production website **https://homesbymaryam.ca** for
Maryam Haghighi, a GTA REALTOR® and King City home specialist
(RE/MAX Your Community Realty). Read this file before doing
any work in the repo.

## Stack

- **Jekyll 4** (Ruby) static site, deployed by GitHub Actions to
  GitHub Pages on push to `main` (see `.github/workflows/`).
- Page templates: HTML + Liquid in `_layouts/` and `_includes/`.
- Styles: a single `assets/css/main.scss` compiled by `jekyll-sass-converter`.
- Site copy and structure: `index.html`, `about.html`, `buy.html`,
  `sell.html`, `contact.html`, `journal.html`, plus `_posts/*.md` for
  the Journal.
- Site-wide config lives in `_config.yml` (contact, nav, plugins).
- Google Analytics (GA4 `G-K4EX19W5H7`) is in `_includes/analytics.html`.
- SEO uses `jekyll-seo-tag` + custom JSON-LD in
  `_includes/seo-structured-data.html`.

## Local development

```bash
bundle install --path vendor/bundle      # one-time
bundle exec jekyll serve --livereload    # http://127.0.0.1:4000
bundle exec jekyll build                 # produce _site/
```

There is a Claude Code launch config at `.claude/launch.json` named
`jekyll` so the Preview panel can run the site directly.

## Brand & voice rules

Maryam's positioning was rewritten in PR #9 from a generic GTA "quiet"
landing page to a King City specialist serving York Region, then on
2026-12-30 to **homes and businesses equally, across the GTA, with King City as
the speciality for homes only**.
All new copy must hold that line:

- **Homes and business carry equal weight** (Maryam, 2026-12-30). A visitor
  must never think Maryam works in only one. Keep the paired panels on Home
  and Contact the same size, with the same number of links.
- **Lead with the GTA.** King City is the speciality for homes, never the
  limit. Keep business and commercial copy GTA-wide, not tied to King City. The weekly Journal program keeps its King City focus.
- **Voice**: deliberate, expert, locally rooted. Two decades across
  business, real estate, banking, and investment. Confident, not
  performative. Numbers behind every claim.
- **Do NOT** use the word "quiet" as a brand descriptor (calm,
  composed, deliberate, considered are fine).
- **Do NOT** use em-dashes (`—`) anywhere in user-facing source
  (HTML, MD, YML, SCSS). Use commas, periods, colons, semicolons, or
  parentheses depending on context. This rule is enforced site-wide.
- Prefer Canadian English spelling (neighbourhood, realise, modelling).
- Active voice. Second person ("you") is allowed and encouraged.
- Sentences should be confident, not hedged.

## Business & Commercial section (`/business/`)

Six pages in `business/`, layout `_layouts/business.html`. Homes and
business carry equal weight across the site; this section covers the business side.

- Maryam's title is Sales Representative. Describe M&A as a service, never as
  a title. CFO of Umplify Technologies Inc. is a separate role: say so.
- No track-record claims (deals closed, businesses bought or sold) unless
  Maryam confirms the facts first.
- Prices are "a value range", never "true value", "appraisal" or "certified
  valuation". No legal, tax or accounting advice. No raising money from investors.
- The conflict wording lives in `_includes/conflict-policy.html`. Do not edit
  it without Maryam's approval.
- The worked example's figures appear on four pages. Change them together.
- Changes here need Maryam's explicit yes before merging, like Journal posts.

## Content rules for the Journal (`_posts/`)

Each post is a Markdown file at `_posts/YYYY-MM-DD-slug.md` with this
frontmatter shape:

```yaml
---
title: "Post title in title case"
date: 2026-05-24
category: "Market Updates"          # see allowed list below
description: "1–2 sentence SEO meta description, < 160 chars."
read: "7 min"                       # estimated read time
tone: ["#FAF7F2", "#E4DCCD"]        # two-colour gradient for the cover
excerpt_text: "Optional pull quote shown on the home & journal pages."
image: /assets/images/journal/slug-og.jpg   # share card, made by scripts/journal_graphics.py
keywords: ["primary keyword", "secondary", "secondary"]
faq:                                # rendered as "Common questions" + FAQPage schema
  - q: "Question people search?"
    a: "Self-contained answer, 40 to 80 words."
---
```

Weekly posts are scheduled with a time: `date: 2027-01-05 09:00:00 -0500`.
Full field rules: `.claude/skills/journal-post/references/post-frontmatter.md`.

**Allowed categories** (keep this list short and consistent — the
journal page filters by it):

- Market Updates
- Buying Tips
- Renting
- Selling Tips
- Investment
- Neighbourhoods
- Tenant Management

**Tone palette** for the editorial blog-card cover. Use the pair that
matches the category visually:

| Category          | tone (light, dark)              |
| ----------------- | -------------------------------- |
| Market Updates    | `["#F1ECE3", "#C9BFAE"]`         |
| Buying Tips       | `["#FAF7F2", "#E4DCCD"]`         |
| Renting           | `["#ECE7DC", "#7C8A6E"]`         |
| Selling Tips      | `["#EDE3D0", "#B4933A"]`         |
| Investment        | `["#E5D9C1", "#8C6F26"]`         |
| Neighbourhoods    | `["#E4DCCD", "#B5654A"]`         |
| Tenant Management | `["#DEDFE0", "#6E665C"]`         |

The blog card renders the category name + the first letter of the
category as a large italic serif initial on this gradient. There is no
on-page hero image slot; the `image:` field is only the social share card
(og:image), generated by `scripts/journal_graphics.py`.

## Other rules

- **Do not run `bundle install` without the `--path vendor/bundle`
  flag**. The repo's `Gemfile.lock` is gitignored; gems install
  per-machine into `vendor/`.
- **Do not commit `_site/`**, `vendor/`, or `Gemfile.lock` (all in
  `.gitignore`).
- `.claude/` is mostly gitignored, but `.claude/skills/`,
  `.claude/commands/`, and `.claude/agents/` ARE tracked so this
  project's Cowork skills ship with the repo.
- Treat the `_posts/` Markdown bodies as canonical: ordinary prose,
  H2/H3 subheads, no inline HTML beyond what Kramdown handles.

## Workflows in this repo

### Weekly Journal program (King City buyers and renters)

**Maryam's setup answers (December 20, 2026):**

- **Rental clients: yes.** She works with tenants and landlords, so renter
  articles speak to renters directly and invite them to contact her.
- **Social channels: Facebook and Instagram.** The Instagram account is new
  with no posts yet. Write captions for `instagram` and `facebook` only.
  She does not use LinkedIn; leave it out.
- **Google Business Profile: not yet.** Skip the `gbp` caption until she
  confirms her profile is live, then add it back.

One post every Tuesday 9:00 AM Toronto time. Nothing is published without
Maryam's explicit approval. The general "Claude may merge PRs once checks
pass" permission covers website fixes only, never Journal posts.

- **`/weekly-journal`**: run Monday morning (by a scheduled task). Picks
  the next topic from the editorial calendar, writes an SEO brief, drafts
  the post, makes the share graphics and social pack, and opens a PR
  labelled `journal-review` for Maryam. Never merges.
- **`/revise-journal`**: applies Maryam's feedback to the open review PR.
- **`/publish-journal`**: merges the PR once Maryam says "approved" in chat.
  She can also comment `APPROVED` on the PR; `.github/workflows/journal-approve.yml`
  then merges it without Claude.
- Approved posts dated in the future go live with the daily 9 AM deploy
  (`deploy.yml` schedule). `.github/workflows/build-check.yml` builds every PR.
- Strategy and rules: `.claude/skills/journal-post/references/`
  (`editorial-calendar.md`, `seo-playbook.md`, `social-pack.md`, plus the
  voice guide and frontmatter spec).
- `_social/` holds each post's captions and Instagram image (Jekyll ignores
  it). `scripts/` holds the graphics generator and the site fonts (excluded
  from the build).

### Other workflows

- **`/new-journal-post`** — drafts a new Journal post end-to-end using
  the `journal-post` skill. See `.claude/skills/journal-post/SKILL.md`
  for the full workflow and `.claude/skills/journal-post/references/`
  for the voice guide, frontmatter spec, and topic backlog.
