# Shared install helper for proof scripts (Blender 5.2.4).
# Install order per zip:
#   1. Extension zips (contain blender_manifest.toml) -> Extensions system
#      with repo='user_default'. THE KEY FIX: package_install_files defaults
#      to repo='' ("Repository not set" under --factory-startup); passing
#      repo='user_default' installs + enables correctly. Verified 2026-11-14
#      with Cats NeoNeko 5.3.1.0 (installed, registered, "Unloaded CATS"
#      printed at quit). The Extensions install also handles bundled wheels
#      from the manifest (e.g. Cats' opencc wheel).
#   2. Legacy add-on zips -> addon_install.
#   3. Last resort -> MANUAL extraction into extensions/user_default/<id>
#      (manifest zips) or scripts/addons/<id> (legacy), then addon_enable.
#      NOTE: manifest-only extensions have NO bl_info, so the legacy
#      addon_utils.modules() scan never lists them — check enablement via
#      bpy.context.preferences.addons or the extension's own operators, not
#      via the modules scan.
# Import from a proof script with:
#   import sys, os
#   sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
#   from install_helper import install_zip, enable_mod
import bpy, zipfile, os, re, shutil, addon_utils

def _log(m):
    print("[INSTALL]", m, flush=True)

def _manifest_id(path):
    try:
        with zipfile.ZipFile(path) as z:
            names = [n for n in z.namelist() if n.endswith("blender_manifest.toml")]
            if not names:
                return None
            manifest = z.read(names[0]).decode()
        m = re.search(r'^id\s*=\s*"([^"]+)"', manifest, re.M)
        return m.group(1) if m else None
    except Exception:
        return None

def _manual_extract(path, mod_id, is_ext):
    if is_ext:
        base = os.path.join(os.path.dirname(bpy.utils.script_path_user()), "extensions", "user_default")
    else:
        base = os.path.join(bpy.utils.script_path_user(), "addons")
    target = os.path.join(base, mod_id)
    if os.path.isdir(target):
        shutil.rmtree(target)
    os.makedirs(target, exist_ok=True)
    with zipfile.ZipFile(path) as z:
        z.extractall(target)
    entries = os.listdir(target)
    if len(entries) == 1 and os.path.isdir(os.path.join(target, entries[0])) \
            and not os.path.exists(os.path.join(target, "__init__.py")):
        inner = os.path.join(target, entries[0])
        for e in os.listdir(inner):
            shutil.move(os.path.join(inner, e), os.path.join(target, e))
        os.rmdir(inner)
    _log(f"manual extract OK: {os.path.basename(path)} -> {target}")
    addon_utils.modules(refresh=True)
    return target

def install_zip(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
    is_ext = any(n.endswith("blender_manifest.toml") for n in names)
    if is_ext:
        try:
            bpy.ops.extensions.package_install_files(filepath=path, repo='user_default')
            _log(f"extension install OK (repo=user_default): {os.path.basename(path)}")
            return "extension"
        except Exception as e:
            _log(f"extensions install failed ({e}); trying addon_install")
    try:
        bpy.ops.preferences.addon_install(filepath=path)
        _log(f"legacy install OK: {os.path.basename(path)}")
        return "legacy"
    except Exception as e:
        _log(f"addon_install failed ({e}); trying manual extraction")
    mod_id = _manifest_id(path)
    if not mod_id:
        base = os.path.basename(path)
        mod_id = re.sub(r'[-.]?v?\d+(\.\d+)*.*\.zip$', '', base).replace('-', '_')
    _manual_extract(path, mod_id, is_ext)
    return "extracted"

def enable_mod(mod):
    # Extensions register as 'bl_ext.user_default.<id>'; legacy add-ons as
    # '<id>'. Try both names, then check the preferences record either way.
    candidates = [mod, 'bl_ext.user_default.' + mod]
    for cand in candidates:
        try:
            bpy.ops.preferences.addon_enable(module=cand)
            _log(f"enabled: {cand}")
            return True
        except Exception as e:
            _log(f"addon_enable {cand} failed: {e}")
    if any(a.module in candidates for a in bpy.context.preferences.addons):
        _log(f"already enabled (preferences record): {mod}")
        return True
    _log(f"enable {mod}: no preferences record — treat as NOT enabled")
    return False
