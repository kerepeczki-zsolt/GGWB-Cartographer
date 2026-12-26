#!/usr/bin/env python3
"""Masodlagos modell keszlet: v9 + 214 gyenge tobbsegu ritka esemeny
+ 75 regi meroesemeny (csak meresre). Protokoll: protokoll-masodlagos.md."""
import json, os, hashlib, io, urllib.request, collections, random, csv
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(BASE)
HDR = {'Accept': 'application/vnd.api+json; version=1',
       'User-Agent': 'GGWB-Cartographer research'}
SPLIT_SEED = 20261220
RARE = ['Air_Compressor', 'Scratchy', '1080Lines', '1400Ripples',
        'Violin_Mode', 'Wandering_Line', 'Light_Modulation', 'Helix']

rows = [r for r in csv.DictReader(open(os.path.join(
    TS, 'o4-ritka-osztalyok/jeloltlista.csv')))
    if r['tipus'] == 'onkentes_tobbseg_kuszob_alatt'
    and r['osztaly'] in RARE]
assert len(rows) == 214, len(rows)
print('gyenge esemenyek', collections.Counter(r['osztaly'] for r in rows))

urls_by_pid = {}
pids = [r['panoptes_id'] for r in rows]
for s in range(0, len(pids), 50):
    chunk = pids[s:s + 50]
    req = urllib.request.Request(
        'https://www.zooniverse.org/api/subjects?id='
        + ','.join(chunk) + '&page_size=100', headers=HDR)
    with urllib.request.urlopen(req, timeout=60) as resp:
        d = json.load(resp)
    for sub in d['subjects']:
        locs = [list(l.values())[0] for l in sub['locations']]
        assert len(locs) == 4, (sub['id'], locs)
        urls_by_pid[str(sub['id'])] = locs
assert len(urls_by_pid) == 214, len(urls_by_pid)

rng = random.Random(SPLIT_SEED)
weak_events = []
for cls in RARE:
    cls_rows = [r for r in rows if r['osztaly'] == cls]
    by_ifo = collections.defaultdict(list)
    for r in cls_rows:
        by_ifo[r['ifo']].append(r)
    for v in by_ifo.values():
        rng.shuffle(v)
    merged = []
    while any(by_ifo.values()):
        for ifo in sorted(by_ifo):
            if by_ifo[ifo]:
                merged.append(by_ifo[ifo].pop())
    n = len(merged)
    n_val = max(1, round(0.15 * n))
    n_test = max(1, round(0.15 * n))
    n_train = n - n_val - n_test
    for i, r in enumerate(merged):
        split = ('train' if i < n_train else
                 'validation' if i < n_train + n_val else 'test')
        weak_events.append({
            'gravityspy_id': r['gravityspy_id'], 'label': cls,
            'era': r['era'], 'ifo': r['ifo'], 'date': r['datum'],
            'urls': urls_by_pid[r['panoptes_id']], 'split': split,
            'consensus_n': int(r['konszenzus_n']),
            'consensus_frac': float(r['konszenzus_frac']),
            'provenance': 'volunteer_weak_majority',
            'source': 'audit_gyenge'})
    print(cls, n, 'train/val/test', n_train, n_val, n_test)

man9 = json.load(open(os.path.join(TS, 'o4-v9/dataset_manifest.json')))
CLASSES = man9['classes23']
events9 = [{**e, 'source': e.get('source', 'o4-v9')}
           for e in man9['events']]
leak9 = json.load(open(os.path.join(TS, 'o4-v9/leakage_checks.json')))
inherited_excluded = set(leak9['excluded_indices'])

man7 = json.load(open(os.path.join(TS, 'o4-v7/testset_manifest.json')))
meas_events = []
for idx, e in enumerate(man7['events']):
    if e['label'] in RARE:
        meas_events.append({
            'gravityspy_id': e['gravityspy_id'], 'label': e['label'],
            'era': e['era'], 'ifo': e['ifo'], 'date': e['date'],
            'urls': e['urls'], 'split': 'measurement',
            'consensus_n': e['consensus_n'],
            'consensus_frac': e['consensus_frac'],
            'provenance': 'volunteer_consensus',
            'source': 'o4-v7-merohalmaz', 'v7_index': idx})
