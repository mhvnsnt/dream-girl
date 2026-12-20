import base64,hashlib,json,os,sys,time
sys.path.insert(0,os.path.expanduser("~/workspace/dream-girl-wave2-20261220"))
from gh import call,R
ROOT=os.path.dirname(os.path.abspath(__file__)); BRANCH="muse/dream-girl-wave3-cast-presence-20261220"
FILES={
 "spawn/diary-hub/spawn-world/book.js":"book.js",
 "spawn/diary-hub/spawn-world/diary.js":"diary.js",
 "spawn/diary-hub/wave3/README.md":"README.md",
 "spawn/diary-hub/wave3/WAVE3_MANIFEST.json":"WAVE3_MANIFEST.json",
 "spawn/diary-hub/wave3/cast_presence_proof.py":"cast_presence_proof.py",
 "spawn/diary-hub/wave3/proof/wave3_parallax_left_v3.jpg":"proof/wave3_parallax_left_v3.jpg",
 "spawn/diary-hub/wave3/proof/wave3_parallax_center_v3.jpg":"proof/wave3_parallax_center_v3.jpg",
 "spawn/diary-hub/wave3/proof/wave3_parallax_right_v3.jpg":"proof/wave3_parallax_right_v3.jpg",
 "spawn/diary-hub/wave3/proof/wave3_valerie_locked_sweep_v3.jpg":"proof/wave3_valerie_locked_sweep_v3.jpg",
 "spawn/diary-hub/wave3/proof/wave3_cast_presence_v3.mp4":"proof/wave3_cast_presence_v3.mp4",
}
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN,flush=True)
assert MAIN.startswith("5ed03190"),MAIN
tree=[]
for path,local in FILES.items():
 data=open(os.path.join(ROOT,local),"rb").read()
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(path,st)
 tree.append({"path":path,"mode":"100644","type":"blob","sha":blob["sha"]})
 print(path,len(data),blob["sha"][:8],flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); assert st in (201,422),(st,ref)
st,tr=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":tree}); assert st==201,(st,tr)
msg="""Dream Girl wave 3: cast presence parallax + locked Valerie sweep

Pointer parallax depth layers in book.js/diary.js (bedroom far, page
static, supplied figure near + soft alpha shadow), lavender light sweep
on locked Valerie pages only, clean-alpha audit of all 7 supplied cast
cutouts, eye-checked proof video/stills. Supplied figures unchanged.
Score stays 18/100 until the owed Savi sync + in-game proof."""
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tr["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Dream Girl wave 3: cast presence parallax + locked Valerie sweep","head":BRANCH,"base":"main","body":"Wave 3 cast presence: pointer parallax depth (bedroom far / page static / supplied figure near + soft alpha shadow), locked Valerie lavender sweep (silhouette unchanged, no likeness art), clean-alpha audit of 7 supplied cutouts, eye-checked proof video + stills in spawn/diary-hub/wave3/. book.js/diary.js wiring lines named in README. Supplied figures unchanged. Shipped score stays 18/100 until owed Savi sync + in-game proof."})
assert st in (201,422),(st,pr)
if st==422:
 st,prs=call("GET",f"/repos/{R}/pulls?state=open&head=mhvnsnt:{BRANCH}"); pr=prs[0]
NUM=pr["number"]; print("PR",NUM,flush=True)
for i in range(80):
 time.sleep(15)
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(i,runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs): break
else: raise SystemExit("checks timeout")
assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
st,p2=call("GET",f"/repos/{R}/pulls/{NUM}"); assert p2.get("mergeable"),p2.get("mergeable_state")
st,fl=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in fl],flush=True)
assert len(fl)==len(FILES) and all(x["status"]!="removed" for x in fl)
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200
ok=0
for path,local in FILES.items():
 data=open(os.path.join(ROOT,local),"rb").read()
 st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main")
 good = st==200 and f["sha"]==blob_sha(data) and f["size"]==len(data)
 ok+=good; print("verify",path,good,f.get("size"),flush=True)
st,main2=call("GET",f"/repos/{R}/commits/main")
print(json.dumps({"pr":NUM,"merge_sha":m.get("sha"),"main":main2["sha"],"verified":f"{ok}/{len(FILES)}","checks":runs}))
assert ok==len(FILES)
