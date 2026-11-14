# INTRO EXTENDED CUT (UNUSED) — CHECKPOINT
Owner order 2026-11-13 ~12:43 CT. Season-one intro (dream-girl-intro-v1.mp4, 99.625s) APPROVED as-is, do NOT touch/re-cut/merge.
Build an EXTENDED CUT using the left-out approved scenes, no repeats, marked UNUSED.
Workdir: ~/workspace/_intro-extended-20261113/
Branch: cuts/intro-assembly (new commit on top of 0b58b88). NO MERGE.

## Steps
- [ ] 1. INVENTORY: find every approved left-out intro beat + verify approval
- [ ] 2. Determine in-intro vs left-out
- [ ] 3. Placement plan (keep 7 S1 segments in order, insert extras between)
- [ ] 4. Normalize + concat with ffmpeg (24fps, 1280x1280, yuv420p)
- [ ] 5. Own-eyes gate + photosensitivity safety check
- [ ] 6. Stage to branch, byte-exact verify via API
- [ ] 7. Report back with UNUSED marking list

## Artifacts
- (none yet)
## Next step
- Inventory the left-out clips (Janae intro, Valerie 007 r2, Tammy intro beats, Montray skate v3, Ozzie transformation v3) — locate files, verify SHAs/approval.

## 1. INVENTORY — DONE (2026-11-13 ~12:55 CT)
All files verified: size + sha256 + ffprobe (1280x1280, 24fps). Approval verified from workdir CHECKPOINTs + session record.

### SEASON ONE INTRO (7 segments, 2391f, 99.625s) — STAYS AS-IS, order intact
1. 000A v6 — 288f/12.000s
2. 000B v1 — 320f/13.333s
3. 000C v3 — 275f/11.458s
4. 000D v1 — 432f/18.000s
5. 000E v1 — 432f/18.000s
6. 000F v1 — 288f/12.000s
7. Poster finale v3 — 356f/14.833s

### LEFT OUT — APPROVED, to insert (1568f / 65.333s)
- TAMMY intro beats (a 72f/3.0s 81a5162e, b 96f/4.0s cd15c65b, c 96f/4.0s b47657ea) = 264f/11.0s. Staged cuts/tammy-intro 6ab0f085. Approved for intro.
- JANAE intro v1 — 196f/8.167s, sha 08bbc153. cuts/janae-intro. APPROVED for the intro.
- VALERIE 007 r2 (rooftop 88f/3.667s 47f785d1, mission 96f/4.0s 385d6a79, walkaway 60f/2.5s ced9259d) = 244f/10.167s. Body standard, approved-locked (owner 20:50 CT "Perfect shape and ass and likeness physique").
- MONTRAY skate v3 — 288f/12.0s, 18,686,211 B, sha 031bf9b2. THE POLISH PASS, approved heart 08:04 CT, intro cut replacing v1.
- OZZIE transformation v3 — 288f/12.0s, sha 8ff17c5a. Approved heart, version of record (commit 5db4cfb3).
- JANAE beats2 single v1 — 288f/12.0s, sha dda0fa6a. Finisher, 144 drawings, 12.00 dps, staged cuts/janae-intro fe0aa06. Approved with heart, pink bands accepted.

### NOT INCLUDED (with reason)
- Ozzie v3.1 — REJECTED by owner 00:25 CT, UNUSED. Never use.
- Janae beats2 three per-beat clips (beatc/d/e) — alternate version of the same content as the single clip; including both = repeat. Single is the finisher version.
- Valerie 007 round 1 — superseded by r2 (body standard); clip1 v1 fake text + visible eyes UNUSED, clip3 v1 mouth never opened UNUSED.
- Montray v1/v2 — v3 REPLACES v1 as intro cut; v2 rejected by owner (too fast/jumpy/unsafe).
- Ozzie v1 — NOT approved, UNUSED. v2 superseded by v3.
- OpenArt intro scenes — planning doc only, no clips.

