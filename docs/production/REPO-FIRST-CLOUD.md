# REPO-FIRST / CLOUD WORKFLOW — research + workflow
Owner order 2026-11-14 ~14:02 CT: get it all wired up INTO the repo; do not stage
stuff on local disk; take it straight to the repo unless something absolutely needs
to be on disk. Disk was 112G used / 38G free / 75% at the time of this lane.
Standing order since 2026-11-10: "stage everything into the repos, work in the
repos, disk is cache only." This doc builds the REAL mechanism for that order.

## 0. The answer in one paragraph
The repo IS the cloud store. The working model is: **blobless partial clone +
single-branch + cone sparse checkout**. You clone a repo's commit/tree skeleton
(~1 MB), check out ONLY the directories your lane touches, and git fetches file
contents on demand the first time it needs them. Your checkpoint and your outputs
are committed + pushed to the branch after every step, so the branch is the save
and local disk holds only the files you are actively working on right now. Proven
on this VM (see §2): a dream-girl checkout that works end to end — edit, commit,
push, verified on origin — in 2.6 MB, versus the 5.5 GB full clone. Nothing else
needs to change about how lanes work; the workdir just stops being a pile on disk
and becomes a branch with a small window onto it.

## 1. What actually MUST be on local disk
Audit 2026-11-14 (disk 150G, 112G used / 38G free / 75%; RAM 7,934 MB):
- The tools: Blender installs (5.2.4 in use; 4.2.23 tooling 1.3G), Python venvs,
  git itself, the lane's scripts. These cannot live in git (binaries, runtime).
- The files a lane is actively reading/writing RIGHT NOW (its sparse checkout —
  see §2, this is megabytes, not gigabytes).
- Nothing else. Everything else on the disk is either (a) already safe on a store
  and should have been cleared, (b) active lane work that must not be touched, or
  (c) old bulk whose store status is UNVERIFIED and must not be deleted.

Biggest things on disk (disk-space-guardian run 13:47 CT, unchanged in substance):
_quezada-reel-230-20261112 6.0G, _anime-rig-pullin-20261114 5.6G, dream-girl 5.4G,
agent-ops 4.5G, tools 4.1G, _nw-gpurig-20261107 3.8G, _dg-production-line-v4-20261114
3.3G, _wizard-gang-wireup-20261113 2.7G, _dreamgirl-theme-vocal-avanna-20261113 2.4G,
_live-view-novnc-20261112 1.7G — ALL active Nov 12–14 lane work, NOT clearable.
Oldest untouched bulk (+7d), store status UNVERIFIED, left in place per the rules:
_cd2-tools/blender-4.2.23 1.3G (tooling), _verify988-wh 588M (local-only test-merge
commit "never push", not verifiable on origin), _t6r14-work 428M, _realmoves-work
392M, _purplerain-rigfix-20261031 391M, wh-449 377M (82 uncommitted lines),
_smutbase6-ryusan-20261105 375M, agent-ops/toonboom-re-2026-10-30 363M,
.tmp/mrsmith 357M (Blender character file, NOT scratch). Game files (_t7-gamefiles
1.2G) are NEVER touched under the game-file rules. The honest finding: the disk
is full of LIVE work, not dead weight — the fix is to stop ADDING staging piles,
not to delete what lanes are using. The clearing pass in §6 reclaimed what was
reclaimable and logged why the rest stays.

## 2. Measured numbers — full clone vs blobless+sparse (this VM, 2026-11-14)
Repo: mhvnsnt/dream-girl (private, default branch main, 308 branches on origin,
server size 3,274,511 KB ≈ 3.2 GB per `gh api repos/mhvnsnt/dream-girl`).
Git 2.43.0. Baseline: the existing full clone on this VM = 5.5 GB total
(.git 4.1 GB: 5,330 loose objects + 11 packs, pack 1.28 GiB, loose garbage
473 MB), working tree ~1.4 GB.

| Step | Time | Disk |
|---|---|---|
| `git clone --filter=blob:none --single-branch --branch main --no-checkout` | 6 s | 800 KB (.git only; 2,918 objects, 577 KB pack) |
| `git sparse-checkout init --cone` + `set docs/production` + `checkout main` | ~6 s | 2.6 MB total (1.7 MB .git + 0.9 MB working tree) |
| `git show main:docs/BIBLE.md` (blob NOT in sparse set — on-demand fetch) | <0.1 s | fetched on demand, worked |
| Edit + commit + push (demo branch) | ~8 s | — |
| **Full clone (baseline, same repo)** | — | **5,500 MB** |

