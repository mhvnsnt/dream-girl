import os, shutil
for k in ("no_proxy", "NO_PROXY"):
    v = os.environ.get(k, "")
    os.environ[k] = ",".join(p for p in v.split(",") if "::" not in p)
from gradio_client import Client, handle_file
src = "/home/hatch/workspace/dream-girl/designs/work/sheet5-gen/media-generation-tammy-sheet5-outfit2gothic-rig-0-ce544cdb-2730-4f1a-8603-83cc11110abf.jpg"
client = Client("Qwen/Qwen-Image-Edit")
try:
    print(client.view_api(return_format="dict"))
except Exception as e:
    print("view_api err:", e)
