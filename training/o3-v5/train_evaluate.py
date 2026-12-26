#!/usr/bin/env python3
"""5. szakasz: A kozos O3 modell vs B futamonkenti modellek.
Kivalasztas csak validacion, erintetlen teszt egyszer, eredmenyfajl-ellenorzessel."""
import json, os, sys, csv, collections, hashlib, time, random
import numpy as np
sys.path.insert(0,'<local-path>')
import torch, torch.nn as nn
BASE='<local-path>'
OUT=BASE+'o3-v5/'; EXT=BASE+'external-v4/'
RESULT=OUT+'test-result.json'
if os.path.exists(RESULT):
    raise SystemExit('Eredmeny mar letezik: egyszeri meres, ujrafuttatas tiltva.')
torch.set_num_threads(4)
SEED=20261213
man=json.load(open(OUT+'dataset_manifest.json')); CLASSES=man['classes23']
meta=json.load(open(OUT+'cache_meta.json')); events=meta['events']; hashes=meta['image_sha256']
fail_idx={f['index'] for f in meta['failures']}
print('esemenyek',len(events),'letoltesi hiba',len(fail_idx))

# --- szivargas-ellenorzes hash szinten ---
v3hash={line.split()[0] for line in open(EXT+'v3_image_hashes.txt')}
stage4=json.load(open(EXT+'final_test_set.json'))
stage4hash={h for c in stage4['final'] for h in c['image_sha256']}
split_hash={}
for i,e in enumerate(events):
    if i in fail_idx: continue
    split_hash.setdefault(e['split'],set()).update(hashes[i])
allhash=[h for i in range(len(events)) if i not in fail_idx for h in hashes[i]]
checks={
 'download_failures':len(fail_idx),
 'hash_overlap_v3':len(set(allhash)&v3hash),
 'hash_overlap_stage4':len(set(allhash)&stage4hash),
 'hash_overlap_train_val':len(split_hash.get('train',set())&split_hash.get('validation',set())),
 'hash_overlap_train_test':len(split_hash.get('train',set())&split_hash.get('test',set())),
 'hash_overlap_val_test':len(split_hash.get('validation',set())&split_hash.get('test',set())),
 'duplicate_hashes_within_dataset':len(allhash)-len(set(allhash)),
}
print('hash checks',checks)
# Duplikalt hash eseten az erintett esemenyeket kizarjuk tanitas elott (protokoll)
from collections import Counter
hc=Counter(allhash); dup_hashes={h for h,c in hc.items() if c>1}
excluded=set(fail_idx)
for i,e in enumerate(events):
    if i in fail_idx: continue
    if any(h in dup_hashes for h in hashes[i]): excluded.add(i)
    if any(h in v3hash or h in stage4hash for h in hashes[i]): excluded.add(i)
checks['excluded_events_total']=len(excluded)
checks['excluded_by_split']=dict(Counter(events[i]['split'] for i in excluded))
print('kizart esemenyek',checks['excluded_by_split'])
json.dump(checks,open(OUT+'leakage_checks.json','w'),indent=1)
if checks['download_failures']>0.10*len(events):
    raise SystemExit('STOP: letoltesi hiba >10%, hianyjelentes kell')

cache=np.load(OUT+'cache.uint8.npy',mmap_mode='r')
keep=[i for i in range(len(events)) if i not in excluded]
def subset(split,era=None):
    idx=[i for i in keep if events[i]['split']==split and (era is None or events[i]['era']==era)]
    x=torch.from_numpy(np.ascontiguousarray(cache[idx]))
    y=np.array([CLASSES.index(events[i]['label']) for i in idx])
    return idx,x,y

class Block(nn.Module):
    def __init__(self,cin,cout,stride=1):
        super().__init__()
        self.net=nn.Sequential(nn.Conv2d(cin,cout,3,stride=stride,padding=1,bias=False),
                               nn.BatchNorm2d(cout),nn.ReLU(inplace=True),nn.MaxPool2d(2))
    def forward(self,x): return self.net(x)
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.features=nn.Sequential(Block(12,32,stride=2),Block(32,64),Block(64,128))
        self.head=nn.Sequential(nn.Dropout(0.30),nn.Linear(128*3*3,128),nn.ReLU(inplace=True),
                                nn.Dropout(0.30),nn.Linear(128,len(CLASSES)))
    def forward(self,x): return self.head(torch.flatten(self.features(x),1))

