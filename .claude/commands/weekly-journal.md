---
description: Weekly Journal run. Drafts the next scheduled post with SEO brief, share graphics and social pack, then opens a review PR for Maryam. Never publishes. Runs every Monday morning from a scheduled task, or by hand.
---

Prepare this week's Journal post **for Maryam's review**. This command
never merges and never publishes. Publishing happens only after Maryam
approves (see `/publish-journal`). The general permission Maryam gave to
merge website-fix PRs does **not** apply to Journal posts.

Read first: `CLAUDE.md`, then everything in
`.claude/skills/journal-post/references/` (voice guide, frontmatter spec,
SEO playbook, editorial calendar, social pack). Keep token use lean: read
each file once, cap web searches at 6 for the whole run.

## 0. Environment

- Work from an up-to-date `main`: `git fetch origin && git checkout main && git pull --ff-only`.
- GitHub CLI: on Maryam's Mac use `/opt/homebrew/bin/gh` with the sandbox
  quirks described in `.claude/skills/merge-pr/SKILL.md`. Elsewhere use
  `gh` on PATH, or the session's GitHub tools if `gh` is unavailable.
- Pillow is needed for graphics: `python3 -c "import PIL"`, and if that
  fails `python3 -m pip install --user pillow` (add `--break-system-packages`
  if pip asks).

## 1. One draft at a time

List open PRs with the `journal-review` label.

- If one is open: do **not** start a new post. Read its comments. If
  Maryam left feedback since the last commit, run the `/revise-journal`
  steps on it. Then finish with the reminder message from step 10 for that
  PR and stop.
- If none is open: continue.

## 2. Pick the topic

From `editorial-calendar.md`, take the first `Planned` row for the coming
Tuesday (or the earliest overdue one). If a command argument was given,
use it as the topic instead. Check for a reactive trigger in the last 7
days (Bank of Canada decision, major housing policy, King Township news)
with one web search; if there is one worth covering, write that instead and
move the planned row back one week.

Publish slot: the coming Tuesday at 09:00 Toronto time. File date and
frontmatter `date` use that Tuesday: `date: YYYY-MM-DD 09:00:00 -0500`
(use `-0400` between the second Sunday of March and the first Sunday of
November).

## 3. SEO brief (write it down, it goes in the PR)

Follow `seo-playbook.md` sections 2 to 4:

- Primary keyword (check the Keyword log for conflicts), 2 to 4 secondary keywords.
- Search intent in one line, and the target audience from the playbook table.
- 1 to 2 `WebSearch` queries on the primary keyword: what ranks, and the gap
  this post will fill.
- 3 to 5 FAQ questions people actually ask.
- Internal links: 2 to 4 existing posts plus one of `/buy/`, `/sell/`, `/contact/`.
- The single older post that will get a link to the new one.

## 4. Research

Only what the post needs, from primary sources (see playbook section 5).
Keep a list of each fact with its source and date. If a number cannot be
confirmed, leave it out.

## 5. Draft

Use the `journal-post` skill's drafting steps: delegate to the
`journal-writer` agent with topic, category, date, SEO brief and research
list. Read the draft critically against the voice guide and the playbook
checklist; fix inline. Then add the backlink sentence to the older post.

## 6. Graphics

```bash
python3 scripts/journal_graphics.py _posts/YYYY-MM-DD-<slug>.md
```

Add the printed `image:` line to the frontmatter. Open both images with the
Read tool and check them by eye. If the title breaks badly, shorten the title
(not the font).

## 7. Social pack

Write `_social/YYYY-MM-DD-<slug>.md` following `social-pack.md`.

## 8. Checks

- Em-dash and "quiet" sweep on every changed file outside `.claude/`.
- Frontmatter matches `post-frontmatter.md` (YAML parses, category allowed,
  description 140 to 158 characters, title 40 to 60 characters).
- If Ruby gems are available, `bundle exec jekyll build --future` and confirm
  `_site/journal/<slug>/index.html` exists with an `og:image` tag. If gems
  cannot be installed here (for example in a cloud session), skip this:
  the PR's **Build check** workflow runs the same test on GitHub.

## 9. Open the review PR

- Branch `journal/<slug>`; one commit: `Journal draft: <Title>`; push.
- Ensure the label exists: `gh label create journal-review --color B4933A --description "Journal post awaiting Maryam's approval" --force`.
- Open the PR against `main` with label `journal-review`, title
  `Journal draft for review: <Title>`, and this body:

```markdown
**Goes live:** Tuesday <Mon DD>, 9:00 AM, once approved.
**To approve:** comment `APPROVED` on this PR (or reply "approved" in the Claude chat that sent it).
**To change something:** comment what you'd like changed, in plain words.

![Share image](https://raw.githubusercontent.com/HomesbyMaryam/homesbymaryam/journal/<slug>/assets/images/journal/<slug>-og.jpg)

### SEO card
- Primary keyword: ...
- Secondary: ...
- Title tag (<n> chars): ...
- Description (<n> chars): ...
- Internal links: ... | Backlink added in: ...
- Sources used: ...

### Social pack
Captions for Instagram, Facebook, LinkedIn and Google Business Profile are in `_social/YYYY-MM-DD-<slug>.md`.
![Instagram image](https://raw.githubusercontent.com/HomesbyMaryam/homesbymaryam/journal/<slug>/_social/images/<slug>-portrait.jpg)

---

<the full article: title as H1, then the body and FAQ, so it can be read on a phone>
```

- Wait for the **Build check** to finish (`gh pr checks <N> --watch`). If it
  fails, fix and push before telling Maryam.
- Update the calendar row to `In review (PR #N)` in the same branch and push.

## 10. Tell Maryam

End the run with a short message, which is what she sees in her
notification and in this chat:

```
This week's Journal draft is ready for your review.
"<Title>" (<category>, <n> min read)
Goes live Tuesday <date> at 9:00 AM once you approve.
Review: <PR URL>
Reply "approved" here, or comment APPROVED on the PR. To change anything, just say what.
```

If this run only re-sent a reminder (step 1), say so and give the PR link.
