import os, shutil, sys
for k in ("no_proxy", "NO_PROXY"):
    v = os.environ.get(k, "")
    os.environ[k] = ",".join(p for p in v.split(",") if "::" not in p)
from gradio_client import Client, handle_file

src, prompt, out = sys.argv[1], sys.argv[2], sys.argv[3]
client = Client("black-forest-labs/FLUX.1-Kontext-dev")
result = client.predict(handle_file(src), prompt, 0, True, 2.5, 28, api_name="/infer")
print("RESULT:", result)
o = result[0] if isinstance(result, (list, tuple)) else result
if isinstance(o, dict):
    o = o.get("path") or o.get("url")
shutil.copy(o, out)
print("SAVED", out)