assert len(meas_events) == 75, len(meas_events)
print('merohalmaz', collections.Counter(e['label'] for e in meas_events))

events = events9 + weak_events + meas_events
ids = [e['gravityspy_id'] for e in events]
assert len(ids) == len(set(ids)), 'duplikalt azonosito'
used_ids = {e['gravityspy_id'] for e in events
            if e['split'] in ('train', 'validation', 'test')}
s7ids = {e['gravityspy_id'] for e in man7['events']}
s5 = json.load(open(os.path.join(TS, 'o3-v5/cache_meta.json')))
s5ids = {e['gravityspy_id'] for e in s5['events']}
stage4 = json.load(open(os.path.join(TS, 'external-v4/final_test_set.json')))
s4ids = {c.get('gravityspy_id') for c in stage4['final']}
assert not (used_ids & s7ids), '7. szakasz azonosito-atfedes'
assert not (used_ids & s5ids), '5. szakasz azonosito-atfedes'
assert not (used_ids & s4ids), '4. szakasz azonosito-atfedes'

cache9 = np.load(os.path.join(TS, 'o4-v9/cache.uint8.npy'), mmap_mode='r')
meta9 = json.load(open(os.path.join(TS, 'o4-v9/cache_meta.json')))
cache7 = np.load(os.path.join(TS, 'o4-v7/cache.uint8.npy'), mmap_mode='r')
meta7 = json.load(open(os.path.join(TS, 'o4-v7/cache_meta.json')))


def fetch(args):
    idx, e = args
    chans, hashes, sizes = [], [], []
    for url in e['urls']:
        req = urllib.request.Request(
            url, headers={'User-Agent': 'GGWB-Cartographer research'})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        hashes.append(hashlib.sha256(data).hexdigest())
        im = Image.open(io.BytesIO(data)).convert('RGB')
        sizes.append(im.size)
        if im.size != (800, 600):
            raise ValueError(f'nem 800x600: {im.size}')
        im = im.crop((120, 70, 680, 545)).resize((56, 48), Image.BILINEAR)
        chans.append(np.asarray(im, dtype=np.uint8).transpose(2, 0, 1))
    return idx, np.concatenate(chans, axis=0), hashes, sizes


arr = np.zeros((len(events), 12, 48, 56), dtype=np.uint8)
arr[:len(events9)] = cache9
hashes = list(meta9['image_sha256']) + [None] * (len(weak_events)
                                                 + len(meas_events))
sizes_weak = [None] * len(weak_events)
failures = []
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = {ex.submit(fetch, (i, e)): i
            for i, e in enumerate(weak_events)}
    for fut in as_completed(futs):
        i = futs[fut]
        try:
            idx, a, h, s = fut.result()
            arr[len(events9) + idx] = a
            hashes[len(events9) + idx] = h
            sizes_weak[idx] = s
        except Exception as ex_:
            failures.append({'index': len(events9) + i,
                             'gravityspy_id':
                                 weak_events[i]['gravityspy_id'],
                             'label': weak_events[i]['label'],
                             'error': repr(ex_)[:300]})
for j, e in enumerate(meas_events):
    arr[len(events9) + len(weak_events) + j] = cache7[e['v7_index']]
    hashes[len(events9) + len(weak_events) + j] = \
        meta7['image_sha256'][e['v7_index']]
print('gyenge letoltes: hiba', len(failures), '/', len(weak_events))
print('kepmeretek', collections.Counter(
    tuple(s) for ss in sizes_weak if ss for s in ss))
if len(failures) > 0.10 * len(weak_events):
    raise SystemExit('STOP: letoltesi hiba >10%')