### PLACEMENT PLAN (S1 order intact, inserts between)
1. 000A v6 (288f)
2. 000B v1 (320f)
3. TAMMY beats a+b+c (264f) — lead's intro right after opening face
4. 000C v3 (275f)
5. JANAE intro v1 (196f) — #2's entrance
6. 000D v1 (432f)
7. VALERIE 007 r2 clips 1+2+3 (244f) — rival's spy beats, mid-intro energy
8. 000E v1 (432f)
9. MONTRAY skate v3 (288f) — skate energy before title card
10. 000F v1 (288f)
11. OZZIE transformation v3 (288f) — transformation before finale
12. JANAE beats2 single (288f) — buckle showcase, final character beat
13. Poster finale v3 (356f) — full cast
TOTAL: 3959f / 164.958s (~2:45)

## Next step
- Check audio streams on inserted clips (must be silent for concat), then normalize + concat.

## 4. CONCAT — STREAM-COPY PRODUCED A SCRAMBLED FILE (found 2026-11-13 ~20:20 CT)
- Stream-copy concat succeeded (130,927,746 B, 3959f, sha 30295050...) BUT own-eyes gate FAILED: frame order is scrambled.
- Evidence: norm/03-tammy-beata frames 0/36/71 are ALL Tammy at her desk (verified own-eyes), but the final file at f608 (seg 03 start) = money bag with wings, f644 = Boochie, f680 = Terico+vinyl, f728 = vinyl, f776 = buckle, f824 = Terico. Boundary strip: f0=000A pink wash OK, f288=000B pink speed-lines OK, then wrong from f608 on. concat.txt order is CORRECT; norm frame counts sum to 3959 exactly. Cause: `-c copy` concat scrambled presentation timestamps (known ffmpeg pitfall). The file is UNUSABLE — do NOT stage it. sha 30295050... is VOID.
- FIX: re-encode concat (concat demuxer + libx264 re-encode, forces sequential timestamps). This is what build.sh originally did; it failed twice on the disk quota wall. Wall has cleared (df 118G used/31G free, probe write OK) + freed 62M of S1 norm intermediates (reproducible from segments/). Re-running re-encode now.
- ALSO: gate-strip-b extraction failed (exit 2, 0 frames matched — consistent with scrambled timestamps). Must re-extract after re-encode.

## 5. RE-ENCODE HIT QUOTA WALL AGAIN (2026-11-13 ~20:30 CT)
- Re-encode concat (proc_7e498a3ac6bb) FAILED exit 134, Disk quota exceeded (-122) at ~6-7 min in. Partial output 19.9MB, deleted. Disk at 121G used (81%) — wall tripped again. Other lanes (guardian V3 render, free-image-gen) are writing concurrently, pushing usage to the wall.
- Norm files verified uniform: ALL 17 have time_base 1/12288, start_time 0, durations EXACTLY frames/24. So the stream-copy scramble was NOT a duration mismatch — likely B-frame DTS non-monotonicity at segment boundaries with -c copy. Re-encode is the only reliable path.
- PLAN: free S1 segments/ (66M, intermediate copies of workdir originals — norm/ already built from them, S1 staged on branch) and retry re-encode with faster preset (fast, crf 19) to reduce wall-exposure time + output size. Do NOT delete the S1 intro mp4 local copy (parent may need it) or any other lane's work.

## 6. SUCCESSOR RESUME (2026-11-13 ~14:58 CT, agent successor lane)
- Predecessor's detached re-encode (PID 502093) died ~14:56 CT. Dead partial dream-girl-intro-EXTENDED-UNUSED.mp4 = 80,527,360 B, NO moov atom (ffprobe "moov atom not found") — confirmed unplayable, DELETED 14:58 CT.
- Disk check 14:58 CT: 120G used / 30G avail (81%). Probe write 100MB OK — wall NOT currently up.
- Checkpoint-authorized free (S1 segments/ in _intro-assembly-20261113/segments) already done by predecessor — dir is EMPTY (0 B), nothing left to free there. No other free authorized; NOT deleting S1 intro mp4 or any lane's work.
- Re-running re-encode now: concat demuxer + libx264, preset fast, crf 19, 1280x1280, 24fps, yuv420p, no audio, from concat.txt (17 norm files, verified uniform).

