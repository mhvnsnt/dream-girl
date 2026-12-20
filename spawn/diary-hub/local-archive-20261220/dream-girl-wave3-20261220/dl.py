import json,base64,subprocess,os,sys
os.makedirs(os.path.expanduser("~/workspace/dream-girl-wave3-20261220/assets"),exist_ok=True)
for p in sys.argv[1:]:
 out=subprocess.check_output(["python3",os.path.expanduser("~/workspace/custom-connectors/custom.github-api/bin/github_api.py"),"read","--path",f"/repos/mhvnsnt/dream-girl/contents/{p}?ref=main"])
 d=json.loads(out); data=base64.b64decode(d["content"])
 dest=os.path.expanduser("~/workspace/dream-girl-wave3-20261220/assets/"+os.path.basename(p))
 open(dest,"wb").write(data); print(dest,len(data),d["sha"])