Reduction: 5,500 MB → 2.6 MB, ~2,100× smaller. The clone downloads commits +
trees only; file contents arrive on demand. DEMO PROOF: branch
`demo/repo-first-sparse-proof`, commit 5630d96bbb477963b3bf1cc4b80379734c714ac3,
verified on origin via `gh api` (branch SHA matched local SHA), remote branch
deleted after verification to avoid clutter. The demo clone is kept at
`~/workspace/_repo-first-cloud-20261114/demo/` (2.6 MB) as the reference
implementation.

Why `--single-branch` matters: dream-girl has 308 branches. A blobless clone
without it fetches every branch's commits/trees. Lanes work on one branch at a
time — single-branch is the correct default. (Not measured for all-branches here;
the script defaults to single-branch.)

Reference numbers from the git docs community (not measured here): Linux kernel
full clone 847 s / 6.7 GB vs partial+sparse 145 s / 1.8 GB; Rust 173 s / 1.6 GB
vs 45 s / 526 MB; VSCode 76 s / 1 GB vs 16 s / 311 MB. Same shape as ours.

## 3. The git mechanisms (what each one does, and its limit)
- **Partial clone, blobless (`--filter=blob:none`)**: server-side (git protocol
  v2), downloads commits + trees, skips all file contents; git fetches a blob on
  demand from the promisor remote. Best for ongoing development. Needs network
  for first read of any file — offline work on un-fetched files fails.
- **Partial clone, treeless (`--filter=tree:0`)**: skips trees too; even smaller,
  but every checkout fetches trees on demand — slower for switching branches.
  Use blobless for lanes; treeless only for one-shot reads.
- **`blob:limit=<size>`**: omit blobs over a size (e.g. 1 MB). Useful when a repo
  has a few huge files you never touch; not needed for dream-girl lanes.
- **Sparse checkout, cone mode (default since git 2.37)**: checks out only the
  directories you name; everything under them is included. Directory-based, fast
  (milliseconds on 500K-file repos). Non-cone mode (file patterns) is deprecated
  and slow — never use it. Sparse index (`index.sparse`) stores whole directories
  as single entries — leave it on.
- **Worktrees (`git worktree`)**: multiple checkouts sharing ONE .git object
  store. The current `~/workspace/worktrees/` (1.4 GB) already does this. A
  worktree does NOT shrink .git — it shares it. Combine: one blobless clone +
  one worktree per lane = shared skeleton, per-lane window. This is the
  end-state shape (see §5).
- **Shallow clone (`--depth=1`)**: NOT recommended for lanes — no history means
  no checkpoint archaeology, no `git log`, and pushing from a shallow clone is
  awkward. Blobless keeps full history (commits are tiny) and is strictly better
  here.
- **Git LFS**: free tier = 10 GiB storage + 10 GiB download bandwidth/month,
  shared across ALL repos on the account; max single file 2 GiB (Free/Pro).
  Overages $0.07/GiB-month storage, $0.0875/GiB bandwidth; with the default $0
  spending limit, LFS blocks when the allowance is crossed (no surprise bill).
  Every new version of a file costs its FULL size again; deleting a file does not
  reclaim remote LFS storage; every clone/fetch/pull counts against bandwidth.
  VERDICT: do NOT adopt LFS for this workflow — 10 GiB is one or two renders,
  and the bandwidth meter punishes the many-clones lane pattern. Keep the
  existing Releases pattern for oversize files.
- **GitHub Releases (existing pattern, keep it)**: files up to 2 GB each, no LFS
  quota consumed, no git-object cost. Plain git hard-blocks any file >100 MB
  (warning at 50 MB), single push ceiling 2 GiB, repo recommended <1 GB and
  strongly <5 GB (10 GB max before GitHub throttles). Releases + a manifest +
  pull-back command in the repo is the oversize store. Nothing changes here.