def metrics(y,pred):
    present=sorted(set(y.tolist())); per={}
    for k in present:
        tp=int(((y==k)&(pred==k)).sum()); fp=int(((y!=k)&(pred==k)).sum()); fn=int(((y==k)&(pred!=k)).sum())
        prec=tp/(tp+fp) if tp+fp else 0.0; rec=tp/(tp+fn) if tp+fn else 0.0
        f1=2*prec*rec/(prec+rec) if prec+rec else 0.0
        per[CLASSES[k]]={'support':int((y==k).sum()),'tp':tp,'fp':fp,'fn':fn,
                         'precision':prec,'recall':rec,'f1':f1}
    return {'n':int(len(y)),'accuracy':float((y==pred).mean()) if len(y) else None,
            'balanced_accuracy':float(np.mean([per[CLASSES[k]]['recall'] for k in present])) if present else None,
            'macro_f1_present':float(np.mean([per[CLASSES[k]]['f1'] for k in present])) if present else None,
            'weighted_f1':float(np.average([per[CLASSES[k]]['f1'] for k in present],
                weights=[per[CLASSES[k]]['support'] for k in present])) if present else None,
            'classes_present':len(present),'per_class':per}

def predict(model,x,mean,std):
    model.eval(); probs=[]
    with torch.no_grad():
        for s in range(0,len(x),128):
            b=x[s:s+128].float()/255.0
            b=(b-mean)/std
            probs.append(torch.softmax(model(b),dim=1).numpy())
    return np.concatenate(probs)

def train_one(name,train_idx,val_idx,seed):
    torch.manual_seed(seed); np.random.seed(seed); random.seed(seed)
    xtr=torch.from_numpy(np.ascontiguousarray(cache[train_idx]))
    ytr=np.array([CLASSES.index(events[i]['label']) for i in train_idx])
    xval=torch.from_numpy(np.ascontiguousarray(cache[val_idx]))
    yval=np.array([CLASSES.index(events[i]['label']) for i in val_idx])
    # standardizalas csak tanitobol, csatornankent (12,)
    xf=xtr.float()/255.0
    mean=xf.mean(dim=(0,2,3)).view(1,12,1,1); std=xf.std(dim=(0,2,3)).view(1,12,1,1).clamp(min=1e-6)
    del xf
    counts=np.bincount(ytr,minlength=len(CLASSES)).astype(np.float64)
    w=np.where(counts>0,1.0/np.sqrt(np.maximum(counts,1)),0.0)
    sample_w=w[ytr]; sample_w=sample_w/sample_w.sum()
    model=Net(); opt=torch.optim.AdamW(model.parameters(),lr=1e-3,weight_decay=1e-4)
    sched=torch.optim.lr_scheduler.CosineAnnealingLR(opt,T_max=35)
    lossf=nn.CrossEntropyLoss(label_smoothing=0.02)
    rng=np.random.default_rng(seed)
    best=None; best_state=None; bad=0; hist=[]
    for epoch in range(1,36):
        t0=time.time(); model.train()
        draw=rng.choice(len(xtr),size=len(xtr),replace=True,p=sample_w)
        for s in range(0,len(draw),64):
            bidx=draw[s:s+64]
            b=xtr[bidx].float()/255.0
            # augmentacio: idotengely eltolas +-3, gamma jitter
            shift=int(rng.integers(-3,4))
            if shift!=0: b=torch.roll(b,shifts=shift,dims=3)
            gamma=float(rng.uniform(0.8,1.25)); b=b.clamp(0,1)**gamma
            b=(b-mean)/std
            yb=torch.from_numpy(ytr[bidx])
            opt.zero_grad(); loss=lossf(model(b),yb); loss.backward(); opt.step()
        sched.step()
        probs=predict(model,xval,mean,std); m=metrics(yval,probs.argmax(1))
        hist.append({'epoch':epoch,'val_accuracy':m['accuracy'],'val_macro_f1':m['macro_f1_present']})
        print(f"[{name}] epoch {epoch} val_acc {m['accuracy']:.4f} val_macroF1 {m['macro_f1_present']:.4f} ({time.time()-t0:.0f}s)",flush=True)
        key=(m['macro_f1_present'],m['accuracy'])
        if best is None or key>best[0]:
            best=(key,epoch); best_state={k:v.clone() for k,v in model.state_dict().items()}; bad=0
        else:
            bad+=1
            if bad>=8: print(f"[{name}] early stop epoch {epoch}"); break
    model.load_state_dict(best_state)
    torch.save({'state_dict':best_state,'classes':CLASSES,'mean':mean.numpy(),'std':std.numpy(),
                'best_epoch':best[1],'val_macro_f1':best[0][0],'val_accuracy':best[0][1]},
               OUT+f'model-{name}.pt')
    return model,mean,std,{'best_epoch':best[1],'val_macro_f1':best[0][0],
                            'val_accuracy':best[0][1],'history':hist,
                            'train_n':len(train_idx),'val_n':len(val_idx)}

