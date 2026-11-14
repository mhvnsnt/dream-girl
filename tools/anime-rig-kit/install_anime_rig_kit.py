# install_anime_rig_kit.py — Dream Girl Anime Rig Kit installer
#
# Installs every add-on zip in tools/anime-rig-kit/ into Blender and enables
# them, plus the bundled Rigify add-on. Run from Blender's Scripting
# workspace, or headless:
#
#   blender -b --python install_anime_rig_kit.py -- /path/to/tools/anime-rig-kit
#
# If no path is given it looks next to this script (kit root).
#
# STATUS: UNTESTED. No Blender was available where this was written, so this
# script has never been executed. If it fails, install from disk manually
# (Preferences -> Extensions -> Install from Disk, one zip at a time) and
# report the failure — do not hand-patch it silently.
#
# How it works: for each .zip it reads blender_manifest.toml for the
# extension id, or falls back to the top-level folder name for legacy
# add-ons, then calls addon_install + addon_enable with that module name.
# Every step is best-effort: failures are collected and printed, never fatal,
# so one bad add-on cannot block the rest.

import os
import re
import sys
import zipfile

# Add-on zips to install, in order. (Release assets — Rhubarb, Rigby2D,
# MB-Lab, MPFB2, Rain — are NOT add-on zips and are not installed here;
# see PULLIN-CATALOG.md for those.)
ADDON_ZIPS = [
    # cat1 — 2D rig / Grease Pencil
    "cat1-2d-rig/coa-tools2/coa_tools2.zip",
    "cat1-2d-rig/bluik-main.tar.gz",  # tarball, NOT a zip — handled below
    "cat1-2d-rig/sakugagp/SakugaGP_Manager_5.0-v1.1.zip",
    "cat1-2d-rig/sakugagp/SakugaGP_Camera_5.0-v1.1.zip",
    "cat1-2d-rig/sakugagp/SakugaGP_Exporter_5.0-v2.1.zip",
    "cat1-2d-rig/sakugagp/SakugaGP_ExtraTools_5.0-v1.zip",
    "cat1-2d-rig/sakugagp/SakugaGP_Extras_5.0-v1.2.zip",
    "cat1-2d-rig/sakugagp/SakugaGP_BrushSizes_5.0-v2.zip",
    "cat1-2d-rig/sakugagp/SakugaGP_Stamps_5.0-v2.1.zip",
    "cat1-2d-rig/gp-tween/add-on-gp-tween-v2.4.0.zip",
    "cat1-2d-rig/grease-pencil-tools/add-on-grease-pencil-tools-v2.3.1.zip",
    # cat2 — 3D anime look
    "cat2-3d-anime-look/add-on-paperzhu-animehelper-extension-v2.5.0.zip",
    "cat2-3d-anime-look/add-on-mmd-tools-v4.5.14.zip",
    "cat2-3d-anime-look/add-on-mixamo-rig-v1.2.3.zip",
    "cat2-3d-anime-look/malt/BlenderMalt-Linux.zip",
    "cat2-3d-anime-look/mochitoon/mochitoon-0.3.3.zip",
    "cat2-3d-anime-look/painterly-25d/painterly_25d-1.1.1.zip",
    "cat2-3d-anime-look/senga-sketch/senga_sketch-1.0.0.zip",
    "cat2-3d-anime-look/kirapaint/kirapaint-0.2.0.zip",
    # cat3 — slight movement
    "cat3-slight-movement/wiggle-2-rtx/add-on-wiggle-2-v2.4.0.zip",
    "cat3-slight-movement/wiggle-bones/add-on-wiggle-bones-v1.1.2.zip",
    "cat3-slight-movement/jiggle-physics/add-on-jiggle-physics-v4.5.3.zip",
    "cat3-slight-movement/ext/exea-jiggle-v1.1.0.zip",
    "cat3-slight-movement/easeit/add-on-easeit-v2.0.3.zip",
    "cat3-slight-movement/anim-auto-offset/add-on-anim-auto-offset-v1.5.0.zip",
    "cat3-slight-movement/ext/editable-motion-paths-v2.0.5.zip",
    "cat3-slight-movement/dynamic-skinning/add-on-dynamic-skinning-v0.1.2.zip",
    # cat4 — character creation
    "cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-Extension-4_10_5.zip",
    "cat4-character-creation/cats-blender-plugin/cats_blender_plugin-5.3.1.0.zip",
    "cat4-character-creation/charmorph/CharMorph-v0.4.0-3.zip",
]

