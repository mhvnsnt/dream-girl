import os, shutil
for k in ("no_proxy", "NO_PROXY"):
    v = os.environ.get(k, "")
    os.environ[k] = ",".join(p for p in v.split(",") if "::" not in p)
from gradio_client import Client, handle_file
src = "/home/hatch/workspace/dream-girl/designs/work/sheet5-gen/media-generation-tammy-sheet5-outfit2gothic-rig-0-ce544cdb-2730-4f1a-8603-83cc11110abf.jpg"
client = Client("Qwen/Qwen-Image-Edit")
result = client.predict(
    handle_file(src),
    "In the bottom right panel titled 03 SEPARATED RIG PIECES & PROPS only: add two standalone black arm pieces (an upper arm sleeve and a forearm sleeve with a brown skin cuff) in the empty space, change one of the two hands at the bottom into a peace sign hand with index and middle fingers raised in a V, and draw a long brown strap loop above the plush bear bag. Keep every other part of the sheet exactly the same.",
    0, True, 4.0, 20, False,
    api_name="/infer",
)
print("RESULT:", result)
out = result[0] if isinstance(result, (list, tuple)) else result
if isinstance(out, dict):
    out = out.get("path") or out.get("url")
shutil.copy(out, "/home/hatch/workspace/dream-girl/designs/work/sheet5-gen/qwen-sheet5-a.png")
print("SAVED qwen-sheet5-a.png")
