#!/usr/bin/env python3
"""O4 képek letöltése, SHA-256, 56x48 panelvágás cache (5. szakasz
előfeldolgozásával azonos), szivárgásellenőrzés."""
import json, os, hashlib, io, urllib.request, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from PIL import Image
BASE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(BASE)
man = json.load(open(os.path.join(BASE, 'dataset_manifest.json')))
events = man['events']

def fetch(args):
    idx, e = args
    chans, hashes, sizes = [], [], []
    for url in e['urls']:
        req = urllib.request.Request(
            url, headers={'User-Agent': 'GGWB-Cartographer research'})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        hashes.append(hashlib.sha256(data).hexdigest())
        im = Image.open(io.BytesIO(data)).convert('RGB')
        sizes.append(im.size)
        im = im.crop((120, 70, 680, 545)).resize((56, 48), Image.BILINEAR)
        chans.append(np.asarray(im, dtype=np.uint8).transpose(2, 0, 1))
    return idx, np.concatenate(chans, axis=0), hashes, sizes

arr = np.zeros((len(events), 12, 48, 56), dtype=np.uint8)
hashes = [None] * len(events)
sizes = [None] * len(events)
failures = []
with ThreadPoolExecutor(max_workers=32) as ex:
    futs = {ex.submit(fetch, (i, e)): i for i, e in enumerate(events)}
    for fut in as_completed(futs):
        i = futs[fut]
        try:
            idx, a, h, s = fut.result()
            arr[idx] = a; hashes[idx] = h; sizes[idx] = s
        except Exception as ex_:
            failures.append({'index': i,
                             'gravityspy_id': events[i]['gravityspy_id'],
                             'label': events[i]['label'],
                             'error': repr(ex_)[:300]})
print('events', len(events), 'failures', len(failures))
print('image sizes', collections.Counter(
    tuple(s) for ss in sizes if ss for s in ss))
np.save(os.path.join(BASE, 'cache.uint8.npy'), arr)
json.dump({'image_sha256': hashes, 'failures': failures},
          open(os.path.join(BASE, 'cache_meta.json'), 'w'), indent=1)

# --- szivárgásellenőrzés ---
fail_idx = {f['index'] for f in failures}
o4hash = [h for i in range(len(events)) if i not in fail_idx
          for h in hashes[i]]
stage5 = json.load(open(os.path.join(TS, 'o3-v5/cache_meta.json')))
s5hash = {h for hs in stage5['image_sha256'] if hs for h in hs}
s5ids = {e['gravityspy_id'] for e in stage5['events']}
v3hash = {line.split()[0] for line in
          open(os.path.join(TS, 'external-v4/v3_image_hashes.txt'))}
stage4 = json.load(open(os.path.join(
    TS, 'external-v4/final_test_set.json')))
s4hash = {h for c in stage4['final'] for h in c['image_sha256']}
s4ids = {c.get('gravityspy_id') for c in stage4['final']}
o4ids = {e['gravityspy_id'] for e in events}
s7meta = json.load(open(os.path.join(TS, 'o4-v7/cache_meta.json')))
s7hash = {h for hs in s7meta['image_sha256'] if hs for h in hs}
s7man = json.load(open(os.path.join(TS, 'o4-v7/testset_manifest.json')))
s7ids = {e['gravityspy_id'] for e in s7man['events']}
hc = collections.Counter(o4hash)
dup = {h for h, c in hc.items() if c > 1}
excluded = set(fail_idx)
for i, e in enumerate(events):
    if i in fail_idx:
        continue
    if any(h in dup or h in s5hash or h in v3hash or h in s4hash or h in s7hash
           for h in hashes[i]):
        excluded.add(i)
checks = {
    'events': len(events),
    'download_failures': len(failures),
    'id_overlap_stage5': len(o4ids & s5ids),
    'id_overlap_stage4': len(o4ids & s4ids),
    'hash_overlap_stage5': len(set(o4hash) & s5hash),
    'hash_overlap_v3': len(set(o4hash) & v3hash),
    'hash_overlap_stage4': len(set(o4hash) & s4hash),
    'hash_overlap_stage7': len(set(o4hash) & s7hash),
    'id_overlap_stage7': len(o4ids & s7ids),
    'duplicate_hashes_within_o4': len(o4hash) - len(set(o4hash)),
    'excluded_events_total': len(excluded),
    'excluded_indices': sorted(excluded),
    'usable_events': len(events) - len(excluded),
}
split_hash = {}
for i, e in enumerate(events):
    if i not in fail_idx:
        split_hash.setdefault(e['split'], set()).update(hashes[i])
checks['hash_overlap_train_val'] = len(split_hash.get('train', set()) & split_hash.get('validation', set()))
checks['hash_overlap_train_test'] = len(split_hash.get('train', set()) & split_hash.get('test', set()))
checks['hash_overlap_val_test'] = len(split_hash.get('validation', set()) & split_hash.get('test', set()))
json.dump(checks, open(os.path.join(BASE, 'leakage_checks.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in checks.items()
                  if k != 'excluded_indices'}, indent=1))
json.dump(checks, open(os.path.join(BASE, 'leakage_checks.json'), 'w'),
          indent=1)
