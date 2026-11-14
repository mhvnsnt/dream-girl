import os, shutil, sys
# strip IPv6 literals from no_proxy (httpx crash quirk)
for k in ("no_proxy", "NO_PROXY"):
    v = os.environ.get(k, "")
    os.environ[k] = ",".join(p for p in v.split(",") if "::" not in p)
from gradio_client import Client, handle_file
src = "/home/hatch/workspace/dream-girl/designs/work/sheet5-gen/media-generation-tammy-sheet5-outfit2gothic-rig-0-ce544cdb-2730-4f1a-8603-83cc11110abf.jpg"
client = Client("black-forest-labs/FLUX.1-Kontext-dev")
result = client.predict(
    handle_file(src),
    "In the bottom right panel only: add two standalone black arm pieces (an upper arm sleeve and a forearm sleeve with a brown skin cuff), change the right hand into a peace sign hand with two fingers raised in a V, and add a long brown strap loop above the plush bear bag. Change nothing else in the image.",
    0, True, 2.5, 28,
    api_name="/infer",
)
print("RESULT:", result)
out = result[0] if isinstance(result, (list, tuple)) else result
if isinstance(out, dict):
    out = out.get("path") or out.get("url")
shutil.copy(out, "/home/hatch/workspace/dream-girl/designs/work/sheet5-gen/kontext-sheet5-a.png")
print("SAVED kontext-sheet5-a.png")