- **What does NOT work — rclone mount as a working filesystem**: rclone mount
  (FUSE) makes cloud storage look like a local folder, but every metadata call
  is a network round trip (50–150 ms vs microseconds local); `git status`, file
  indexers and agents fire thousands of stat/open calls, and providers rate-limit
  (Google Drive: 10 transactions/second — 403/429, processes hang in
  uninterruptible sleep). The rule from real-world write-ups: NEVER point git, a
  compiler, or a build at a mount (a 20-second build becomes minutes). Mount is
  for READING an archive, with `--vfs-cache-mode full` and a capped cache. It
  does not replace the repo workflow, and the VFS cache itself still uses local
  disk. rclone `bisync` (real local copies, scheduled sync) is the honest
  alternative for a working set — but it IS local disk again, so it solves
  nothing here. VERDICT: no mount for work; the repo + sparse checkout is the
  mechanism.

## 4. Cloud options (free-first, honest limits)
- **GitHub Codespaces (the real "cloud thing")**: a full cloud dev box that IS a
  checkout of your repo — nothing on local disk at all. Free tier (personal
  accounts only): 120 core-hours/month = 60 hours on a 2-core machine (30 h on
  4-core), + 15 GB-month storage. Beyond that $0.18/h (2-core), storage
  $0.07/GB-month. With NO payment method on file, usage is BLOCKED when the quota
  runs out — it cannot surprise-bill. Limits: 60 h/month is real but small for
  always-on lanes (a lane running 8 h/day eats it in a week); 15 GB storage is
  smaller than one Blender install + a render cache; 2-core/4 GB RAM is less than
  this VM's 8 GB and cannot run the headed Blender GUI or big renders. Phone-only
  direction works (browser VS Code), but the owner would be opening cloud
  machines from his phone. VERDICT: genuinely useful for code/doc lanes and as
  the "work from anywhere with zero disk" box — but NOT a replacement for this
  VM's render lanes. OWNER CALL: opening a codespace spends the shared mhvnsnt
  free quota; do not start one without his word. No card needed for the free tier.
- **Kaggle / Colab as remote compute that reads/writes the repo**: already proven
  in this project — Kaggle auth works (named token, marsfmmg), kernels git-clone
  the repo, run Blender/GPU work, and push results back; nothing stages locally.
  Limits: Kaggle GPU has exactly 2 slots, both held (cj-dance-vace RUNNING,
  dreamgirl-tammy-phase2 QUEUED ~3h) — work queues, it does not scale. Colab
  free tier is session-limited and also queues. VERDICT: the right cloud for
  HEAVY compute (GPU renders, image gen) — use it for that, with results pushed
  to the branch. It is not a general replacement for lane workdirs.
- **GitHub Actions**: 2,000 free minutes/month on Free — EXHAUSTED until Dec 1
  (standing fact). Cannot be the compute this month. Revisit in December.
- **TeraBox (5 TB Premium, the permanent home for big files)**: the store, not
  the workspace. API path is down (no creds, per standing note) and the local
  offload tools were archived 2026-10-31 — the disk-space-guardian has been
  blocked on auto-migrate for this reason. Browser upload still works lane by
  lane. VERDICT: keep as the oversize store; it is not a live workspace.
- **What the "cloud thing" actually is for us**: the repo itself, on GitHub's
  servers, with sparse checkouts as the windows onto it. No new service, no new
  account, no card. Codespaces is the optional upgrade for zero-disk code work
  (owner call). Kaggle/Colab is the optional upgrade for heavy compute.

## 5. How lanes change (migration)
OLD: lane gets `~/workspace/_<lane>-<date>/`, stages everything there, pushes to
a branch at the end (or incrementally if remembered), clears disk at the end (or
never).
NEW: lane gets a blobless+sparse checkout (script: tools/repo-first/repo-first-clone.sh)
of ONLY the directories it will touch, on its branch, from the first write.
CHECKPOINT.md lives in the checked-out directory and is committed + pushed after
every meaningful step — the branch is the save, the push is the mirror. Need
another directory? `git sparse-checkout add <dir>`. Large file? Release +
manifest, never into git. Done with a piece? Clear the local copy the moment it
is verified on the store (ONE-STORE RULE) — clear as you work, not at the end.
UNCHANGED: CHECKPOINT-AND-SAVE LAW, ONE-STORE RULE, NEVER-KILL-IN-PROGRESS,
NEVER-DELETE-GAME-FILES, NO-MANUAL-HOMEWORK, no card / no purchase / no new
account without the owner's explicit say. The lane-brief template update is in
`tools/repo-first/lane-brief-template-repo-first.md` — copy its "WHERE THE WORK
LIVES" block into every new brief.
END STATE (when all lanes migrate): one blobless clone per repo on the VM +
one worktree per lane sharing that object store, each worktree sparse-checked-out
to its own directories. Total disk for N lanes ≈ one skeleton (~1 MB) + the sum
of the active working sets. PROVEN 2026-11-14: a second worktree on the demo
blobless clone cost 1.6 MB marginal disk and shared the object store (no second
.git) — `git worktree list` showed both checkouts under the one repo. The old pattern (one full clone + one staging dir
per lane) is what filled the disk.
ROLL-OUT: new lanes start repo-first immediately. Running lanes do NOT migrate
mid-flight (never interrupt in-progress work) — they finish on the old pattern
and their NEXT lane is repo-first. The main dream-girl clone stays as-is until
its lanes drain; do not convert it in place while lanes are reading it.

