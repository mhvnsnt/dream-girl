import os
# strip IPv6 literals from no_proxy (httpx quirk, see TOOLS.md)
for k in ("no_proxy", "NO_PROXY"):
    v = os.environ.get(k, "")
    os.environ[k] = ",".join(p for p in v.split(",") if "::" not in p)
from gradio_client import Client, handle_file
c = Client("Qwen/Qwen-Image-Edit")
print("API:")
print(c.view_api())
