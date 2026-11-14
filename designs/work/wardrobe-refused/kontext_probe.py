import os, sys
# strip IPv6 literals from no_proxy (httpx quirk)
for k in ('no_proxy','NO_PROXY'):
    v = os.environ.get(k)
    if v:
        os.environ[k] = ','.join(p for p in v.split(',') if '::' not in p)
from gradio_client import Client, handle_file
src, prompt, out = sys.argv[1], sys.argv[2], sys.argv[3]
c = Client("black-forest-labs/FLUX.1-Kontext-dev")
r = c.predict(handle_file(src), prompt, 0, False, 2.5, 28, api_name="/infer")
print("RESULT:", r)
import shutil
p = r[0] if isinstance(r,(list,tuple)) else r
if isinstance(p, dict): p = p.get('path') or p.get('url')
shutil.copy(p, out)
print("SAVED:", out, os.path.getsize(out))
