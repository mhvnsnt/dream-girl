import base64,hashlib,json,sys,time
sys.path.insert(0,'.')
from gh import call
R="mhvnsnt/dream-girl"; BR="muse/dream-girl-wave2-page-physics-20261220"
ROOT="spawn/diary-hub/wave2"
files={f"{ROOT}/README.md":"README.md",f"{ROOT}/WAVE2_MANIFEST.json":"WAVE2_MANIFEST.json",
 f"{ROOT}/page_physics_proof.py":"page_physics_proof.py",
 f"{ROOT}/proof/wave2_page_physics_v3.mp4":"proof/wave2_page_physics_v3.mp4",
 f"{ROOT}/proof/wave2_flip_f30_v3.jpg":"proof/wave2_flip_f30_v3.jpg",
 f"{ROOT}/proof/wave2_flip_f55_v3.jpg":"proof/wave2_flip_f55_v3.jpg",
 f"{ROOT}/proof/wave2_flip_f80_v3.jpg":"proof/wave2_flip_f80_v3.jpg",
 "spawn/diary-hub/spawn-world/diary.js":"diary.js",
 "spawn/diary-hub/spawn-world/book.js":"book.js"}
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main before",MAIN,flush=True)
tree=[]
for repo_path,local in sorted(files.items()):
 data=open(local,'rb').read()
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(repo_path,st,blob)
 tree.append({"path":repo_path,"mode":"100644","type":"blob","sha":blob["sha"]})
 print("blob",repo_path,len(data),blob["sha"][:12],flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BR}","sha":MAIN})
print("branch",st,flush=True); assert st in (201,422),(st,ref)
st,tr=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":tree})
assert st==201,(st,tr)
msg="""Dream Girl quality wave 2: page physics (stiffness spring, bend crackle, tab press)

Mars: keep working (2026-12-20). diary.js flip is a paper-stiffness
spring (K=38 C=11) with crackle at bend thresholds using the existing
Spawn paper sfx, tab press starts the turn with a boost; book.js curl
radius stiffness-scaled with peak-bend sheen. Proof video/stills from
page_physics_proof.py simulating the exact constants, eye-checked,
defects named. Live Savi sync (with wave 1b plate upload) still owed;
shipped score stays 18/100 until in-game proof. 7 files added,
2 wiring files changed."""
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tr["sha"],"parents":[MAIN]})
assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BR}",{"sha":commit["sha"],"force":False})
assert st==200,(st,ref); print("head",commit["sha"],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Dream Girl quality wave 2: page physics","head":BR,"base":"main","body":"Mars: keep working. Wave 2 page physics: diary.js stiffness spring flip (K=38 C=11, settle ~0.98s simulated), crackle at bend thresholds f=.18/.5/.82 with gain from bend rate using existing Spawn paper sfx, tab press starts turn with boost; book.js stiffness-scaled curl radius + peak-bend sheen (2 named lines). Proof video + stills eye-checked, defects named in spawn/diary-hub/wave2/README.md. Owed live step: Savi sync of book.js+diary.js with wave 1b plate upload, then in-game proof; shipped score stays 18/100 until then (26/100 supported). 7 added, 2 wiring files changed."})
print("pr",st,flush=True); assert st in (201,422),(st,pr)
if st==422:
 st,prs=call("GET",f"/repos/{R}/pulls?state=open&head=mhvnsnt:{BR}"); pr=prs[0]
NUM=pr["number"]; print("PR",NUM,pr.get("html_url"),flush=True)
for i in range(60):
 time.sleep(15)
 st,p2=call("GET",f"/repos/{R}/pulls/{NUM}")
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])] if st==200 else []
 print(i,"mergeable",p2.get("mergeable"),p2.get("mergeable_state"),runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
  break
else: raise SystemExit("validate timeout - NOT merging")
st,fl=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",len(fl),[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in fl],flush=True)
assert len(fl)==len(files)
assert sum(1 for x in fl if x["status"]=="added")==7
assert all(x["deletions"]==0 for x in fl if x["status"]=="added")
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"})
print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("main after",main2["sha"],flush=True)
ok=0
for repo_path,local in sorted(files.items()):
 data=open(local,'rb').read()
 st,f2=call("GET",f"/repos/{R}/contents/{repo_path}?ref=main")
 assert st==200 and f2["sha"]==blob_sha(data) and f2["size"]==len(data),(repo_path,st,f2)
 ok+=1
print(f"VERIFIED {ok}/{len(files)} on main")
print(json.dumps({"pr":NUM,"merge_sha":m.get("sha"),"main":main2["sha"],"files":ok}))