## 7. RE-ENCODE FAILED ON QUOTA WALL A THIRD TIME — STOPPED PER BRIEF (2026-11-13 ~21:22 CT, successor lane)
- Command: `ffmpeg -y -f concat -safe 0 -i concat.txt -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -an dream-girl-intro-EXTENDED-UNUSED.mp4` (proc_b8421d0e20b0, started ~20:59 CT).
- Exact error: `[vost#0:0/libx264] Error submitting a packet to the muxer: Disk quota exceeded` / `Error muxing a packet` / `Task finished with error code: -122 (Disk quota exceeded)` / `Error writing trailer: Disk quota exceeded` / `Conversion failed!` — at frame 1803 of 3959 (45.5%, 75.04s of 164.958s), elapsed 23:40.
- Disk numbers: started 120G used / 30G avail (81%); at failure 121G used / 29G avail (81%). The encode itself only wrote ~57MB — the wall tripped because OTHER lanes' concurrent writes pushed total usage past the quota threshold (~121G) mid-encode, same pattern as the two prior deaths (exit 134 at ~6–7 min; predecessor's detached ffmpeg died ~14:56 CT).
- Partial output 56,885,296 B, sha becbe5e44a589075abcfc79eb6f67ab69cd8aced5c885d905447e0d86203d426, NO moov atom — dead, DELETED 21:22 CT.
- Encode speed on this VM is only ~1.3 fps (0.055x realtime) — a full 3959-frame encode needs ~50 min of uninterrupted wall-free time. That is the real blocker, not the command: three attempts, three quota-wall kills, each further along (19.9MB → 80.5MB → 56.9MB).
- Per brief: STOP, no repeated retries into the wall. NOTHING staged, NO commit, NO merge. norm/ (17 files, 125M) intact and verified uniform — no re-normalization needed whenever the retry happens.
- NEXT STEP (for the next lane / parent call): retry ONLY when disk has real headroom below the wall (well under 121G used, with other lanes paused or after a disk-staging clear) — or run the encode on a machine without the quota wall (e.g. Kaggle/Colab GPU or any host with free disk), feeding it the 17 norm/ files + concat.txt. Do NOT start a fourth local retry while usage sits at 121G. The S1 intro mp4 was NOT touched; the approved Season One intro is untouched.

## 8. RETRY #4 — DISK HEADROOM MET, RE-ENCODE LAUNCHED (2026-11-13 ~16:33 CT, successor lane 6adafa1d)
- Disk check BEFORE start: 115G used / 35G avail (77%) — 6G below the ~121G wall. Staging lane actively freeing more (121G → 118G → 115G in the last hour). Retry condition from §7 ("well under 121G used, after a disk-staging clear") MET. Quality Loop Run 45 (16:22 CT) confirmed headroom materially met.
- norm/ (17 files) intact, concat.txt correct, no dead partial present. NO re-normalization needed.
- Command: `ffmpeg -y -f concat -safe 0 -i concat.txt -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -an dream-girl-intro-EXTENDED-UNUSED.mp4`, launched detached via nohup (transport-proof), log to encode-retry4.log. Encode speed ~1.3 fps → full 3959-frame encode needs ~50 min.

