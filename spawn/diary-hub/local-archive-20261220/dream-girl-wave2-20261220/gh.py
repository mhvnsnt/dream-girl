import base64,hashlib,json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/dream-girl"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None,repo=R):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-dream-girl-wave1-20261220")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=90) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:1000]
def get_file(path,repo=R,ref="main"):
 st,d=call("GET",f"/repos/{repo}/contents/{path}?ref={ref}")
 if st!=200: return st,None,d
 return st,base64.b64decode(d["content"]),d
if __name__=="__main__":
 for p in sys.argv[1:]:
  st,data,meta=get_file(p)
  print(f"\n===== {p} status={st} size={len(data) if data else 0} sha={meta.get('sha','') if isinstance(meta,dict) else ''} =====")
  if data: print(data.decode(errors="replace")[:9000])
  else: print(meta)
