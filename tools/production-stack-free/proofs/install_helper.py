# install_helper.py — (recreated 2026-11-14 by Worker A, 2nd resume)
# The original lived at _anime-rig-pullin-20261114/proofs/install_helper.py and was
# removed by the 2026-11-14 disk-stage lane (proofs/ was byte-identical to branch
# tools/anime-rig-pullin except proof_p9_coa.py). This is a fresh implementation
# of the same two-function API the proof scripts import:
#   install_zip(filepath) -> kind string ("extension" | "legacy" | ...)
#   enable_mod(module_name) -> bool (addon present in preferences after enable)
# Blender 5.2.4: extension zips (blender_manifest.toml inside) install via
# bpy.ops.extensions.package_install_files(repo='user_default'); legacy add-on
# zips install via bpy.ops.preferences.addon_install. Both paths are tried
# with runtime introspection of the operator's properties so no kwarg is
# guessed blindly.
import bpy, os, zipfile, addon_utils

def _op_kwargs(op, wanted):
    """Return only the kwargs the operator actually accepts."""
    try:
        props = op.get_rna_type().properties
        names = set(props.keys())
    except Exception:
        names = set()
    return {k: v for k, v in wanted.items() if k in names}

def _is_extension_zip(path):
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
        return any(n.endswith("blender_manifest.toml") for n in names)
    except Exception:
        return False

def _extension_id(path):
    """Manifest id of an extension zip, or None."""
    try:
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.endswith("blender_manifest.toml"):
                    import re
                    m = re.search(r'(?m)^id\s*=\s*"([^"]+)"', z.read(n).decode())
                    return m.group(1) if m else None
    except Exception:
        pass
    return None

def install_zip(path):
    print(f"[install_helper] install_zip: {path} ({os.path.getsize(path)} bytes)", flush=True)
    if _is_extension_zip(path):
        # Skip re-install when the extension is already on disk: the
        # package_install_files path takes a repo lock and re-copies, and
        # on the quota-wall VM that lock write (Errno 122) kills a run
        # that has nothing to install (A5 run 3, 2026-11-15). Idempotent.
        ext_id = _extension_id(path)
        if ext_id:
            dest = os.path.join(os.path.expanduser("~/.config/blender/5.2/extensions/user_default"), ext_id, "blender_manifest.toml")
            if os.path.isfile(dest):
                print(f"[install_helper] extension {ext_id} already installed, skipping", flush=True)
                return "extension"
        op = bpy.ops.extensions.package_install_files
        kwargs = _op_kwargs(op, {"filepath": path, "repo": "user_default",
                                 "enable_on_install": True})
        print(f"[install_helper] extension install kwargs: {kwargs}", flush=True)
        try:
            op(**kwargs)
            print("[install_helper] extension install ok", flush=True)
            return "extension"
        except Exception as e:
            print(f"[install_helper] extension install failed ({e}); trying legacy addon_install", flush=True)
    try:
        bpy.ops.preferences.addon_install(filepath=path)
        print("[install_helper] legacy addon_install ok", flush=True)
        return "legacy"
    except Exception as e:
        print(f"[install_helper] legacy addon_install failed: {e}", flush=True)
        raise

def _addon_present(name):
    prefs = bpy.context.preferences.addons
    if name in prefs:
        return True
    for mod in prefs:
        if mod.module == name or mod.module.endswith("." + name) or mod.module == "bl_ext.user_default." + name:
            return True
    return False

def enable_mod(name):
    """Enable by module name; tries plain, bl_ext.user_default.<name>, and the
    extensions package_enable op. Returns True iff the addon is in preferences."""
    candidates = [name, "bl_ext.user_default." + name]
    for cand in candidates:
        try:
            bpy.ops.preferences.addon_enable(module=cand)
            print(f"[install_helper] addon_enable ok: {cand}", flush=True)
        except Exception as e:
            print(f"[install_helper] addon_enable {cand} failed: {e}", flush=True)
        if _addon_present(name):
            return True
    # extension-style enable fallback
    try:
        op = bpy.ops.extensions.package_enable
        kwargs = _op_kwargs(op, {"repo": "user_default", "pkg_id": name})
        op(**kwargs)
        print(f"[install_helper] extensions.package_enable ok: {kwargs}", flush=True)
    except Exception as e:
        print(f"[install_helper] extensions.package_enable failed: {e}", flush=True)
    ok = _addon_present(name)
    print(f"[install_helper] enable_mod({name}) -> {ok}", flush=True)
    return ok