fail_idx = {f['index'] for f in failures}
used_idx = [i for i, e in enumerate(events)
            if e['split'] in ('train', 'validation', 'test')
            and i not in fail_idx and i not in inherited_excluded]
meas_idx = [i for i, e in enumerate(events) if e['split'] == 'measurement']
s5hash = {h for hs in s5['image_sha256'] if hs for h in hs}
v3hash = {line.split()[0] for line in
          open(os.path.join(TS, 'external-v4/v3_image_hashes.txt'))}
s4hash = {h for c in stage4['final'] for h in c['image_sha256']}
meas_hash = {h for i in meas_idx for h in hashes[i]}

# duplikalt / kulso atfedo hash-u esemenyek kizarasa a hasznalt halmazbol
seen = {}
excluded = set(inherited_excluded) | fail_idx
for i in used_idx:
    hs = hashes[i]
    if hs is None:
        excluded.add(i)
        continue
    if any(h in s5hash or h in v3hash or h in s4hash or h in meas_hash
           for h in hs):
        excluded.add(i)
        continue
    if any(h in seen for h in hs):
        excluded.add(i)
        excluded.add(seen[[h for h in hs if h in seen][0]])
        continue
    for h in hs:
        seen[h] = i
kept = [i for i in used_idx if i not in excluded]
kept_hashes = [h for i in kept for h in hashes[i]]
assert len(kept_hashes) == len(set(kept_hashes)), 'maradt duplikalt hash'
assert not (set(kept_hashes) & meas_hash), 'merohalmaz hash-atfedes'
assert not (set(kept_hashes) & s5hash)
assert not (set(kept_hashes) & v3hash)
assert not (set(kept_hashes) & s4hash)
split_hash = {}
for sp in ('train', 'validation', 'test'):
    split_hash[sp] = {h for i in kept if events[i]['split'] == sp
                      for h in hashes[i]}
assert not (split_hash['train'] & split_hash['validation'])
assert not (split_hash['train'] & split_hash['test'])
assert not (split_hash['validation'] & split_hash['test'])
weak_kept = [i for i in kept
             if events[i]['provenance'] == 'volunteer_weak_majority']
print('hasznalt', len(kept), 'kizart osszesen', len(excluded),
      'gyenge megtartva', len(weak_kept), '/', len(weak_events))
print('gyenge megtartva osztalyonkent',
      collections.Counter(events[i]['label'] for i in weak_kept))
print('felosztas megtartva', collections.Counter(
    events[i]['split'] for i in kept))

np.save(os.path.join(BASE, 'cache.uint8.npy'), arr)
json.dump({'image_sha256': hashes, 'failures': failures},
          open(os.path.join(BASE, 'cache_meta.json'), 'w'))
stats = {
    'by_split_kept': dict(collections.Counter(
        events[i]['split'] for i in kept)),
    'weak_kept_by_class': dict(collections.Counter(
        events[i]['label'] for i in weak_kept)),
    'measurement_by_class': dict(collections.Counter(
        e['label'] for e in meas_events)),
}
json.dump({'stats': stats, 'classes23': CLASSES, 'events': events},
          open(os.path.join(BASE, 'dataset_manifest.json'), 'w'))
json.dump({
    'excluded_indices': sorted(excluded),
    'inherited_excluded': sorted(inherited_excluded),
    'download_failures': failures,
    'usable_events': len(kept),
    'kept_hash_overlap_measurement': 0,
    'kept_hash_overlap_stage5': 0,
    'kept_hash_overlap_v3': 0,
    'kept_hash_overlap_stage4': 0,
    'kept_duplicate_hashes': 0,
    'kept_split_hash_overlap': 0,
    'id_overlap_stage7_used': 0,
    'id_overlap_stage5_used': 0,
    'id_overlap_stage4_used': 0,
}, open(os.path.join(BASE, 'leakage_checks.json'), 'w'), indent=1)
print('KESZ', stats)
