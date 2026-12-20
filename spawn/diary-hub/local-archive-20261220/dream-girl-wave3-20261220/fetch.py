import json,sys,base64,subprocess,os
def get(path):
    out=subprocess.check_output(["python3",os.path.expanduser("~/workspace/custom-connectors/custom.github-api/bin/github_api.py"),"read","--path",path])
    return json.loads(out)
def file(p):
    d=get(f"/repos/mhvnsnt/dream-girl/contents/{p}?ref=main")
    if "content" not in d: return f"ERR {d}"
    return base64.b64decode(d["content"]).decode(errors="replace")
if __name__=="__main__":
    for p in sys.argv[1:]:
        print(f"\n===== {p} =====\n"+file(p)[:9000])
