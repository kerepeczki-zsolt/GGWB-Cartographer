#!/usr/bin/env python3
import json, hashlib, io, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.request, numpy as np
from PIL import Image
BASE='<local-path>'; OUT=BASE+'o3-v5/'
meta=json.load(open(OUT+'cache_meta.json')); events=meta['events']
arr=np.load(OUT+'cache.uint8.npy')
fails=meta['failures']; print('retry',len(fails),flush=True)
def fetch(f):
    e=events[f['index']]; chans=[]; hashes=[]
    for i in range(1,5):
        req=urllib.request.Request(e[f'url{i}'],headers={'User-Agent':'GGWB-Cartographer research'})
        with urllib.request.urlopen(req,timeout=120) as r: data=r.read()
        hashes.append(hashlib.sha256(data).hexdigest())
        im=Image.open(io.BytesIO(data)).convert('RGB').crop((120,70,680,545)).resize((56,48),Image.BILINEAR)
        chans.append(np.asarray(im,dtype=np.uint8).transpose(2,0,1))
    return f['index'],np.concatenate(chans,axis=0),hashes
still=[]; done=0
with ThreadPoolExecutor(max_workers=12) as ex:
    futs={ex.submit(fetch,f):f for f in fails}
    for fut in as_completed(futs):
        f=futs[fut]
        try:
            idx,a,h=fut.result(); arr[idx]=a; meta['image_sha256'][idx]=h
        except Exception as e:
            still.append({**f,'retry_error':repr(e)[:300]})
        done+=1
        if done%100==0: print(done,'/',len(fails),'still',len(still),flush=True)
np.save(OUT+'cache.uint8.npy',arr)
meta['failures_original']=fails; meta['failures']=still
json.dump(meta,open(OUT+'cache_meta.json','w'),indent=1)
print('kesz, maradt hiba',len(still),collections.Counter(f['label'] for f in still))
