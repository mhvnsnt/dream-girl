# LIVE STUDIO — headed Blender startup.
# Runs INSIDE the GUI Blender (blender --python studio_startup.py).
# NOTE: --python scripts run BEFORE the first window/screen exists, so
# bpy.context.screen is None here. File open + memory diet run now; ALL
# screen work (framing, shading, layout split, driver) is deferred to a
# timer that retries until the screen exists.
# Opens the Tammy live copy, frames the rig, sets a light memory diet,
# builds the studio layout (big 3D viewport + image editor for renders),
# and starts the job driver: lanes submit render/modeling jobs as JSON,
# the GUI executes them in-process (bpy) — the agent drives the SAME headed
# Blender the owner watches (the futrx/Hermes pattern).
import bpy, os, json, time, traceback

WORK = "/home/hatch/workspace/_live-studio-20261114/work"
JOBS = os.path.join(WORK, "jobs")
os.makedirs(JOBS, exist_ok=True)
BLEND = "/home/hatch/workspace/_tammy-rig-live-20261114/work/tammy_live_copy.blend"
LOG = os.path.join(WORK, "studio_driver.log")

def log(msg):
    line = time.strftime("%H:%M:%S") + " STUDIO: " + msg
    print(line, flush=True)
    try:
        with open(LOG, "a") as f:
            f.write(line + "\n")
    except Exception:
        pass

# ---- open the file (no screen needed) ------------------------------------
bpy.ops.wm.open_mainfile(filepath=BLEND)
log("opened %s, %d objects" % (BLEND, len(bpy.data.objects)))

# ---- memory diet (GUI must stay light so other lanes can still render) ----
try:
    bpy.context.preferences.edit.undo_steps = 16
except Exception as e:
    log("undo_steps: %s" % e)
n_sub = 0
for ob in bpy.data.objects:
    for m in getattr(ob, "modifiers", []):
        if m.type == 'SUBSURF':
            try:
                m.levels = 1  # viewport only; render levels untouched
                n_sub += 1
            except Exception:
                pass
log("viewport subsurf levels -> 1 on %d modifiers" % n_sub)

VIEW_AREA = [None]
jobs_done = [0]

def show_image(path):
    """Display a PNG in the image editor area, if one exists."""
    try:
        img = bpy.data.images.load(path, check_existing=True)
        img.name = os.path.basename(path)
        for area in bpy.context.screen.areas:
            if area.type == 'IMAGE_EDITOR':
                area.spaces[0].image = img
                log("showing %s in image editor" % path)
                return True
    except Exception as e:
        log("show_image %s FAILED: %s" % (path, e))
    return False

def setup_ui():
    """Runs once the screen exists. Returns None when done, float to retry."""
    screen = bpy.context.screen
    if screen is None:
        return 1.0
    try:
        rig = bpy.data.objects.get("TAMMY_rig") or bpy.data.objects.get("TAMMY_body")
        view_area = None
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                view_area = area
                try:
                    area.spaces[0].shading.type = 'SOLID'
                    area.spaces[0].shading.light = 'STUDIO'
                except Exception as e:
                    log("shading: %s" % e)
                break
        VIEW_AREA[0] = view_area
        if rig and view_area:
            try:
                bpy.ops.object.select_all(action='DESELECT')
                rig.select_set(True)
                bpy.context.view_layer.objects.active = rig
                region = next((r for r in view_area.regions if r.type == 'WINDOW'), None)
                with bpy.context.temp_override(area=view_area, region=region):
                    bpy.ops.view3d.view_selected()
                    bpy.ops.view3d.view_orbit(angle=0.45)
                log("framed %s, front 3/4" % rig.name)
            except Exception as e:
                log("frame rig FAILED: %s" % e)
                traceback.print_exc()
        # layout: split main viewport, right side becomes Image Editor
        try:
            areas_before = set(screen.areas)
            with bpy.context.temp_override(area=view_area):
                bpy.ops.screen.area_split(direction='VERTICAL', factor=0.72)
            new_areas = [a for a in screen.areas if a not in areas_before]
            if new_areas:
                new_areas[0].type = 'IMAGE_EDITOR'
                log("layout split: image editor on the right")
            else:
                log("layout split: no new area (keeping default layout)")
        except Exception as e:
            log("layout split FAILED (keeping default layout): %s" % e)
        bpy.app.timers.register(studio_tick, first_interval=3.0)
        log("STUDIO-READY pid=%d jobs_dir=%s" % (os.getpid(), JOBS))
    except Exception as e:
        log("setup_ui FAILED: %s" % e)
        traceback.print_exc()
    return None

def process_job(path):
    with open(path) as f:
        job = json.load(f)
    jid = job.get("id", os.path.basename(path))
    status_path = os.path.join(JOBS, jid + ".status.json")
    def set_status(st, extra=None):
        d = {"id": jid, "status": st, "time": time.strftime("%H:%M:%S")}
        if extra:
            d.update(extra)
        with open(status_path, "w") as f:
            json.dump(d, f)
    set_status("running")
    log("job %s START script=%s" % (jid, job.get("script")))
    t0 = time.time()
    try:
        script = job["script"]
        code = open(script).read()
        g = {"__name__": "__main__", "__file__": script}
        va = VIEW_AREA[0]
        if va is not None:
            region = next((r for r in va.regions if r.type == 'WINDOW'), None)
            with bpy.context.temp_override(area=va, region=region):
                exec(compile(code, script, 'exec'), g)
        else:
            exec(compile(code, script, 'exec'), g)
        out = []
        show = job.get("show")
        if show and os.path.exists(show):
            show_image(show)
            out.append(show)
        if job.get("cleanup_live"):
            doomed = [o for o in list(bpy.data.objects) if o.name.startswith("LIVE_")]
            for o in doomed:
                bpy.data.objects.remove(o, do_not_unlink=True)
            log("job %s cleanup: removed %d LIVE_* objects" % (jid, len(doomed)))
        jobs_done[0] += 1
        set_status("done", {"seconds": round(time.time() - t0, 1), "outputs": out})
        log("job %s DONE in %.1fs" % (jid, time.time() - t0))
    except Exception as e:
        tb = traceback.format_exc()
        set_status("failed", {"error": str(e), "traceback": tb[-2000:]})
        log("job %s FAILED: %s" % (jid, e))
        print(tb, flush=True)

def studio_tick():
    try:
        with open(os.path.join(WORK, "studio_status.json"), "w") as f:
            json.dump({"pid": os.getpid(), "time": time.strftime("%H:%M:%S"),
                       "jobs_done": jobs_done[0], "alive": True}, f)
        for name in sorted(os.listdir(JOBS)):
            if not name.endswith(".json") or name.endswith(".status.json"):
                continue
            path = os.path.join(JOBS, name)
            try:
                with open(path) as f:
                    job = json.load(f)
            except Exception:
                continue
            if job.get("status") == "queued":
                process_job(path)
                break  # one job per tick
    except Exception as e:
        log("tick error: %s" % e)
    return 2.0  # run again in 2s

bpy.app.timers.register(setup_ui, first_interval=1.0)
log("startup script loaded; UI setup deferred to timer")
