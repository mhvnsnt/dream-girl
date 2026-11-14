import os, shutil
for k in ("no_proxy", "NO_PROXY"):
    v = os.environ.get(k, "")
    os.environ[k] = ",".join(p for p in v.split(",") if "::" not in p)
from gradio_client import Client, handle_file
c = Client("Qwen/Qwen-Image-Edit")
prompt = ("Change only the mouth: an open smile showing defined white teeth and pointed "
          "canine vampire fangs, yaeba fangs visible even with the mouth slightly open. "
          "Keep everything else exactly the same: huge voluminous wavy curly black hair "
          "covering the eyes completely with no eyes visible, broad prominent nose with "
          "rounded tip, full plump lips, deep warm brown skin, slim face, spiked choker, "
          "plain light grey background.")
res, seed = c.predict(handle_file("sources/headpanel-source.jpg"), prompt, 0, True, 4.0, 50, False, api_name="/infer")
print("seed:", seed)
print("result:", res)
shutil.copy(res, "generated/r2/headpanel-qwen.webp")
print("saved, bytes:", os.path.getsize("generated/r2/headpanel-qwen.webp"))
