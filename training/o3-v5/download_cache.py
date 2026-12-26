#!/usr/bin/env python3
"""Kepek letoltese, SHA-256 hash, 56x48 panelvagas cache uint8.
Sorrend: manifest splits train/validation/test, majd tartalek csak szukseg eseten
kulon futasban (--reserve)."""
import json, os, hashlib, io, sys, collections
from concurrent.futures import ThreadPoolExecutor
import urllib.request
import numpy as np
from PIL import Image
BASE='<local-path>'
OUT=BASE+'o3-v5/'
man=json.load(open(OUT+'dataset_manifest.json'))
events=[]
for split in ['train','validation','test']:
    for e in man['splits'][split]:
        e=dict(e); e['split']=split; events.append(e)
if '--reserve' in sys.argv:
    events=[dict(e,split='reserve') for e in man['reserve']]

def fetch(args):
    idx,e=args; chans=[]; hashes=[]
    for i in range(1,5):
        url=e[f'url{i}']
        req=urllib.request.Request(url,headers={'User-Agent':'GGWB-Cartographer research'})
        with urllib.request.urlopen(req,timeout=60) as r:
            data=r.read()
        hashes.append(hashlib.sha256(data).hexdigest())
        im=Image.open(io.BytesIO(data)).convert('RGB')
        im=im.crop((120,70,680,545)).resize((56,48),Image.BILINEAR)
        chans.append(np.asarray(im,dtype=np.uint8).transpose(2,0,1))
    return idx,np.concatenate(chans,axis=0),hashes

cache_path=OUT+('reserve_cache.uint8.npy' if '--reserve' in sys.argv else 'cache.uint8.npy')
meta_path=OUT+('reserve_cache_meta.json' if '--reserve' in sys.argv else 'cache_meta.json')
if os.path.exists(cache_path):
    raise SystemExit('cache mar letezik, nem irjuk felul')
arr=np.zeros((len(events),12,48,56),dtype=np.uint8)
hashes=[None]*len(events); failures=[]
with ThreadPoolExecutor(max_workers=64) as ex:
    futs={ex.submit(fetch,(i,e)):i for i,e in enumerate(events)}
    done=0
    for fut in futs:
        pass
    # as_completed kulon import nelkul
    from concurrent.futures import as_completed
    for fut in as_completed(futs):
        i=futs[fut]
        try:
            idx,a,h=fut.result(); arr[idx]=a; hashes[idx]=h
        except Exception as ex_:
            failures.append({'index':i,'gravityspy_id':events[i]['gravityspy_id'],
                             'label':events[i]['label'],'split':events[i]['split'],
                             'error':repr(ex_)[:300]})
        done+=1
        if done%500==0: print(done,'/',len(events),'fail',len(failures),flush=True)
np.save(cache_path,arr)
json.dump({'events':events,'image_sha256':hashes,'failures':failures},
          open(meta_path,'w'),indent=1)
print('kesz',len(events),'failures',len(failures))
print(collections.Counter(f['label'] for f in failures))
