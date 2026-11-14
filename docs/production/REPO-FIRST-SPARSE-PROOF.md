# Repo-first sparse-clone proof (demo file, 2026-11-14)
This file was written, committed and pushed from a blobless (`--filter=blob:none`)
+ single-branch + cone sparse checkout of mhvnsnt/dream-girl that used 2.6 MB
on disk, versus the 5.5 GB full clone on the same VM. The workflow works end
to end: on-demand blob fetch (`git show main:docs/BIBLE.md`) returned file
contents without a full clone. Demo branch deleted after verification; this
file's commit SHA is recorded in the repo-first-cloud lane checkpoint.
