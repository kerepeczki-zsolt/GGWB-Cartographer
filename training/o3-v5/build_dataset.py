#!/usr/bin/env python3
"""5. szakasz jelöltépítés a rögzített protokoll szerint. Csak metaadat,
kép letöltés külön lépésben. A 4. szakasz tesztje és a v3 anyag kizárva."""
import csv, json, collections, random, hashlib, os
BASE='<local-path>'
EXT=BASE+'external-v4/'; OUT=BASE+'o3-v5/'
CLASSES23=['1080Lines','1400Ripples','Air_Compressor','Blip','Blip_Low_Frequency',
 'Chirp','Extremely_Loud','Fast_Scattering','Helix','Koi_Fish','Light_Modulation',
 'Low_Frequency_Burst','Low_Frequency_Lines','No_Glitch','Paired_Doves','Power_Line',
 'Repeating_Blips','Scattered_Light','Scratchy','Tomte','Violin_Mode','Wandering_Line','Whistle']
NEW={'Fast_Scattering','Blip_Low_Frequency'}
SEED=20261213; CAP=400; RESERVE=100

stage4=json.load(open(EXT+'final_test_set.json'))
stage4_ids={c['gravityspy_id'] for c in stage4['final']}
split=json.load(open(BASE+'felosztas-jegyzek-v3.json'))
v3_ids={e['subject'] for part in split['events'].values() for e in part}
quar=json.load(open(BASE+'karanten-lista-v3.json'))
q_ids={e['subject'] for e in quar['events']}
excluded_ids=stage4_ids|v3_ids|q_ids
print('kizart azonositok: stage4',len(stage4_ids),'v3',len(v3_ids),'karanten',len(q_ids))

# ML metaadat O3a/O3b (CC BY 5649212), duplikalt id: elso elofordulas
ml={}; dup=0; rows=0
for fn in ['H1_O3a.csv','L1_O3a.csv','H1_O3b.csv','L1_O3b.csv']:
    era=fn[3:6]
    with open(EXT+fn,newline='') as f:
        for r in csv.DictReader(f):
            rows+=1; gid=r['gravityspy_id']
            if gid in ml: dup+=1; continue
            ml[gid]={'gravityspy_id':gid,'ifo':r['ifo'],'era':era,
                     'ml_label':r['ml_label'],'ml_confidence':float(r['ml_confidence']),
                     'event_time':r['event_time'],
                     'url1':r['url1'],'url2':r['url2'],'url3':r['url3'],'url4':r['url4']}
print('ML sorok',rows,'egyedi id',len(ml),'duplikalt sor',dup)

# Onkentes jeloltek a 4. szakasz epitesebol (retired, n>=2, final_score>=0.9,
# v3/karanten kizarva); ujra szurjuk stage4-re es szennyezesre.
cand=json.load(open(EXT+'candidates_o3.json'))['candidates']
pool=collections.defaultdict(list); stats=collections.Counter()
for c in cand:
    gid=c['gravityspy_id']; lab=c['final_label']
    if gid in excluded_ids: stats['vol_excluded_id']+=1; continue
    if lab not in CLASSES23: stats['vol_label_not23_'+lab]+=1; continue
    m=ml.get(gid)
    if m is None: stats['vol_no_ml_meta']+=1; continue
    if m['ml_label'] in NEW and m['ml_confidence']>=0.90:
        stats['vol_contamination_filtered']+=1; continue
    e=dict(m); e.update({'label':lab,'provenance':'volunteer_final',
                         'final_score':c['final_score'],'nclassifications':c['nclassifications']})
    pool[lab].append(e)

# Pszeudocimke: ket uj osztaly + ritka osztalyok kiegeszitese (protokoll-kiegeszites)
vol_counts={lab:len(pool[lab]) for lab in CLASSES23}
pseudo_classes={lab for lab in CLASSES23 if vol_counts[lab]<50}
print('pszeudocimke osztalyok',sorted(pseudo_classes),'onkentes darab',vol_counts)
for gid,m in ml.items():
    if m['ml_label'] in pseudo_classes and m['ml_confidence']>=0.99:
        if gid in excluded_ids: stats['pseudo_excluded_id']+=1; continue
        e=dict(m); e.update({'label':m['ml_label'],'provenance':'ml_pseudo_0.99',
                             'final_score':None,'nclassifications':None})
        pool[m['ml_label']].append(e)

