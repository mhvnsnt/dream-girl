import sys,os,base64,hashlib,time,json
sys.path.insert(0,'/tmp/dg7')
from gh import call,REPO
_,br=call('GET',REPO+'/branches/main'); main=br['commit']['sha']; print('main',main)
branch='wave2-back-cast-drawing-v7-20261220'
try:
    call('POST',REPO+'/git/refs',{'ref':f'refs/heads/{branch}','sha':main}); print('branch created')
except Exception as e: print('branch exists?',e)
files=[
 ('/tmp/dg7/out/wave2_page_physics_v7_together_back_cast_drawing_clean_20261220.mp4','spawn/diary-hub/wave2/proof/wave2_page_physics_v7_together_back_cast_drawing_clean_20261220.mp4'),
 ('/tmp/dg7/out/wave2_back_page_cast_drawing_v7_20261220.jpg','spawn/diary-hub/wave2/proof/wave2_back_page_cast_drawing_v7_20261220.jpg'),
 ('/tmp/dg7/out/wave2_flip_f55_v7_clean_20261220.jpg','spawn/diary-hub/wave2/proof/wave2_flip_f55_v7_clean_20261220.jpg'),
 ('/tmp/dg7/out/wave2_flip_f80_v7_clean_20261220.jpg','spawn/diary-hub/wave2/proof/wave2_flip_f80_v7_clean_20261220.jpg'),
 ('/tmp/dg7/out/wave2_flip_f92_v7_clean_20261220.jpg','spawn/diary-hub/wave2/proof/wave2_flip_f92_v7_clean_20261220.jpg'),
 ('/tmp/dg7/out/wave2_flip_f100_v7_clean_20261220.jpg','spawn/diary-hub/wave2/proof/wave2_flip_f100_v7_clean_20261220.jpg'),
 ('/tmp/dg7/page_physics_proof_v7_20261220.py','spawn/diary-hub/wave2/proof/page_physics_proof_v7_20261220.py'),
]
entries=[]; meta={}
for local,path in files:
    data=open(local,'rb').read(); meta[path]=(len(data),hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
    _,blob=call('POST',REPO+'/git/blobs',{'content':base64.b64encode(data).decode(),'encoding':'base64'})
    assert blob['sha']==meta[path][1],(path,blob['sha'],meta[path])
    entries.append({'path':path,'mode':'100644','type':'blob','sha':blob['sha']}); print('blob',path,len(data))
_,c=call('GET',REPO+f'/git/commits/{main}')
_,tree=call('POST',REPO+'/git/trees',{'base_tree':c['tree']['sha'],'tree':entries})
_,commit=call('POST',REPO+'/git/commits',{'message':'Wave2 v7: back-page drawing redrawn as our cast (Tammy + Terico), no stick figures','tree':tree['sha'],'parents':[main]})
call('PATCH',REPO+f'/git/refs/heads/{branch}',{'sha':commit['sha'],'force':False})
_,pr=call('POST',REPO+'/pulls',{'title':'Wave2 v7: back-page drawing is Tammy + Terico from cast refs','head':branch,'base':'main',
 'body':'Mars 2026-12-20 16:26 CST rejection fix: v6 back-page figures were stick-man/random and did not match cast/art style or skin tones. V7 redraws Tammy (royal-blue hair, brown skin, black sweater dress, bat choker, cross tattoo; designs/cutout-tammy-v4b.png + cast-refs/tammy-fudo-*) holding hands with Terico (buzz cut, full beard, freckles, pink plaid over black tee; designs/cutout-terico.png + cast-refs/terico-vega-*), diary-hand ink + soft color, moon/stars/bunny kept, note kept. Same flip/landing/timing, Tammy page line unchanged, no burn-in, 0 deletions.'})
print('PR',pr['number'],pr['html_url'])
json.dump({'pr':pr['number'],'meta':meta},open('/tmp/dg7/land.json','w'))