## 6. Disk-clearing pass (this lane, 2026-11-14, ONE-STORE RULE)
- `git gc` on the main dream-girl clone (~/workspace/dream-girl), 2026-11-14 ~14:08–
  14:31 CT (23.5 min, plain `git gc`, default 2-week prune): consolidated 11 packs
  → 2 packs and 5,330 loose objects → 0, but freed ~0 bytes by itself — the
  cruft pack kept the unreachable objects, and .git stayed 4.1 GB. Honest result:
  gc is maintenance, not a space saver, on this repo.
- Stale git temp files removed after gc (6 files, 2–3 days old, Nov 11–13,
  leftovers of interrupted git operations; no git process running in the repo
  when removed): tmp_pack_kgsTyR (0 B), tmp_pack_WVpQzT (0 B),
  tmp_pack_442j5j (205 MB), tmp_pack_9PeVTH (151 MB), tmp_pack_R1CWmn (90 MB),
  tmp_obj_dojDc4 (50 MB) — ~496 MB total. .git 4.1 GB → 3.7 GB.
  Verified after: `git count-objects` garbage 0, `git fsck --no-dangling`
  exit 0, repo healthy. Logged to ~/workspace/agent-ops/disk-cleanup-log.md.
  TOTAL FREED BY THIS PASS: ~0.5 GB.
- Everything else checked and BLOCKED, with reasons (same findings as the
  disk-space-guardian's last three runs): all top consumers are active Nov 12–14
  lane work; the +7d old bulk is store-UNVERIFIED (cannot delete without a store
  — TeraBox API down, offload tools archived); game files never touched;
  .DO_NOT_DELETE markers (6) respected; in-flight renders/waiters untouched.
  The disk is full of live work. Repo-first stops the NEXT 100 GB of staging
  piles; it does not delete the current live work, and it must not.

## 7. Sources
- git partial clone / sparse checkout: git documentation concepts as summarized
  in tools.wyattau.com "Sparse Checkout and Partial Clone" and agentechip.com
  "Git Partial Clone and Sparse Checkout" (cone mode default since 2.37,
  blobless `--filter=blob:none`, treeless `--filter=tree:0`, combined-clone
  benchmarks: Linux 847 s/6.7 GB → 145 s/1.8 GB).
- GitHub Codespaces free tier: GitHub pricing/billing docs via multiple
  2026-10/11 sources — 120 core-hours + 15 GB-month/month, personal accounts
  only, $0.18/h 2-core beyond, $0.07/GB-month storage, blocked (not billed)
  without a payment method.
- Git LFS limits: GitHub docs via 2026-09/11 sources — Free/Pro 10 GiB storage
  + 10 GiB bandwidth/month, max file 2 GiB, $0.07/GiB-month + $0.0875/GiB,
  $0 spending limit blocks on crossing.
- Plain-git limits: GitHub docs — 50 MB warning, 100 MB hard block, 2 GiB
  single-push ceiling, repo recommended <1 GB, strongly <5 GB, 10 GB max.
- Releases: 2 GB/file, no LFS quota (GitHub docs).
- rclone mount limits: dev.to "rclone mount vs rclone bisync" (never point git
  or a compiler at a mount; 50–150 ms per metadata op; Drive 10 tps rate limit)
  and fast.io "How to Rclone Mount Google Drive with VFS Cache".
- This VM's numbers: measured live 2026-11-14 (see §2); disk audit from the
  disk-space-guardian runs in ~/workspace/agent-ops/disk-cleanup-log.md
  (13:24/13:34/13:47 CT) and `gh api repos/mhvnsnt/dream-girl`.