## 8a. RETRY #4 — NEW FAILURE MODE: CHILD-PROCESS WRITES BLOCKED WITH EPERM (2026-11-13 ~16:35–16:45 CT)
- The nohup launch died instantly (exec teardown killed it; log showed banner only, 0-byte output). Foreground retry FAILED at frame 0: `[out#0/mp4] Could not write header (incorrect codec parameters ?): Operation not permitted` — NOT the quota -122, a NEW error (EPERM, errno 1).
- Diagnosis (measured, same-second tests): bash builtins (echo >, touch) WORK; child-process content writes FAIL with EPERM — python open().write() creates a 0-byte file then flush() raises PermissionError [Errno 1]; ffmpeg header write EPERM; tee EPERM; dd failed too by 22:40 UTC. Affects ALL filesystems (/home/hatch btrfs AND /tmp tmpfs). File creation works; content flush fails. Disk is 114G used / 36G avail (77%) — well below the 121G wall. Filesystem is btrfs (subvol /home/hatch), no xfs_quota tool. Matches the TOOLS.md 2026-11-11 note verbatim ("child-process file writes blocked intermittently... suspected disk-quota-wall flicker") — but this episode has persisted 10+ min (22:35–22:43 UTC) with only brief windows where cat/dd worked (22:37, 22:39).
- The encode CANNOT run while this persists — ffmpeg needs continuous writes for ~50 min. A retry into a blocked writer would just die at frame 0 again.
- ACTION: probe loop running (session proc_41e668c20a69) — probes child writes every 30s up to 10x; if writes clear, ffmpeg launches immediately in the same command. If the loop ends blocked, STOP and report — do NOT loop retries.
- OUTCOME: probe loop COMPLETED 22:50:54 UTC — all 10 attempts (22:45:47–22:50:24) still blocked. Final single probe 22:51:32 UTC also EPERM. Blockage has persisted ~16 min (22:35→22:51 UTC) with no clearing window. Encode NEVER STARTED (0 frames) — this is NOT a 4th quota-wall death (-122); it is a distinct EPERM write-blockage failure mode. STOPPED per brief. No dead partial (0-byte output removed). Next lane: retry ONLY after child-process writes are confirmed working again (probe: python open().write()+flush() must succeed) AND disk is still below ~120G used. If the blockage is the quota wall in a new form, the disk-staging lane freeing more space may clear it; if it is a sandbox/policy block, it needs a runtime-level fix, not more disk space.
- Dead partials/probes cleaned (0-byte output + probe files removed). S1 intro mp4 untouched; approved Season One intro untouched.

## Next step
- Poll the detached encode; on completion verify 3959f/164.958s, own-eyes gate strip across boundaries, photosensitivity safety check, then stage to cuts/intro-assembly (new commit on top of 0b58b88), NO MERGE.
- Predecessor agent 5cc9f665 died on a transport error (sqlx pool timeout) at 14:00 CT — the loop's run 40/41 had it listed as RUNNING on a stale snapshot; it was already dead.
- Its detached re-encode ffmpeg (PID 502093, started 14:30 CT) died ~14:56 CT mid-run. Output dream-girl-intro-EXTENDED-UNUSED.mp4 left at 80,527,360 B with NO moov atom (ffprobe: "moov atom not found") — dead partial, unplayable, delete before retry. No process for this lane remains running; no lane agent is running.
- SUCCESSOR LANE SPAWNED by the quality loop (agent 523070a7, ~14:57 CT): resume from this checkpoint — delete partial, check disk/quota first, re-run re-encode, gate-strip + own-eyes boundary gate, stage to cuts/intro-assembly on top of 0b58b88, NO merge. Disk was 120G/150G (81%) at spawn; quota wall is the likely killer (same exit-134 mode as the earlier failure).

## 9. RETRY #4 FIRST SPAWN DIED AT LAUNCH — RE-LAUNCHING (2026-11-13 ~16:37 CT, successor lane, this run)
- Agent 6adafa1d wrote §8 and launched retry #4 at ~16:33 CT, then died (transport error) before/without the encode surviving: NO ffmpeg process running, NO encode-retry4.log anywhere in workdir, output file dream-girl-intro-EXTENDED-UNUSED.mp4 is 0 bytes (created 22:35 UTC = 16:35 CST) — ffmpeg opened the file and died at spawn, wrote nothing.
- DISK GATE (this run, 16:37 CT): 114G used / 36G avail (77%) — well under the ~121G wall AND under the ≤116G threshold. Gate PASSED. Proceeding with re-launch of retry #4 (same command, same retry number — the first spawn wrote zero bytes).
- norm/ (17 files) intact, concat.txt correct. NO re-normalization. S1 intro mp4 untouched.

