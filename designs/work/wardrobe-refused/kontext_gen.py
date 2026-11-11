import os, sys, shutil
for k in ('no_proxy','NO_PROXY'):
    v = os.environ.get(k)
    if v: os.environ[k] = ','.join(p for p in v.split(',') if '::' not in p)
from gradio_client import Client, handle_file
src, prompt, out, seed, steps = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
c = Client("black-forest-labs/FLUX.1-Kontext-dev")
r = c.predict(handle_file(src), prompt, seed, False, 2.5, steps, api_name="/infer")
p = r[0] if isinstance(r,(list,tuple)) else r
if isinstance(p, dict): p = p.get('path') or p.get('url')
shutil.copy(p, out)
print("SAVED:", out, os.path.getsize(out), "src:", p)
