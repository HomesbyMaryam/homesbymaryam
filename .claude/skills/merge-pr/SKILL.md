---
name: merge-pr
description: Merge a pull request into main for the Homes by Maryam repo and clean up after it. Use when the user says "merge the pr", "merge it", "merge PR #N", "ship it to main", or "/merge-pr". Runs pre-merge checks (state, conflicts, CI, brand rules), squash-merges, confirms linked issues closed, removes the worktree, deletes the local and remote branch, prunes stale remote refs, syncs main, and watches the GitHub Pages deploy.
allowed-tools: Bash, Read, Grep, Glob
---

# Merge a PR

The user saying "merge the pr" is the go-ahead to merge. Do not ask
again unless a check below fails. Keep the final report short.

## Environment quirks (read first)

- `gh` is at `/opt/homebrew/bin/gh` (not on PATH). Logged in as `HomesbyMaryam`.
- `gh pr`, `gh api`, `gh run` fail TLS inside the Bash sandbox. Run
  them with `dangerouslyDisableSandbox: true`, one gh command per call
  (no `&&`, no `cd`, no heredocs).
- `git push` / `git fetch` need `github.com` in `allowed_domains`.
- `git worktree remove` / `prune` must run outside the sandbox
  (`.git/worktrees` is read-only there).
- Main checkout: `/Users/maryam/Project/homesbymaryam`. Run cleanup
  git commands with `git -C <main checkout>` so nothing runs from
  inside a directory that is about to be deleted.

## 1. Identify the PR

- Argument given (`#27`, `27`, URL, or branch name): use it.
- Otherwise: the PR for the current branch
  (`gh pr view --json number,headRefName,...` from the current dir).
- If on `main` with no argument: `gh pr list --state open`. One open
  PR: use it. Several: ask which one.

Fetch once and keep the result:

```
/opt/homebrew/bin/gh pr view <N> --repo HomesbyMaryam/homesbymaryam --json number,title,state,isDraft,mergeable,mergeStateStatus,headRefName,baseRefName,url,closingIssuesReferences
```

Then find the worktree that has the branch checked out:

```
git -C /Users/maryam/Project/homesbymaryam worktree list --porcelain
```

## 2. Pre-merge checks (stop and report on any failure)

1. `state` is `OPEN`, `isDraft` false, `baseRefName` is `main`.
2. `mergeable` is not `CONFLICTING`. If it is, stop and offer to
   rebase/resolve; do not merge.
3. Local work is all pushed. In the PR's worktree (or main checkout
   if the branch is checked out there):
   - `git status --porcelain` is empty. Uncommitted changes: stop, show
     them, ask whether to commit+push or discard.
   - `git rev-list --count origin/<branch>..<branch>` is 0. Unpushed
     commits: push them first, then re-check the PR.
4. CI: `gh pr checks <N>`. Any failing check: stop. Pending: wait with
   `gh pr checks <N> --watch`. "No checks reported" is fine (this repo
   only runs the deploy workflow on `main`).
5. Brand rules from `CLAUDE.md`, on lines the PR adds in user-facing
   files (`*.html *.md *.yml *.scss`, excluding `.claude/`):
   ```
   git -C <main checkout> fetch origin main <branch>
   git -C <main checkout> diff origin/main...origin/<branch> -- '*.html' '*.md' '*.yml' '*.scss' ':!.claude' | grep '^+' | grep -nE '—|\bquiet\b'
   ```
   Any em-dash, or "quiet" used as a brand descriptor: stop and offer
   to fix on the branch before merging.

## 3. Merge

Squash-merge (matches repo history, e.g. "Title (#26)"). Do NOT pass
`--delete-branch`; branch cleanup is done by hand in step 5.

```
/opt/homebrew/bin/gh pr merge <N> --repo HomesbyMaryam/homesbymaryam --squash
```

If squash is disabled on the repo, use `--merge`. Confirm with
`gh pr view <N> --json state,mergeCommit` that `state` is `MERGED`.

## 4. Linked issues

For each entry in `closingIssuesReferences`, check
`gh issue view <I> --json state`. If any is still `OPEN`, close it:
`gh issue close <I> --comment "Fixed in #<N>."`.
If the PR body mentions an issue without a closing keyword, ask
whether to close it rather than guessing.

## 5. Clean up worktree and branches

Run in this order, all against the main checkout:

1. If this session is working inside the PR's worktree, leave it
   first (use ExitWorktree if the session entered it with
   EnterWorktree; otherwise just use absolute paths from here on).
2. Remove the worktree (skip if the branch was checked out in the
   main checkout itself). Outside the sandbox:
   ```
   git -C /Users/maryam/Project/homesbymaryam worktree remove <worktree path>
   git -C /Users/maryam/Project/homesbymaryam worktree prune
   ```
   If `remove` refuses because of untracked files, show them and ask
   before using `--force`.
3. Sync main:
   ```
   git -C /Users/maryam/Project/homesbymaryam checkout main
   git -C /Users/maryam/Project/homesbymaryam pull --ff-only
   ```
4. Delete the local branch (squash merges need `-D`):
   `git -C /Users/maryam/Project/homesbymaryam branch -D <branch>`
5. Delete the remote branch if it still exists:
   `git -C /Users/maryam/Project/homesbymaryam push origin --delete <branch>`
   ("remote ref does not exist" means GitHub already deleted it; fine.)
6. Prune stale remote-tracking refs:
   `git -C /Users/maryam/Project/homesbymaryam fetch --prune`
7. Report, without deleting, any other local branches whose upstream
   is now `[gone]` (`git branch -vv | grep ': gone]'`) and leftover
   worktrees from `git worktree list`. Offer to clean them up.

Warnings about writing `.git/config` inside the sandbox are harmless.

## 6. Watch the production deploy

Pushing to `main` deploys https://homesbymaryam.ca via
`.github/workflows/deploy.yml`.

```
/opt/homebrew/bin/gh run list --repo HomesbyMaryam/homesbymaryam --workflow deploy.yml --branch main --limit 1 --json databaseId,status,conclusion,headSha
```

Confirm `headSha` matches the merge commit, then
`gh run watch <id> --repo HomesbyMaryam/homesbymaryam --exit-status`.
If it fails, show `gh run view <id> --log-failed` (last ~40 lines) and
offer to fix. Do not re-run or revert without asking.

## 7. Report

Three to five lines: PR merged (number, title, merge commit short
SHA), issues closed, worktree and branch removed, deploy status with
the site URL. Mention anything skipped and why.