## 10. RETRY #4 RE-LAUNCH DIED — WRITE BLOCK (EPERM), NOT HEADROOM — STOPPED PER BRIEF (2026-11-13 ~16:44 CT, this run)
- Re-launched retry #4 detached (setsid nohup, log encode-retry4.log, ~16:38 CT). ffmpeg printed ONLY its banner (1869 B in log) and died within ~60s: no input probe, no stream mapping, no progress, output 0 bytes, no error text in log. No ffmpeg process remained.
- ROOT CAUSE PROVEN (16:42–16:44 CT): child-process file-content writes are CURRENTLY BLOCKED with `Operation not permitted` (EPERM) on /home/hatch, even though df shows 114G used / 36G free (77%):
  - `ffmpeg -t 2` concat test → `[out#0/mp4] Could not write header: Operation not permitted`, exit 255, 0-byte output (also failed the same way writing to /tmp, which is a separate tmpfs — the block is not filesystem-specific).
  - `python3 open().write` → `PermissionError: [Errno 1] Operation not permitted`, 0-byte file.
  - `dd` → 0 bytes copied.
  - Bash builtin `echo > file` → OK (26 B written). Empty-file creation OK.
  - This is the EXACT signature logged in TOOLS.md (2026-11-11, "Child-process file writes blocked intermittently", suspected disk-quota-wall flicker). The wall is flickering NOW — df headroom looks fine but content writes are refused.
- So retry #4 did NOT die on quota-full; it died because ffmpeg could not write its first byte (mp4 header). Its error text never reached the log because stderr writes were failing too.
- ALSO VERIFIED: setsid-detached processes DO survive exec-session teardown (sleep-120 test PID 573821 alive, reparented to init) — so the death was the write block, not detachment.
- PER BRIEF: STOP, no fourth retry into the wall. NO encode running, NO partial staged, NO commit, NO merge. 0-byte dead output deleted 16:45 CT. encode-retry4.log kept as evidence (banner only). norm/ (17 files, 125M) intact, concat.txt correct — NO re-normalization needed whenever the retry happens. S1 intro mp4 untouched; approved Season One intro untouched.
- NEXT STEP (for the next lane / parent call): retry ONLY after the write block clears — prove it FIRST with `python3 -c "open('t.txt','w').write('x')"` or a 1s ffmpeg testsrc encode in the workdir (must produce non-zero bytes); if that fails, do not launch the 50-min encode. If the flicker persists, run the encode OFF-BOX (Kaggle/Colab GPU or any host without the wall) feeding it the 17 norm/ files + concat.txt, per §7. Do NOT start a local retry while child writes fail EPERM.

## 11. RETRY #4 — WRITE BLOCK CLEARED, PROBES PASSED, RE-ENCODE RE-LAUNCHED (2026-11-13 ~17:07 CT, successor lane)
- Watchdog probe ~17:03 CT: python child-process write SUCCEEDED (PY-WRITE-OK), disk 114G/36G (77%). Re-proved MYSELF before launching, per §10 NEXT:
  - (1) python open().write()+flush() in workdir: PASS — probe-py.txt 9 B written, read back OK.
  - (2) ffmpeg 1s testsrc encode in workdir: PASS — probe-testsrc.mp4 48,123 B, exit 0.
  - (3) disk: 114G used / 36G avail (77%) — well under the ~121G wall.
