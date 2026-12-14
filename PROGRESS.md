# Website issue progress

Ranked work list for homesbymaryam.ca. Claude reads this first every session
instead of re-exploring the repo. Order: broken things and mobile problems,
then leads and contact forms, then visual polish.

Sizes: S = under an hour, M = a few hours, L = split across sessions.

## Ranked list

| Rank | Issue | Title | Size | Status |
| ---- | ----- | ----- | ---- | ------ |
| 1 | #16 | Sell page valuation form does nothing on submit | M | Done, PR #31 merged. Uses email fallback until Maryam shares Formspree details; then paste the endpoint into `forms.valuation_endpoint` |
| 2 | #20 | Page speed: oversized photos, image dimensions, font import | L | Part 1 (images) done, PR #32 merged. Part 2 (fonts) next |
| 3 | #23 | Footer brokerage disclosure missing surname | S | Done, PR #33 merged |
| 4 | #22 | Contact page contradicts itself about the phone line | S | Done, PR #35 merged |
| 5 | #19 | Journal posts end in a dead end (CTA, related reading, back link) | M | Not started |
| 6 | #24 | Remove remaining uses of "quiet" | S | Not started |
| 7 | #25 | About page and Journal title still lead with GTA | S | Not started |

## Split work

- **#20 part 2 (fonts)**: move Google Fonts from the `@import` in
  `assets/css/main.scss:4` to `<link rel="preconnect">` + `<link rel="stylesheet">`
  in `_layouts/default.html`, and trim the 9 weights to the ones used.
  Then record a Lighthouse before/after and close #20.

## Next session

Start with #20 part 2 (fonts), then #19.

## Answers from Maryam (2026-12-14)

- Registered name: "Maryam Haghighi" (exact, as with RECO).
- 905-731-2000 is the RE/MAX office line, not a direct line.
- Formspree: not set up yet; she will share the details later.

## Notes for next session

- Update PROGRESS.md in its own small PR so issue PRs never conflict over it.
- Maryam lets Claude merge PRs once build and mobile/desktop checks pass (said 2026-12-14).
- Build check: `bundle exec jekyll build` (gems in `vendor/bundle`).
- Valuation form endpoint is set in `_config.yml` under `forms.valuation_endpoint`.
  Empty means the form falls back to opening a prefilled email.
