# BROWSER-QUEUE — Septabee + Scriptboard downloads

Lane: septabee-scriptboard, 2026-11-20. Both binaries are BROWSER-GATED:
direct pulls from this VM are blocked (exact errors in the per-tool docs).
A live-browser run must fetch them; this file is the exact ask.

## 1. Septabee (Linux) — https://septabee.nekoweb.org

- Open the official site in the live browser. WARNING: the site
  autoplays music and hides the click zone ("like it's 1994") — the
  download is a clickable area on the canvas page.
- What to confirm/download:
  - Linux build, current version **B31 TEST** (`B_T31`):
    `https://downloads.septabee.com/SEPTABEE_DOWNLOADS/septabee_linux_B_T31.7z`
  - Also grab the offline build if offered:
    `https://downloads.septabee.com/SEPTABEE_DOWNLOADS/septabee_linux_B_T31_offline.7z`
- Record: exact file name, byte size, sha256 of EACH file.
- Expected sha256 (from the community Nix pin — must match):
  - online: `c9a30f68a0b56677608982aa258928d7dc17a3c2f7be8f8e721ae34d62cf0a05`
  - offline: `49b834c8309835250ee1a89c11359896976962dc21e6127a6e35b7fcaa68fa1c`
- If the site now shows a NEWER version than B31, download that instead
  and record its version + hashes; do not force B31.
- If the download still fails in the live browser, record the exact
  error + date and report back — do not fake it.
- Stage: upload verified `.7z` file(s) to GitHub Release
  `production-stack-free-20261120` in repo `mhvnsnt/dream-girl`
  (create the release if missing), size + sha256 in the notes; update
  `tools/production-stack-free/septabee/README.md` with landed size/hash.

## 2. Scriptboard (Windows) — https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app

- Open the itch page in the live browser, scroll to the Files section,
  download the Windows build (v1.0.2).
- Record: EXACT file name, byte size, sha256. All three are currently
  UNKNOWN — the text fetch shows an empty Files section.
- Note: the build is unsigned (Windows SmartScreen will warn); the dev
  suggests VirusTotal verification. No account needed.
- Scriptboard is WINDOWS ONLY — no Linux build exists. Download the
  Windows build for the record even though the VM cannot run it.
- Stage: upload the verified file to the same GitHub Release
  `production-stack-free-20261120` (`mhvnsnt/dream-girl`), size + sha256
  in the notes; update
  `tools/production-stack-free/scriptboard/README.md` with file
  name / size / hash.
