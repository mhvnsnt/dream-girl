import base64,hashlib,json,os,sys,time
sys.path.insert(0,'.')
from gh import call
R="mhvnsnt/dream-girl"; BR="muse/dream-girl-wave1-bedroom-20261220"
ROOT="spawn/quality/wave1-bedroom"
files={f"{ROOT}/README.md":"README.md",f"{ROOT}/WAVE1_MANIFEST.json":"WAVE1_MANIFEST.json",
 f"{ROOT}/wave1_bedroom.py":"wave1_bedroom.py",
 f"{ROOT}/proof/wave1_bedroom_v3.jpg":"proof/wave1_bedroom_v3.jpg",
 f"{ROOT}/proof/wave1_diary_crop_v3.jpg":"proof/wave1_diary_crop_v3.jpg"}
for n in ['painted_wooden_table','binder_notebook','vintage_day_bed','painted_wooden_chair_01','ClassicNightstand_01','wooden_bookshelf_worn']:
 for rel in [f"{n}_1k.gltf",f"{n}.bin",f"textures/{n}_diff_1k.jpg"]:
  files[f"{ROOT}/assets/{n}/{rel}"]=f"assets/{n}/{rel}"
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
msg="""Dream Girl quality wave 1: real 3D bedroom presence, proof eye-checked

Mars picked start the next quality wave (2026-12-20). Diary on a real
desk in a real 3D bedroom corner: CC0 Poly Haven furniture pulled this
run (table/desk, binder diary body, day bed, chair, nightstand,
bookshelf) + held donor GLBs/textures/logo unchanged, window light with
cast shade patch, paper material. Proof v3 eye-checked, defects named
in README. Proof-scene 25/100; shipped Spawn game stays 18/100 until
wave 1b wiring, still owed. Additions only, 0 deletions."""
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tr["sha"],"parents":[MAIN]})
assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BR}",{"sha":commit["sha"],"force":False})
assert st==200,(st,ref); print("head",commit["sha"],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Dream Girl quality wave 1: real 3D bedroom presence (proof eye-checked)","head":BR,"base":"main",
 "body":"Mars: start the next quality wave. Wave 1 segment: diary on a real desk in a real 3D bedroom, window light + cast shade patch, paper material, supplied logo unchanged, no figure art altered. Real CC0 Poly Haven furniture pulled (no held desk/bed GLB existed; named in manifest, not faked procedurally) + held donors/textures. Proof `spawn/quality/wave1-bedroom/proof/wave1_bedroom_v3.jpg` eye-checked; defects named in README (logo low-contrast, lamp thin, clock/mirror flat, shelf empty, Spawn wiring = wave 1b still owed). Proof-scene 25/100, shipped game stays 18/100 until wired. Additions only, 0 deletions."})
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
print("files",len(fl),[(x["filename"],x["status"],x["deletions"]) for x in fl],flush=True)
assert len(fl)==len(files) and all(x["status"]=="added" and x["deletions"]==0 for x in fl)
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