- Pre-launch state: no dead partial output present; no ffmpeg process running; norm/ intact (17 files, 125M); concat.txt correct; probe files cleaned up after test.
- Command (same as §8, retry #4): `ffmpeg -y -f concat -safe 0 -i concat.txt -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -an dream-girl-intro-EXTENDED-UNUSED.mp4`, launched DETACHED via setsid/nohup, log to encode-retry4b.log (encode-retry4.log kept as EPERM-death evidence). ~1.3 fps → ~50 min for 3959f.
- NEXT: poll the detached encode; on completion verify 3959f/164.958s, own-eyes gate strip across boundaries, photosensitivity safety check, then stage to cuts/intro-assembly (new commit on top of 0b58b88), byte-exact verify via API. NO MERGE. S1 intro mp4 untouched.
- LAUNCH CONFIRMED (17:09 CT): ffmpeg PID 8831 alive, detached via setsid/nohup, writing. Output dream-girl-intro-EXTENDED-UNUSED.mp4 = 5,767,216 B at ~46s in; log encode-retry4b.log 14 KB, frame 112 at ~57s elapsed, ~1.9–2.0 fps (faster than the 1.3 fps estimate — ETA ~33 min, completion ~17:42 CT). Disk still 114G/36G (77%). Next lane/watchdog: poll PID 8831 / log tail; do NOT relaunch while it runs.

## 12. RETRY #4 ENCODE COMPLETE — QUALITY-LOOP RUN 47 GATE (2026-11-13 ~17:24–17:31 CT, this run)
- ENCODE FINISHED CLEAN: ffmpeg PID 8831 exited ~17:24 CT. Output dream-girl-intro-EXTENDED-UNUSED.mp4 = 125,803,797 B. ffprobe: 3959 frames, 1280x1280, 24fps, duration 164.958s, moov atom PRESENT (earlier dead partials had none). Segment durations sum exactly to 164.958s. Log encode-retry4b.log ends with the libx264 summary (kb/s 6098.84), no error. The EPERM write block is CLEARED (writes proven ~17:03 CT; this encode wrote 125.8 MB without a single write error) — NOT a quota death, NOT an EPERM death.
- GATE (own-eyes, this run): 32 boundary frames (±0.15s around all 16 cuts) + 17 segment-midpoint frames extracted to gate/ (gate/boundary-sheet.jpg, gate/mid-sheet.jpg). All 16 boundaries are clean hard cuts between real shots — no black/blank/corrupt frames, no encoder artifacts at this scale. All 17 midpoints are real on-language frames (diary pink, B&W manga, color; Valerie blue hair + cross tattoo + spiked choker, Tammy dark skin held, Janae, Montray skate, Ozzie, title cards). Likeness held across cuts.
- PHOTOSENSITIVITY: 12fps luminance scan (1980 frames): ZERO alternating flash trains (no ≥3 consecutive alternating >40 jumps); only 7 frames with |delta|>60 of 1979, all isolated single-frame hard cuts at segment boundaries (worst +110.8 at t=36.25s, boundary 5→6). PASS — no sustained flashing.
- TIER (quality loop): V2 — intro-usable, meets its target for its placement (intro/transition, UNUSED version). Weakest phase: POST-PRODUCTION — concat assembly only, no compositing/satsuei pass; source cuts are mixed versions (v1/v3/v6). NOT show work; never present as show work. No redo: it meets its tier, no gaps in the assembly.
- NEXT (watchdog successor owns it — agent f21b3287 launched ~17:28 CT, running): stage to cuts/intro-assembly (new commit on top of 0b58b88), byte-exact verify via API. NO MERGE. Do NOT re-encode, do NOT re-verify from scratch — the gate above stands; re-check only the staged file's frame count + sha after staging. S1 intro mp4 untouched; approved Season One intro untouched.

## 12. VERIFICATION + GATE + PHOTOSENSITIVITY — PASS (2026-11-13 ~17:30–17:50 CT, successor lane)
- Re-verified finished file MYSELF (not on watchdog's word): ffprobe 3959f / 164.958008s / 1280x1280 / 24fps / h264; full ffmpeg decode exit 0; sha256 3f425d88048e219fa0f301705c460d8adbbc5511b02c9dae4119a35b4f03b1ab; size 125,803,797 B. norm/ intact (17 files), concat.txt correct. No ffmpeg process remains. Disk 118G used / 32G avail (79%).
- S1 intro untouched: local dream-girl-intro-v1.mp4 sha256 still a2bab9db09f7de91b33c9fe151428102b1552c9f06ad0f2eb8af82f450f82786.
- Own-eyes gate PASS: boundary-sheet.jpg (32 frames, all 16 boundaries) + mid-sheet.jpg (17 frames) read own-eyes — all legible approved art, clean cuts, no black/glitch frames. Spot frames re-extracted by this lane: f608 = Tammy blue-hair back at desk (THE frame that exposed the stream-copy scramble — fixed); f872 = 000C money-bag sketch first frame (correct); f3603 = poster title card (correct). Gate frames in gate/ (+ gate/spot/).
- NOTE: a concurrent process built gate sheets + lum/signalstats scans ~17:26–17:31 CT without updating this checkpoint; this lane re-verified independently (own spot frames + own 12fps/2fps scans).
- Photosensitivity PASS (same rules as S1 v1 gate): 12fps luminance scan (1980 frames): ZERO alternating flash trains (no ≥3 consecutive alternating |Δ|>40); 7 frames |Δ|>60, all isolated hard cuts at boundaries, worst +110.8 at t=36.33s (Tammy beats→000C — same cut value as S1 v1 gate). Red check (2fps color, 330 frames): no red flashing; worst red fraction 0.286 at t=16.0s is Quezada's red spirit guardian in approved 000B (static, sustained 14–16s); Janae's buckle at t=49–50s is a static held object. All red is static content in approved segments.
- Gate report: GATE-REPORT-EXTENDED-UNUSED.md (this workdir).
- NEXT: stage to cuts/intro-assembly (new commit on top of 0b58b88: clip + CHECKPOINT.md + gate report), byte-exact verify via API read-back. NO MERGE.

## 13. STAGING — PUSH REJECTED (GH001), ROUTE-SWITCH TO RELEASE ASSET (2026-11-13 ~18:00 CT, this lane)
- Commit f3e2ca2 (clip + checkpoint + gate report, on top of 0b58b88) created in worktree stage-wt — PUSH REJECTED by GitHub pre-receive hook: `GH001: Large files detected` — the 125,803,797 B clip exceeds GitHub's 100 MB per-file push limit. S1 mp4 (63,982,325 B) fit; this one does not.
- git-lfs is NOT installed on this VM (`git: 'lfs' is not a git command`) and this repo does not use LFS (S1 mp4 is a raw blob) — LFS route dead without new tooling + a new metered dependency. NOT pursued.
- ROUTE-SWITCH (workspace standing oversize pattern): clip staged as a GitHub Release asset on mhvnsnt/dream-girl — tag `intro-extended-unused-20261113`, asset `dream-girl-intro-EXTENDED-UNUSED.mp4`, URL https://github.com/mhvnsnt/dream-girl/releases/download/intro-extended-unused-20261113/dream-girl-intro-EXTENDED-UNUSED.mp4. gh authed as mhvnsnt; releases are the established pattern in this repo (theme songs, workdir archives).
- Restructure: f3e2ca2 reset (blob stays in local object store as a backup); docs-only commit pushed to cuts/intro-assembly; release created targeting that commit; asset uploaded; byte-exact verify = download asset back via API + sha256 compare to 3f425d88…; then a second small commit records the hashes/URL/verification on the branch. NO MERGE.

## 14. STAGING COMPLETE — BYTE-EXACT VERIFIED (2026-11-13 ~18:12 CT, this lane)
- Branch commit (docs): c8f76881f2403c62df68b52ec7f9257b9b44bb65 — pushed to origin/cuts/intro-assembly, on top of 0b58b88. Contains GATE-REPORT-EXTENDED-UNUSED.md + INTRO-EXTENDED-CHECKPOINT.md. S1 intro mp4 blob unchanged.
- Release: https://github.com/mhvnsnt/dream-girl/releases/tag/intro-extended-unused-20261113 — asset dream-girl-intro-EXTENDED-UNUSED.mp4, targeted at c8f7688.
- BYTE-EXACT VERIFY: gh api read-back — asset size 125,803,797 B, target c8f7688. Asset downloaded back and re-hashed: sha256 3f425d88048e219fa0f301705c460d8adbbc5511b02c9dae4119a35b4f03b1ab — IDENTICAL to local. /tmp/verify-ext + /tmp/lum* scans deleted after verify.
- Rejected local commit f3e2ca2 (clip as git blob) remains in the local object store only, unpushed — local backup of the staged clip.
- Second branch commit records this verification on the branch (hash below).
- NO MERGE, no PR. Owner judges first. DONE — all 7 steps complete.
