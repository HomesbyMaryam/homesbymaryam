# SEO playbook for the Journal

Goal: when someone in or around King City searches for anything to do with
buying, renting, or living here, a Homes by Maryam article answers them, and
Maryam's name and face are attached to the answer. Every weekly post is one
more brick in that topical authority. Follow this playbook on every post.

## 1. Audiences (write for one per post)

| Audience | Who they are | What they search |
| -------- | ------------ | ---------------- |
| Move-up buyers | Families in Vaughan, Richmond Hill, Toronto wanting space, schools, a village | "moving to King City", "King City schools", "houses for sale King City" |
| Estate and acreage buyers | Higher budgets, privacy, equestrian, custom builds | "King City estates", "acreage for sale King Township", "well and septic" |
| First-time buyers | Young couples priced out of the 416 | "first time home buyer King City", "townhouses King City" |
| Renters | Relocating families testing the area, professionals, Seneca King students and staff | "houses for rent King City", "renting in King City", "rent vs buy" |
| Downsizers | Long-time King residents leaving large lots | "downsizing King City", "bungalows King City" |
| Sellers | Owners deciding when and how to list | "sell my house King City", "King City home value" |

Renters matter: today's tenant is the buyer in one to three years, and many
landlords become sellers. Treat renter posts with the same care as buyer posts.

## 2. Keyword universe

Always pair the topic with a place modifier. Primary place: **King City**.
Secondary: **King Township** and its villages (**Nobleton, Schomberg,
Kettleby**), then nearby York Region (Aurora, Oak Ridges in Richmond Hill,
Kleinburg in Vaughan).

- **Core (commercial)**: King City real estate, King City homes for sale,
  King City real estate agent, King City REALTOR, houses for sale King City
  Ontario, King City estates for sale, King City townhomes.
- **Buyers**: moving to King City, living in King City, King City
  neighbourhoods, King City schools, King City GO station, King City property
  taxes, well and septic inspection, buying acreage in King Township, Oak
  Ridges Moraine rules for buyers, King City first-time buyer.
- **Renters**: houses for rent King City, King City rentals, renting in King
  City Ontario, rent vs buy King City, Ontario standard lease, rental
  application tips Ontario, tenant rights Ontario (general info only).
- **Market (dated)**: King City housing market [Month Year], King City house
  prices [Year], King Township home sales.
- **Sellers**: sell my house King City, King City home value, best time to
  sell in King City.

There is no paid keyword tool in this setup. To choose and validate a
keyword, run 1 to 2 `WebSearch` queries on the candidate phrase and note:
what ranks (portals, agents, news, government), whether results are
genuinely about King City, and what questions the top results leave
unanswered. That gap is the angle.

## 3. Keyword rules

- **One primary keyword per post.** Check the Keyword log in
  `editorial-calendar.md` first. If another post already owns that keyword,
  pick a different angle or plan an update to the older post instead
  (two posts chasing one phrase compete with each other).
- 2 to 4 **secondary keywords** (variants and related questions).
- Primary keyword appears in: the title (front-loaded when natural), the
  slug, the first 100 words, at least one H2, and the description.
- Use the exact phrase 2 to 4 times in the body. Use natural variants
  elsewhere. Never stuff.
- Record the primary and secondary keywords in frontmatter `keywords:`
  (first entry is the primary). They feed the Article schema.

## 4. On-page checklist (run before opening the review PR)

- [ ] **Title**: 40 to 60 characters, title case, keyword near the front,
      specific and useful (the site adds " | Homes by Maryam").
- [ ] **Description**: 140 to 158 characters, includes the primary keyword
      and King City, states what the reader gets. One or two sentences.
- [ ] **Answer first**: the first two or three sentences directly answer
      the post's core question. This is what Google snippets and AI answers
      (Google AI Overviews, ChatGPT, Perplexity) lift.
- [ ] **Structure**: 4 to 6 H2s; some phrased as the questions people
      actually search. H3 only for real subdivisions.
- [ ] **Length**: guides 900 to 1,400 words; monthly market updates 600 to
      900 words. Depth beats length; no padding.
- [ ] **FAQ**: 3 to 5 questions in frontmatter `faq:` (the layout renders
      them and emits FAQPage schema). Real questions, 40 to 80 word answers,
      each answer self-contained.
- [ ] **Internal links**: 2 to 4 contextual links to related Journal posts,
      plus one natural link to `/buy/`, `/sell/` or `/contact/`. Use
      descriptive anchor text, never "click here".
- [ ] **Backlink from an older post**: add one sentence with a link to the
      new post inside the single most related existing post (same PR).
- [ ] **Outbound links**: 1 to 3 links to primary sources (King Township,
      York Region, Metrolinx/GO, TRREB, CMHC, Bank of Canada, Ontario.ca,
      school boards). Markdown links with descriptive text, no bare URLs.
- [ ] **Experience signals (E-E-A-T)**: at least one first-hand observation
      ("in the showings I ran this fall", "buyers ask me"), specific local
      detail, numbers with source and date.
- [ ] **Share image**: `image:` set; both graphics generated and checked by eye.
- [ ] **Brand rules**: no em-dashes, no "quiet", Canadian spelling, no hype.

## 5. Facts, data and compliance

- Market numbers: prefer TRREB Market Watch (King Township is reported by
  municipality), CMHC, Statistics Canada, Bank of Canada. Name the source and
  month in the sentence. If a figure cannot be verified, leave it out.
- No promises about prices, returns or appreciation. No tax, legal or
  mortgage advice; point readers to their accountant, lawyer or lender.
- Renter posts: general information on Ontario rules only; link Ontario.ca
  or the Landlord and Tenant Board for specifics.
- Fair housing: never describe who a neighbourhood is "for" in terms of
  ethnicity, religion, family status or other protected grounds.
- School content: catchments change. Tell readers to confirm with the board.

## 6. Freshness and refresh

- Market posts are dated in the title ("January 2027") and never updated
  after the fact; the next month gets a new post.
- Guides are evergreen. Each quarter, the first weekly run of the quarter
  also refreshes the oldest King City guide: update facts, add a paragraph
  or FAQ, set `last_modified_at`, and include it in the same review PR.

## 7. Things outside the weekly run (for Maryam, one-time or ongoing)

The articles build authority, but these decide who appears in the King City
map results. List them in the PR body only when relevant; don't nag.

1. **Google Business Profile** (the biggest local lever): service area set
   to King City and King Township; post each article as an Update.
2. **Reviews** on the Google profile from every closed client.
3. **Google Search Console** and **Bing Webmaster Tools** connected to the
   site, sitemap submitted (`/sitemap.xml`).
4. Consistent name, phone and address everywhere (site, Google, RE/MAX
   profile, LinkedIn, Realtor.ca).
5. Local links: King Township community groups, chamber of commerce,
   sponsorships, local media quotes.
