import os, sys, json
for k in ('no_proxy','NO_PROXY'):
    v = os.environ.get(k)
    if v: os.environ[k] = ','.join(p for p in v.split(',') if '::' not in p)
from gradio_client import Client
c = Client(sys.argv[1])
print(json.dumps(c.view_api(return_format='dict'), indent=1)[:4000])
