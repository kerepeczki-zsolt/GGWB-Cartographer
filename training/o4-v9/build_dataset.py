#!/usr/bin/env python3
"""9. szakasz keszlet: 8. szakasz keszlete + 83 uj Power_Line,
felosztas, letoltes, hash, szivargasellenorzes.
Protokoll: protokoll-9-szakasz.md (tanitas elott rogzítve)."""
import json, os, hashlib, io, urllib.request, collections, random
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(BASE)
HDR = {'Accept': 'application/vnd.api+json; version=1',
       'User-Agent': 'GGWB-Cartographer research'}
SPLIT_SEED = 20261219

# --- 83 uj Power_Line az audit jeloltlistajabol ---
rows = [r for r in json.load(open(os.path.join(
    TS, 'o4-ritka-osztalyok/jeloltlista.json')))
    if r['osztaly'] == 'Power_Line'
    and r['tipus'] == 'onkentes_konszenzus_uj']
assert len(rows) == 83, len(rows)

# URL-ek a nyilvanos Panoptes API-bol, kotegelve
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
assert len(urls_by_pid) == 83, len(urls_by_pid)

# detektor-retegzett felosztas 58/12/13
rng = random.Random(SPLIT_SEED)
by_ifo = collections.defaultdict(list)
for r in rows:
    by_ifo[r['ifo']].append(r)
for v in by_ifo.values():
    rng.shuffle(v)
merged = []
while any(by_ifo.values()):
    for ifo in sorted(by_ifo):
        if by_ifo[ifo]:
            merged.append(by_ifo[ifo].pop())
pl_events = []
for i, r in enumerate(merged):
    split = 'train' if i < 58 else 'validation' if i < 70 else 'test'
    pl_events.append({
        'gravityspy_id': r['gravityspy_id'], 'label': 'Power_Line',
        'era': r['era'], 'ifo': r['ifo'], 'date': r['datum'],
        'urls': urls_by_pid[r['panoptes_id']], 'split': split,
        'consensus_n': r['konszenzus_n'],
        'consensus_frac': r['konszenzus_frac'],
        'provenance': 'volunteer_consensus', 'source': 'audit_uj'})

# --- 8. szakasz keszlete valtozatlan felosztassal ---
man8 = json.load(open(os.path.join(TS, 'o4-v8/dataset_manifest.json')))
CLASSES = man8['classes23']
events8 = [{**e, 'source': 'o4-v8'} for e in man8['events']]

# --- masodlagos merohalmaz: 43 regi Power_Line a 7. szakasz tesztjebol ---
man7 = json.load(open(os.path.join(TS, 'o4-v7/testset_manifest.json')))
sec_events = []
for idx, e in enumerate(man7['events']):
    if e['label'] == 'Power_Line':
        sec_events.append({
            'gravityspy_id': e['gravityspy_id'], 'label': 'Power_Line',
            'era': e['era'], 'ifo': e['ifo'], 'date': e['date'],
            'urls': e['urls'], 'split': 'secondary',
            'consensus_n': e['consensus_n'],
            'consensus_frac': e['consensus_frac'],
            'provenance': 'volunteer_consensus',
            'source': 'o4-v7-masodlagos', 'v7_index': idx})
assert len(sec_events) == 43

events = events8 + pl_events + sec_events
ids = [e['gravityspy_id'] for e in events]
assert len(ids) == len(set(ids)), 'duplikalt azonosito a keszletben'

# azonosito-atfedes korabbi keszletekkel (hasznalt halmaz: nem secondary)
used_ids = {e['gravityspy_id'] for e in events if e['split'] != 'secondary'}
s7ids = {e['gravityspy_id'] for e in man7['events']}
s5 = json.load(open(os.path.join(TS, 'o3-v5/cache_meta.json')))
s5ids = {e['gravityspy_id'] for e in s5['events']}
stage4 = json.load(open(os.path.join(TS, 'external-v4/final_test_set.json')))
s4ids = {c.get('gravityspy_id') for c in stage4['final']}
assert not (used_ids & s7ids), '7. szakasz teszt azonosito-atfedes'
assert not (used_ids & s5ids), '5. szakasz azonosito-atfedes'
assert not (used_ids & s4ids), '4. szakasz azonosito-atfedes'

# --- kepek: v8 cache + uj letoltes + v7 cache masodlagos ---
cache8 = np.load(os.path.join(TS, 'o4-v8/cache.uint8.npy'), mmap_mode='r')
meta8 = json.load(open(os.path.join(TS, 'o4-v8/cache_meta.json')))
hashes8 = meta8['image_sha256']
cache7 = np.load(os.path.join(TS, 'o4-v7/cache.uint8.npy'), mmap_mode='r')
meta7 = json.load(open(os.path.join(TS, 'o4-v7/cache_meta.json')))
hashes7 = meta7['image_sha256']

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
arr[:len(events8)] = cache8
hashes = list(hashes8) + [None] * (len(pl_events) + len(sec_events))
sizes_pl = [None] * len(pl_events)
failures = []
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = {ex.submit(fetch, (i, e)): i
            for i, e in enumerate(pl_events)}
    for fut in as_completed(futs):
        i = futs[fut]
        try:
            idx, a, h, s = fut.result()
            arr[len(events8) + idx] = a
            hashes[len(events8) + idx] = h
            sizes_pl[idx] = s
        except Exception as ex_:
            failures.append({'index': len(events8) + i,
                             'gravityspy_id': pl_events[i]['gravityspy_id'],
                             'label': 'Power_Line',
                             'error': repr(ex_)[:300]})
