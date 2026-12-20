import base64,hashlib,json,sys,time
sys.path.insert(0,'.')
from gh import call
R="mhvnsnt/dream-girl"; BR="muse/dream-girl-wave1b-wiring-20261220"
ROOT="spawn/diary-hub/wave1b"
files={f"{ROOT}/README.md":"README.md",f"{ROOT}/WAVE1B_MANIFEST.json":"WAVE1B_MANIFEST.json",
 f"{ROOT}/bedroom_plate_wave1b_20261220.jpg":"bedroom_plate_wave1b_20261220.jpg",
 f"{ROOT}/wave1b_plate.py":"wave1b_plate.py",f"{ROOT}/composite_proof.py":"composite_proof.py",
 f"{ROOT}/proof/wave1b_bedroom_plate_v1.jpg":"proof/wave1b_bedroom_plate_v1.jpg",
 f"{ROOT}/proof/wave1b_hub_cover_v2.jpg":"proof/wave1b_hub_cover_v2.jpg",
 f"{ROOT}/proof/wave1b_hub_contents_v2.jpg":"proof/wave1b_hub_contents_v2.jpg",
 f"{ROOT}/proof/wave1b_hub_tammy_v2.jpg":"proof/wave1b_hub_tammy_v2.jpg",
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
msg="""Dream Girl quality wave 1b: wire 3D bedroom into diary hub book.js

Mars: good start, keep working (2026-12-20). Wave 1 scene re-rendered
as an empty-desk bedroom plate (hub book sits there in-game), book.js
bedroom texture pointed at the plate's Spawn CDN content hash
(49b8c703...), old bedroom hash kept in comment as rollback. Hub-layout
proof cover/contents/Tammy eye-checked, figures unchanged, defects
named. Live Spawn upload of the plate (Savi round) is the one owed
step before syncing book.js to Spawn; shipped score stays 18/100
until in-game proof. 9 files added, 1 named wiring line changed."""
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tr["sha"],"parents":[MAIN]})
assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BR}",{"sha":commit["sha"],"force":False})
assert st==200,(st,ref); print("head",commit["sha"],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Dream Girl quality wave 1b: wire 3D bedroom into diary hub","head":BR,"base":"main",
 "body":"Mars: good start, keep working. Wave 1b: wave 1 real 3D bedroom re-rendered as empty-desk plate, diary-hub book.js bedroom texture wired to the plate CDN content hash (old hash in comment as rollback, node --check passes), hub-layout proof cover/contents/Tammy eye-checked with figures unchanged. Defects named in spawn/diary-hub/wave1b/README.md (diary float/desk contact, flat clock/mirror, empty shelf). Honest live step owed: upload plate to Spawn in a Savi round before syncing book.js; shipped score stays 18/100 until in-game proof (22/100 supported once live). 9 added, 1 wiring line changed."})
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
assert sum(1 for x in fl if x["status"]=="added")==9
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
