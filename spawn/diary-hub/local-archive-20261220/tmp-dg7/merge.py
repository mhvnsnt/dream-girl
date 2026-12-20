import sys,time,json
sys.path.insert(0,'/tmp/dg7')
from gh import call,REPO
pr=json.load(open('/tmp/dg7/land.json'))['pr']
for i in range(40):
    _,p=call('GET',REPO+f'/pulls/{pr}')
    _,checks=call('GET',REPO+f"/commits/{p['head']['sha']}/check-runs")
    runs=[(r['name'],r['status'],r['conclusion']) for r in checks['check_runs']]
    print(i,p['mergeable_state'],runs,flush=True)
    if runs and all(r[1]=='completed' for r in runs):
        assert all(r[2]=='success' for r in runs),runs
        break
    time.sleep(15)
else: raise SystemExit('checks timeout')
_,m=call('PUT',REPO+f'/pulls/{pr}/merge',{'merge_method':'merge'})
print('merged',m)
# verify on main
meta=json.load(open('/tmp/dg7/land.json'))['meta']; ok=0
for path,(size,sha) in meta.items():
    _,f=call('GET',REPO+f'/contents/{path}?ref=main')
    good=(f['size']==size and f['sha']==sha); ok+=good
    print('verify',path,f['size'],f['sha'][:10],'OK' if good else 'MISMATCH')
print(f'verified {ok}/{len(meta)}')
