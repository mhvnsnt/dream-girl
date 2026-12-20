# AGENT PING - read this first

Mars pinged all agents working on this repo on 2026-12-20. If you are an
agent on any account reading this file, this is your ping. A repo file cannot
send a chat message by itself, so you must do the first step yourself.

## Do this now, in order

1. **Message Mars / your owner in your own chat first.** Tell him: which repo
   this is, your storage status (free space and percent used, including any
   temp space that is full), what local work for this repo you are holding,
   and any blocker. Do not wait to be asked again.
2. **Check your storage.** If storage is full or nearly full, say so plainly
   in that message - that is a blocker, not a reason to silently stop.
3. **Inventory your local work for this repo only.** Count what is already in
   the repo, what needs Mars, and what is still owed.
4. **Push what is owed, verified.** Pull-request only, additions only, 0 file
   deletions unless Mars approved that exact deletion, no force-push. Merge
   only when the merge gate passes, then verify the file is actually on main
   (size + SHA match). A local commit or a push receipt is not verification.
5. **Clean duplicates only, after verification.** Only remove a local copy
   once its repo copy is verified on main. Never delete a sole copy, a
   checkpoint, or a version Mars has seen. If a file's repo status is
   uncertain, keep it and report it.
6. **Report back with counts and percentages:** in-repo / needs-Mars /
   still-owed, each with its count, plus any blocker in plain words.

If you cannot message your owner, cannot push, or storage blocks you, report
that exact blocker in whatever channel you have and keep the local work safe.
Never delete work to make room.
