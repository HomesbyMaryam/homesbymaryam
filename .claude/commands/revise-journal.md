---
description: Apply Maryam's feedback to an open Journal review PR. Pass the PR number and/or her notes; with no arguments it uses the open journal-review PR and the comments on it.
---

Revise a Journal draft that is waiting for Maryam's review. Never merge here.

1. Find the PR: the argument if given, otherwise the single open PR labelled
   `journal-review`. Check out its branch and pull.
2. Collect the feedback: notes passed as arguments, plus PR comments by
   `HomesbyMaryam` made after the latest commit. If her request is unclear,
   ask one short question instead of guessing.
3. Apply the changes to the post (and the social pack, if affected). Keep
   every rule in `CLAUDE.md`, the voice guide and the SEO playbook. If she
   asks for something that breaks a rule (for example a price promise or an
   em-dash), do the closest compliant version and say what you changed.
4. If the title or category changed, rerun
   `python3 scripts/journal_graphics.py <post>` and check both images by eye.
   If the slug changed, rename the files and fix the `image:` path and links.
5. Re-run the step 8 checks from `/weekly-journal`, commit
   `Journal draft: revise per Maryam's notes`, push, and update the full
   article text in the PR body.
6. Reply on the PR and in chat in two or three lines: what changed, and
   "Comment APPROVED (or reply approved) when you're happy with it."