train_idx=[i for i in keep if events[i]['split']=='train']
val_idx=[i for i in keep if events[i]['split']=='validation']
test_idx=[i for i in keep if events[i]['split']=='test']

# A: kozos modell
modelA,meanA,stdA,infoA=train_one('A_kozos_O3',train_idx,val_idx,SEED)
xval=torch.from_numpy(np.ascontiguousarray(cache[val_idx]))
yval=np.array([CLASSES.index(events[i]['label']) for i in val_idx])
probsA_val=predict(modelA,xval,meanA,stdA)

# B: futamonkenti modellek
modelsB={}; probsB_val=np.zeros((len(val_idx),len(CLASSES)),dtype=np.float64); infoB={}
for era in ['O3a','O3b']:
    tr=[i for i in train_idx if events[i]['era']==era]
    va=[i for i in val_idx if events[i]['era']==era]
    m,mean,std,info=train_one(f'B_{era}',tr,va,SEED+ (1 if era=='O3a' else 2))
    modelsB[era]=(m,mean,std); infoB[era]=info
    pos=[j for j,i in enumerate(val_idx) if events[i]['era']==era]
    xv=torch.from_numpy(np.ascontiguousarray(cache[[val_idx[j] for j in pos]]))
    probsB_val[pos]=predict(m,xv,mean,std)
mA=metrics(yval,probsA_val.argmax(1)); mB=metrics(yval,probsB_val.argmax(1))
print('VAL A',mA['accuracy'],mA['macro_f1_present'],'VAL B',mB['accuracy'],mB['macro_f1_present'])
selected='A_kozos_O3' if (mA['macro_f1_present'],mA['accuracy'])>=(mB['macro_f1_present'],mB['accuracy']) else 'B_futamonkenti'
print('KIVALASZTVA validacio alapjan:',selected)
json.dump({'A':{k:v for k,v in infoA.items() if k!='history'},'B':{e:{k:v for k,v in i.items() if k!='history'} for e,i in infoB.items()},
           'val_A':{k:mA[k] for k in ['n','accuracy','balanced_accuracy','macro_f1_present','weighted_f1','classes_present']},
           'val_B':{k:mB[k] for k in ['n','accuracy','balanced_accuracy','macro_f1_present','weighted_f1','classes_present']},
           'selected':selected,'leakage_checks':checks,
           'history_A':infoA['history'],'history_B':{e:i['history'] for e,i in infoB.items()}},
          open(OUT+'selection-validation.json','w'),indent=1)

# --- erintetlen teszt egyszer, csak kivalasztott jelolt ---
xtest=torch.from_numpy(np.ascontiguousarray(cache[test_idx]))
ytest=np.array([CLASSES.index(events[i]['label']) for i in test_idx])
if selected=='A_kozos_O3':
    probs=predict(modelA,xtest,meanA,stdA)
