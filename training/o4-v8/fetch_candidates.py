#!/usr/bin/env python3
"""Szűkös O4 halmazokból több oldal mintázása (protokoll-kiegészítés)."""
import json, os, urllib.request, time, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
BASE='<local-path>'
HDR = {'Accept': 'application/vnd.api+json; version=1',
       'User-Agent': 'GGWB-Cartographer research'}
SKIP = ()

def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=HDR)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))

def era_of(date):
    if '20230524' <= date <= '20240116':
        return 'O4a'
    if '20240410' <= date <= '20240720':
        return 'O4b'
    return None

data = json.load(open(os.path.join(BASE, 'o4_candidates.json')))
candidates = {c['gravityspy_id']: c for c in data['candidates']}
consensus = json.load(open(os.path.join(BASE, 'consensus.json')))['consensus']
tasks = []
for rep in data['set_report']:
    if not rep.get('range'):
        continue
    if rep['name'].startswith(SKIP):
        continue
    first, last = rep['range']
    n = last - first + 1
    take = min(120, n)
    pages = sorted({first + round(i * (n - 1) / max(take - 1, 1))
                    for i in range(take)})
    for pg in pages:
        tasks.append((rep['set_id'], pg, rep['name']))
print('tasks', len(tasks), 'existing', len(candidates), flush=True)

def fetch(task):
    sid, pg, name = task
    d = get(f'https://www.zooniverse.org/api/subjects'
            f'?subject_set_id={sid}&page_size=100&page={pg}')
    return name, d.get('subjects', [])

added = 0
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = [ex.submit(fetch, t) for t in tasks]
    for fut in as_completed(futs):
        name, subs = fut.result()
        for sub in subs:
            md = sub.get('metadata', {})
            date = str(md.get('date', ''))
            era = era_of(date)
            gsid = md.get('subject_id')
            if not era or not gsid or gsid not in consensus:
                continue
            if gsid in candidates:
                continue
            locs = [list(l.values())[0] for l in sub.get('locations', [])]
            if len(locs) != 4:
                continue
            fn = md.get('Filename1', '')
            candidates[gsid] = {
                'gravityspy_id': gsid, 'panoptes_id': sub['id'],
                'date': date, 'era': era,
                'ifo': fn.split('_')[0] if '_' in fn else None,
                'created_at': sub['created_at'], 'ml_set': name,
                'ml_top_label': md.get('#ml_top_label'),
                'ml_top_confidence': md.get('#ml_top_confidence'),
                'urls': locs,
                'consensus_label': consensus[gsid]['label'],
                'consensus_n': consensus[gsid]['n'],
                'consensus_frac': consensus[gsid]['frac'],
            }
            added += 1
print('added', added, 'total', len(candidates))
print(collections.Counter(c['consensus_label']
                          for c in candidates.values()).most_common())
print(collections.Counter(c['era'] for c in candidates.values()))
data['candidates'] = list(candidates.values())
json.dump(data, open('<local-path>','w'),
          indent=1)
