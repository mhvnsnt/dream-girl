# LANE BRIEF TEMPLATE — REPO-FIRST UPDATE (2026-11-14)
# Replace the old "Workdir: ~/workspace/_<lane>-<date>/" line in every lane brief
# with the block below. Everything else in the brief stays the same.

## WHERE THE WORK LIVES (repo-first, 2026-11-14)
- Your work lives ON A BRANCH from the first write, not in a local workdir.
- Set up your checkout with the repo-first script (tools/repo-first/repo-first-clone.sh
  in the dream-girl repo, or the copy in the lane workdir):
  `repo-first-clone.sh mhvnsnt/<repo> ~/work/<lane> <branch> <dir1> [dir2 ...]`
  This is a blobless + single-branch + cone sparse checkout: ~3 MB on disk for a
  repo whose full clone is gigabytes. Only the directories you name are on disk;
  anything else is fetched on demand when git needs it.
- CHECKPOINT.md goes in your checked-out directory AND is committed + pushed after
  every meaningful step (CHECKPOINT-AND-SAVE LAW — the checkpoint is the save, the
  branch is the mirror). Push after every turn. Never hold results only in memory.
- Need a directory you did not check out? `git sparse-checkout add <dir>` — it
  fetches on demand. Do NOT clone the whole repo to get one more folder.
- Large files (>100 MB): never commit to git directly (hard block). Chunk to a
  GitHub Release (existing pattern, 2 GB/file) and commit the manifest + pull-back
  command instead. LFS free tier is only 10 GiB storage + 10 GiB bandwidth/month
  shared across all repos — do NOT adopt LFS without the owner's call.
- When a piece is done: clear your local copy of it the moment it is verified on
  the store (ONE-STORE RULE: hash-verified + pull-back proven + logged to
  ~/workspace/agent-ops/disk-cleanup-log.md). The branch is the save; local disk
  is a cache. Clear as you work, not at the end.

## WHAT STAYS UNCHANGED
- CHECKPOINT-AND-SAVE LAW (checkpoint file first, update after every step, resume
  never restart). ONE-STORE RULE. NEVER-KILL-IN-PROGRESS. NEVER-DELETE-GAME-FILES
  (game files stay until verified on a store AND the owner confirms, per the
  one-store rule + teardown-idle queue). NO-MANUAL-HOMEWORK. No card, no purchase,
  no new account without the owner's explicit say.

## WHAT MUST STAY ON LOCAL DISK (the only exceptions)
- The tools themselves: Blender installs, Python venvs, git, the lane's scripts.
- The files the lane is actively reading/writing RIGHT NOW (its sparse checkout).
- Nothing else. If it is not active work, it lives on the branch / release /
  TeraBox, not on disk. If you are about to download something big "just in
  case", stop — fetch it on demand when the work actually needs it.