# Known-risk items: attempted anyway, failures expected on some Blender
# versions. See PULLIN-CATALOG.md for what to do when one fails.
# REMOVED 2026-11-14: AnimAide 1.0.39 — PROVED FAILED on Blender 5.2.4 (P15):
# the folder name animaide-1_0_39 has dashes, so it cannot import as a Python
# module. Dropped from the kit; EaseIt + Animation Auto Offset cover the job.
KNOWN_RISKS = {
    "cat4-character-creation/charmorph/CharMorph-v0.4.0-3.zip":
        "declares Blender 4.4 only; PROVED to install+enable on 5.2.4 (P4). "
        "Full character creation from its bases not yet tested — fall back "
        "to MPFB2 if creation fails, do not hand-patch.",
    "cat3-slight-movement/dynamic-skinning/add-on-dynamic-skinning-v0.1.2.zip":
        "preview-only: no bake yet. Installs fine; do not build a "
        "deliverable on it.",
}


def kit_root():
    argv = sys.argv
    if "--" in argv:
        tail = argv[argv.index("--") + 1:]
        if tail:
            return os.path.abspath(tail[0])
    return os.path.dirname(os.path.abspath(__file__))


def module_name_for_zip(path):
    """Best-effort module/extension id for an add-on zip.

    Extensions (Blender 4.2+) carry blender_manifest.toml with id = "...".
    Legacy add-ons install as the top-level folder (or .py file) name.
    Returns None if nothing can be derived.
    """
    try:
        with zipfile.ZipFile(path) as zf:
            names = zf.namelist()
            for n in names:
                if n.endswith("blender_manifest.toml"):
                    text = zf.read(n).decode("utf-8", "replace")
                    m = re.search(r'(?m)^\s*id\s*=\s*"([^"]+)"', text)
                    if m:
                        return m.group(1)
            tops = set()
            for n in names:
                parts = n.split("/")
                if len(parts) > 1 and parts[0] and not parts[0].startswith("."):
                    tops.add(parts[0])
                elif len(parts) == 1 and n.endswith(".py"):
                    tops.add(n[:-3])
            if len(tops) == 1:
                return tops.pop()
    except Exception as e:  # noqa: BLE001 — report, don't crash
        print("  [warn] could not read %s: %s" % (path, e))
    return None


def main():
    import bpy  # noqa: PLC0415 — Blender-only import, inside main on purpose

    root = kit_root()
    print("Anime Rig Kit installer")
    print("  kit root: %s" % root)
    print("  Blender: %s" % bpy.app.version_string)
    print("  NOTE: this script is UNTESTED — see header. Failures are "
          "reported, not fatal.")
    ok, failed, skipped = [], [], []

    for rel in ADDON_ZIPS:
        path = os.path.join(root, rel)
        if rel.endswith(".tar.gz"):
            print("SKIP (not an installable zip, extract manually): %s" % rel)
            print("  -> Bluik: extract bluik-main.tar.gz, install the "
                  "bluik/ folder as an add-on per cat1 MANIFEST.md.")
            skipped.append(rel)
            continue
        if not os.path.exists(path):
            print("MISSING: %s" % rel)
            failed.append((rel, "file not found"))
            continue
        mod = module_name_for_zip(path)
        risk = KNOWN_RISKS.get(rel)
        print("Installing %s (module: %s)%s" % (
            rel, mod or "?",
            ("  [known risk: %s]" % risk) if risk else ""))
        try:
            bpy.ops.preferences.addon_install(filepath=path, overwrite=True)
            if mod:
                bpy.ops.preferences.addon_enable(module=mod)
            ok.append(rel)
            print("  OK: %s" % rel)
        except Exception as e:  # noqa: BLE001 — one bad add-on must not stop the rest
            failed.append((rel, str(e)))
            print("  FAILED: %s — %s" % (rel, e))

    # Bundled Rigify (ships with Blender).
    try:
        bpy.ops.preferences.addon_enable(module="rigify")
        print("OK: rigify (bundled)")
        ok.append("rigify (bundled)")
    except Exception as e:  # noqa: BLE001
        failed.append(("rigify (bundled)", str(e)))
        print("FAILED: rigify — %s" % e)

    bpy.ops.wm.save_userpref()
    print("")
    print("=== Anime Rig Kit install report ===")
    print("installed+enabled: %d" % len(ok))
    for r in ok:
        print("  OK   %s" % r)
    print("skipped: %d" % len(skipped))
    for r in skipped:
        print("  SKIP %s" % r)
    print("failed: %d" % len(failed))
    for r, why in failed:
        print("  FAIL %s — %s" % (r, why))
    print("")
    print("Next: run the proof queue in PULLIN-CATALOG.md on Blender 5.2.4.")
    print("GP Tween is proof-gated by the owner's no-interpolation rule —")
    print("do not ship its output as finished inbetweens until the owner")
    print("judges it. See README.md.")


if __name__ == "__main__":
    main()
