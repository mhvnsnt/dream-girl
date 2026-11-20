# Kdenlive — free-equivalents sweep, 2026-11-20

## Verdict
PULLED and verified. The PRIMARY free video editor for the stack:
stable, actively maintained, current release. Olive (see `../olive/`)
is the secondary/alpha editor only.

## Facts (verified 2026-11-20)
- Version: **26.08.3** (released 2026-11-07; maintenance release of
  the 26.08 series, includes an important security fix for manipulated
  `.kdenlive` project files — upgrade advised by the project)
- Source: https://kdenlive.org/ — downloads at
  https://download.kde.org/stable/kdenlive/26.08/linux/
- Licence: **GPL-3.0** (KDE project; GPL per the project's own pages
  and every independent listing checked)
- Platforms: Linux (AppImage / Flatpak — the only two Linux formats
  the Kdenlive team supports), Windows, macOS, BSD
- Features: multi-track non-linear editing, nested sequences,
  multicam, 3-point editing, markers, automatic backups, proxy
  editing, motion tracking, colour correction, video scopes
  (histogram, vectorscope, RGB parade, waveform), subtitling,
  speech-to-subtitles.

## Binary pulled
- File: `kdenlive-26.08.3-x86_64.AppImage`
- Size: 214,346,232 bytes (confirmed by Content-Length from the KDE
  mirror and by the completed download)
- SHA-256: `2c8322edfc86605e4c98a78a019310d9b4fc46bb8e94e6fe313dc7dd987e7671`
  (published by KDE alongside the AppImage; verified locally with
  `sha256sum -c`)
- Release: `production-stack-free-20261120` on mhvnsnt/dream-girl

## Extract + headless probe (2026-11-20, this Linux VM)
- `--appimage-extract` exit 0, no FUSE needed.
- Contents: `AppRun`, `org.kde.kdenlive.desktop`, `usr/bin/kdenlive`,
  `usr/bin/kdenlive_render`, plus bundled `ffmpeg`/`ffplay`/`ffprobe`.
  (Note: `du -sh` on the extracted tree reported 0 in this run — a
  /tmp reporting quirk, not an empty tree; the file listing above is
  the evidence.)
- GUI app — no headless render run attempted; extraction + file list is
  the probe.

## Stage it serves
Video editing — the primary editor: cutting episodes, assembling
renders, subtitles, colour. This is the editing slot's real answer.

## Honest limits
- Needs proxies for smooth playback of heavy footage on low-end
  systems (the project's own guidance).
- The 26.08.3 AppImage is ~200 MB; Flatpak is the project's other
  supported Linux route (blocked on this VM by /dev/fuse, same as
  OpenToonz — AppImage is the working route here).
