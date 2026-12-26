#!/usr/bin/env python3
"""8. szakasz készlet: jelöltek -> kizárások -> sapka -> felosztás.
Protokoll: protokoll-8-szakasz.md (tanítás előtt rögzítve)."""
import json, os, collections, random
BASE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(BASE)
SEED = 20261216
MAP = {'CROWN': 'Fast_Scattering',
       'LOWFREQUENCYBLIP': 'Blip_Low_Frequency'}
CLASSES = json.load(open(os.path.join(
    TS, 'o3-v5/dataset_manifest.json')))['classes23']

data = json.load(open(os.path.join(BASE, 'candidates.json')))
cands = data['candidates']
stage7 = json.load(open(os.path.join(TS, 'o4-v7/testset_manifest.json')))
s7ids = {e['gravityspy_id'] for e in stage7['events']}
s5 = json.load(open(os.path.join(TS, 'o3-v5/cache_meta.json')))
s5ids = {e['gravityspy_id'] for e in s5['events']}
stage4 = json.load(open(os.path.join(TS, 'external-v4/final_test_set.json')))
s4ids = {c.get('gravityspy_id') for c in stage4['final']}

stats = {'candidates_total': len(cands)}
unmapped = collections.Counter()
pool = []
for c in cands:
    label = MAP.get(c['consensus_label'], c['consensus_label'])
    if label not in CLASSES:
        unmapped[c['consensus_label']] += 1
        continue
    if c['gravityspy_id'] in s7ids:
        stats['excluded_stage7_test'] = \
            stats.get('excluded_stage7_test', 0) + 1
        continue
    if c['gravityspy_id'] in s5ids or c['gravityspy_id'] in s4ids:
        stats['excluded_earlier_id'] = \
            stats.get('excluded_earlier_id', 0) + 1
        continue
    pool.append({**c, 'label': label})
stats['unmapped'] = dict(unmapped)
stats['pool'] = len(pool)
stats['pool_by_class'] = dict(collections.Counter(
    c['label'] for c in pool))

rng = random.Random(SEED)
selected = []
for label in CLASSES:
    evs = [c for c in pool if c['label'] == label]
    # detektor-rétegzett: ifo szerint keverve, sapka 400
    by_ifo = collections.defaultdict(list)
    for c in evs:
        by_ifo[c['ifo']].append(c)
    for v in by_ifo.values():
        rng.shuffle(v)
    merged = []
    while any(by_ifo.values()):
        for ifo in sorted(by_ifo):
            if by_ifo[ifo]:
                merged.append(by_ifo[ifo].pop())
    selected += merged[:400]

# felosztás 70/15/15 osztályrétegzéssel; <10 osztály csak tanító
events = []
for label in CLASSES:
    evs = [c for c in selected if c['label'] == label]
    rng.shuffle(evs)
    n = len(evs)
    if n < 10:
        ntr, nva = n, 0
    else:
        ntr = int(round(n * 0.70)); nva = int(round(n * 0.15))
        if n - ntr - nva < 1:
            nva = max(1, nva - 1)
    for i, c in enumerate(evs):
        split = ('train' if i < ntr else
                 'validation' if i < ntr + nva else 'test')
        events.append({'gravityspy_id': c['gravityspy_id'],
                       'label': label, 'era': c['era'],
                       'ifo': c['ifo'], 'date': c['date'],
                       'urls': c['urls'], 'split': split,
                       'consensus_n': c['consensus_n'],
                       'consensus_frac': c['consensus_frac'],
                       'provenance': 'volunteer_consensus'})

ids = [e['gravityspy_id'] for e in events]
assert len(ids) == len(set(ids)), 'duplikalt azonosito'
assert not (set(ids) & s7ids), '7. szakasz teszt atfedes'
assert not (set(ids) & s5ids), '5. szakasz atfedes'
assert not (set(ids) & s4ids), '4. szakasz atfedes'
stats['selected'] = len(events)
stats['by_split'] = dict(collections.Counter(e['split'] for e in events))
stats['by_class_split'] = {
    label: dict(collections.Counter(
        e['split'] for e in events if e['label'] == label))
    for label in CLASSES}
stats['by_era'] = dict(collections.Counter(e['era'] for e in events))
stats['by_ifo'] = dict(collections.Counter(e['ifo'] for e in events))
stats['classes_missing'] = [l for l in CLASSES
                            if stats['by_class_split'][l] == {}]
stats['classes_train_only_thin'] = [
    l for l in CLASSES
    if 0 < sum(stats['by_class_split'][l].values()) < 10]
print(json.dumps(stats, indent=1, ensure_ascii=False))
json.dump({'stats': stats, 'classes23': CLASSES, 'events': events},
          open(os.path.join(BASE, 'dataset_manifest.json'), 'w'),
          indent=1)