for j, e in enumerate(sec_events):
    arr[len(events8) + len(pl_events) + j] = cache7[e['v7_index']]
    hashes[len(events8) + len(pl_events) + j] = hashes7[e['v7_index']]
print('uj Power_Line letoltes: hiba', len(failures), '/', len(pl_events))
print('kepmeretek', collections.Counter(
    tuple(s) for ss in sizes_pl if ss for s in ss))
if len(failures) > 0.10 * len(pl_events):
    raise SystemExit('STOP: letoltesi hiba >10%')

# --- szivargasellenorzes a hasznalt halmazra ---
fail_idx = {f['index'] for f in failures}
fail8_idx = {f['index'] for f in meta8['failures']}
used_idx = [i for i, e in enumerate(events)
            if e['split'] != 'secondary' and i not in fail_idx
            and i not in fail8_idx]
s5hash = {h for hs in s5['image_sha256'] if hs for h in hs}
v3hash = {line.split()[0] for line in
          open(os.path.join(TS, 'external-v4/v3_image_hashes.txt'))}
s4hash = {h for c in stage4['final'] for h in c['image_sha256']}
s7hash = {h for hs in hashes7 if hs for h in hs}
all_used_hash = [h for i in used_idx for h in hashes[i]]
hc = collections.Counter(all_used_hash)
dup = {h for h, c in hc.items() if c > 1}
excluded = set(fail_idx) | set(fail8_idx)
for i in used_idx:
    if any(h in dup or h in s5hash or h in v3hash or h in s4hash
           or h in s7hash for h in hashes[i]):
        excluded.add(i)
kept = [i for i in used_idx if i not in excluded]
kept_hash = [h for i in kept for h in hashes[i]]
split_hash = {}
for i in kept:
    split_hash.setdefault(events[i]['split'], set()).update(hashes[i])
checks = {
    'events_total': len(events),
    'events_used_pool': len(used_idx) + len(fail_idx) + len(fail8_idx),
    'secondary_events': len(sec_events),
    'new_powerline_events': len(pl_events),
    'download_failures_new': len(failures),
    'id_overlap_stage7': len(used_ids & s7ids),
    'id_overlap_stage5': len(used_ids & s5ids),
    'id_overlap_stage4': len(used_ids & s4ids),
    'hash_overlap_stage5_before_exclusion':
        len(set(all_used_hash) & s5hash),
    'hash_overlap_v3_before_exclusion': len(set(all_used_hash) & v3hash),
    'hash_overlap_stage4_before_exclusion':
        len(set(all_used_hash) & s4hash),
    'hash_overlap_stage7_before_exclusion':
        len(set(all_used_hash) & s7hash),
    'duplicate_hashes_within_before_exclusion':
        len(all_used_hash) - len(set(all_used_hash)),
    'excluded_events_total': len(excluded),
    'excluded_indices': sorted(excluded),
    'excluded_by_label_split': dict(collections.Counter(
        (events[i]['label'], events[i]['split']) for i in excluded)),
    'usable_events': len(kept),
    'usable_by_split': dict(collections.Counter(
        events[i]['split'] for i in kept)),
    'usable_powerline_by_split': dict(collections.Counter(
        events[i]['split'] for i in kept
        if events[i]['label'] == 'Power_Line')),
    'kept_hash_overlap_stage5': len(set(kept_hash) & s5hash),
    'kept_hash_overlap_v3': len(set(kept_hash) & v3hash),
    'kept_hash_overlap_stage4': len(set(kept_hash) & s4hash),
    'kept_hash_overlap_stage7': len(set(kept_hash) & s7hash),
    'kept_duplicate_hashes': len(kept_hash) - len(set(kept_hash)),
    'kept_hash_overlap_train_val': len(
        split_hash.get('train', set())
        & split_hash.get('validation', set())),
    'kept_hash_overlap_train_test': len(
        split_hash.get('train', set()) & split_hash.get('test', set())),
    'kept_hash_overlap_val_test': len(
        split_hash.get('validation', set())
        & split_hash.get('test', set())),
}
# a hasznalt halmazban 0 atfedes kotelezo
for k in ('kept_hash_overlap_stage5', 'kept_hash_overlap_v3',
          'kept_hash_overlap_stage4', 'kept_hash_overlap_stage7',
          'kept_duplicate_hashes', 'kept_hash_overlap_train_val',
          'kept_hash_overlap_train_test', 'kept_hash_overlap_val_test'):
    assert checks[k] == 0, (k, checks[k])
checks['excluded_by_label_split'] = {
    f'{k[0]}|{k[1]}': v
    for k, v in checks['excluded_by_label_split'].items()}
print(json.dumps({k: v for k, v in checks.items()
                  if k != 'excluded_indices'}, indent=1))

stats = {
    'by_split_all': dict(collections.Counter(e['split'] for e in events)),
    'by_class_split': {
        label: dict(collections.Counter(
            e['split'] for e in events if e['label'] == label))
        for label in CLASSES},
    'powerline_new_by_ifo': dict(collections.Counter(
        e['ifo'] for e in pl_events)),
    'powerline_new_by_era': dict(collections.Counter(
        e['era'] for e in pl_events)),
}
np.save(os.path.join(BASE, 'cache.uint8.npy'), arr)
json.dump({'image_sha256': hashes, 'failures': failures},
          open(os.path.join(BASE, 'cache_meta.json'), 'w'), indent=1)
json.dump(checks, open(os.path.join(BASE, 'leakage_checks.json'), 'w'),
          indent=1)
json.dump({'stats': stats, 'classes23': CLASSES, 'events': events},
          open(os.path.join(BASE, 'dataset_manifest.json'), 'w'), indent=1)
print('KESZ', len(events), 'esemeny, hasznalhato', len(kept))