else:
    probs=np.zeros((len(test_idx),len(CLASSES)),dtype=np.float64)
    for era in ['O3a','O3b']:
        m,mean,std=modelsB[era]
        pos=[j for j,i in enumerate(test_idx) if events[i]['era']==era]
        xv=torch.from_numpy(np.ascontiguousarray(cache[[test_idx[j] for j in pos]]))
        probs[pos]=predict(m,xv,mean,std)
pred=probs.argmax(1)
np.savez_compressed(OUT+'test-predictions.npz',probs=probs.astype(np.float32),y=ytest,pred=pred,
                    ids=np.array([events[i]['gravityspy_id'] for i in test_idx]),
                    classes=np.array(CLASSES))
def sub(mask): return metrics(ytest[mask],pred[mask])
era_arr=np.array([events[i]['era'] for i in test_idx])
ifo_arr=np.array([events[i]['ifo'] for i in test_idx])
prov_arr=np.array([events[i]['provenance'] for i in test_idx])
overall=metrics(ytest,pred)
# confusion matrix 23x23
cm=np.zeros((len(CLASSES),len(CLASSES)),dtype=int); np.add.at(cm,(ytest,pred),1)
with open(OUT+'test-confusion-matrix.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['true\\pred']+CLASSES)
    for c,row in zip(CLASSES,cm): w.writerow([c]+row.tolist())
with open(OUT+'test-per-class.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['class','support','precision','recall','f1','provenance_test'])
    for c in CLASSES:
        r=overall['per_class'].get(c,{'support':0,'precision':0,'recall':0,'f1':0})
        prov=dict(Counter(prov_arr[ytest==CLASSES.index(c)]))
        w.writerow([c,r['support'],f"{r['precision']:.6f}",f"{r['recall']:.6f}",f"{r['f1']:.6f}",prov])
top=[{'true':CLASSES[i],'pred':CLASSES[j],'events':int(cm[i,j])}
     for i in range(len(CLASSES)) for j in range(len(CLASSES)) if i!=j and cm[i,j]>0]
top.sort(key=lambda d:-d['events'])
res={'selected':selected,'classes23':CLASSES,'leakage_checks':checks,
     'val_A':{k:mA[k] for k in ['n','accuracy','balanced_accuracy','macro_f1_present','weighted_f1','classes_present']},
     'val_B':{k:mB[k] for k in ['n','accuracy','balanced_accuracy','macro_f1_present','weighted_f1','classes_present']},
     'test_overall_mixed_labels':overall,
     'test_by_era':{e:sub(era_arr==e) for e in ['O3a','O3b']},
     'test_by_ifo':{d:sub(ifo_arr==d) for d in ['H1','L1']},
     'test_by_provenance':{p:sub(prov_arr==p) for p in sorted(set(prov_arr))},
     'top_confusions':top[:15],
     'prob_sum_max_dev':float(np.abs(probs.sum(1)-1).max()),
     'accuracy_recomputed':float((pred==ytest).mean()),
     'split_counts_after_exclusion':{s:int(sum(1 for i in keep if events[i]['split']==s)) for s in ['train','validation','test']},
     'provenance_by_split_class':{s:{c:dict(Counter(events[i]['provenance'] for i in keep if events[i]['split']==s and events[i]['label']==c)) for c in CLASSES} for s in ['train','validation','test']}}
json.dump(res,open(RESULT,'w'),indent=1)
print('TESZT',selected,{k:overall[k] for k in ['n','accuracy','balanced_accuracy','macro_f1_present','weighted_f1','classes_present']})
for c,r in overall['per_class'].items(): print(c,r)
print('era',{e:{k:v[k] for k in ['n','accuracy','macro_f1_present']} for e,v in res['test_by_era'].items()})
print('ifo',{e:{k:v[k] for k in ['n','accuracy','macro_f1_present']} for e,v in res['test_by_ifo'].items()})
print('prov',{e:{k:v[k] for k in ['n','accuracy','macro_f1_present','classes_present']} for e,v in res['test_by_provenance'].items()})