for lab in CLASSES23:
    print(lab, len(pool[lab]),
          collections.Counter((e['era'],e['ifo']) for e in pool[lab]))
print('stats',dict(stats))

# Determinisztikus mintavetel: osztalyon belul (era,ifo) retegek korbejarasa
rng=random.Random(SEED)
selected=[]; reserve=[]
for lab in CLASSES23:
    order=[]
    for prov in ['volunteer_final','ml_pseudo_0.99']:
        strata=collections.defaultdict(list)
        for e in pool[lab]:
            if e['provenance']==prov: strata[(e['era'],e['ifo'])].append(e)
        for k in strata: rng.shuffle(strata[k])
        keys=sorted(strata)
        while any(strata[k] for k in keys):
            for k in keys:
                if strata[k]: order.append(strata[k].pop())
    selected.extend(order[:CAP]); reserve.extend(order[CAP:CAP+RESERVE])

# Felosztas 70/15/15 osztalyretegzessel, seeddel keverve osztalyon belul
rng2=random.Random(SEED+1)
by_class=collections.defaultdict(list)
for e in selected: by_class[e['label']].append(e)
splits={'train':[],'validation':[],'test':[]}
for lab in CLASSES23:
    ev=by_class[lab][:]; rng2.shuffle(ev); n=len(ev)
    if n==0: continue
    if n<3:
        splits['train'].extend(ev); continue
    n_test=max(1,round(n*0.15)); n_val=max(1,round(n*0.15))
    if n-n_test-n_val<1: n_test=1; n_val=1
    splits['test'].extend(ev[:n_test]); splits['validation'].extend(ev[n_test:n_test+n_val])
    splits['train'].extend(ev[n_test+n_val:])

def ids(lst): return {e['gravityspy_id'] for e in lst}
checks={
 'selected_total':len(selected),'reserve_total':len(reserve),
 'split_counts':{k:len(v) for k,v in splits.items()},
 'id_overlap_train_val':len(ids(splits['train'])&ids(splits['validation'])),
 'id_overlap_train_test':len(ids(splits['train'])&ids(splits['test'])),
 'id_overlap_val_test':len(ids(splits['validation'])&ids(splits['test'])),
 'id_overlap_selected_stage4':len(ids(selected)&stage4_ids),
 'id_overlap_selected_v3':len(ids(selected)&v3_ids),
 'id_overlap_selected_quarantine':len(ids(selected)&q_ids),
 'id_overlap_reserve_selected':len(ids(reserve)&ids(selected)),
 'pool_counts':{lab:len(pool[lab]) for lab in CLASSES23},
 'selected_counts':{lab:len(by_class[lab]) for lab in CLASSES23},
 'split_class_counts':{k:dict(collections.Counter(e['label'] for e in v)) for k,v in splits.items()},
 'split_era_counts':{k:dict(collections.Counter(e['era'] for e in v)) for k,v in splits.items()},
 'split_ifo_counts':{k:dict(collections.Counter(e['ifo'] for e in v)) for k,v in splits.items()},
 'provenance_counts':dict(collections.Counter(e['provenance'] for e in selected)),
 'build_stats':dict(stats),'ml_rows':rows,'ml_unique_ids':len(ml),'ml_duplicate_rows':dup,
 'excluded_stage4':len(stage4_ids),'excluded_v3':len(v3_ids),'excluded_quarantine':len(q_ids),
}
assert checks['id_overlap_train_val']==0 and checks['id_overlap_train_test']==0
assert checks['id_overlap_val_test']==0 and checks['id_overlap_selected_stage4']==0
assert checks['id_overlap_selected_v3']==0 and checks['id_overlap_selected_quarantine']==0
json.dump({'classes23':CLASSES23,'seed':SEED,'cap_per_class':CAP,
           'splits':splits,'reserve':reserve,'checks':checks},
          open(OUT+'dataset_manifest.json','w'),indent=1)
json.dump(checks,open(OUT+'dataset_checks.json','w'),indent=1)
print(json.dumps({k:v for k,v in checks.items() if 'counts' not in k},indent=1))
print('selected',checks['selected_counts'])
print('splits',checks['split_counts'],checks['split_era_counts'],checks['split_ifo_counts'])
