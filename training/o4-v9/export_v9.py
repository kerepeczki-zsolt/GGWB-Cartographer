#!/usr/bin/env python3
"""9. szakasz modell webes exportja + JS-PyTorch egyezesellenorzes
az 5 valodi esemenyen. A space-t nem modositja."""
import base64, json, os, subprocess, sys
import numpy as np
sys.path.insert(0, '<local-path>')
sys.path.insert(0, '<local-path>'
                   'trainingset/external-v4/pylibs')
import torch
from PIL import Image
import felismero

BASE = os.path.dirname(os.path.abspath(__file__))
WEB = '<local-path>'
MODEL = os.path.join(BASE, 'model-O4-v9.pt')
EPS = 1e-5

def b64(arr):
    return base64.b64encode(
        np.ascontiguousarray(arr, dtype='<f4').tobytes()).decode()

def fold(sd, i):
    w = sd[f'features.{i}.net.0.weight'].numpy().astype(np.float64)
    gamma = sd[f'features.{i}.net.1.weight'].numpy().astype(np.float64)
    beta = sd[f'features.{i}.net.1.bias'].numpy().astype(np.float64)
    mean = sd[f'features.{i}.net.1.running_mean'].numpy().astype(np.float64)
    var = sd[f'features.{i}.net.1.running_var'].numpy().astype(np.float64)
    s = gamma / np.sqrt(var + EPS)
    return (w * s[:, None, None, None]).astype(np.float32), \
        (beta - mean * s).astype(np.float32)

ck = torch.load(MODEL, map_location='cpu', weights_only=False)
sd = ck['state_dict']
tensors = {}
for i in range(3):
    w, b = fold(sd, i)
    tensors[f'conv{i+1}_w'] = {'shape': list(w.shape), 'b64': b64(w)}
    tensors[f'conv{i+1}_b'] = {'shape': list(b.shape), 'b64': b64(b)}
for key, src in [('fc1_w', 'head.1.weight'), ('fc1_b', 'head.1.bias'),
                 ('fc2_w', 'head.4.weight'), ('fc2_b', 'head.4.bias')]:
    a = sd[src].numpy().astype(np.float32)
    tensors[key] = {'shape': list(a.shape), 'b64': b64(a)}
out = {
    'format': 'ggwb-cnn-web-v1', 'model': 'o4-v9',
    'source_checkpoint': 'model-O4-v9.pt',
    'seed': ck.get('seed'), 'stage': 9,
    'classes': ck['classes'],
    'mean': [float(x) for x in np.asarray(ck['mean']).ravel()],
    'std': [float(x) for x in np.asarray(ck['std']).ravel()],
    'architecture': {
        'input_channels': 12, 'panel_h': 48, 'panel_w': 56,
        'crop_800x600': [120, 70, 680, 545],
        'blocks': [{'cin': 12, 'cout': 32, 'stride': 2},
                   {'cin': 32, 'cout': 64, 'stride': 1},
                   {'cin': 64, 'cout': 128, 'stride': 1}],
        'kernel': 3, 'padding': 1, 'pool': 2,
        'flatten': 128 * 3 * 3, 'hidden': 128,
        'batchnorm_folded': True},
    'tensors': tensors}
dst = os.path.join(WEB, 'model-o4-v9.json')
with open(dst, 'w') as f:
    json.dump(out, f)
n = sum(int(np.prod(t['shape'])) for t in tensors.values())
print(f'{dst}: {os.path.getsize(dst)} bajt, {n} suly, '
      f'{len(ck["classes"])} osztaly, seed {ck.get("seed")}')

# --- egyezesellenorzes az 5 valodi esemenyen ---
EVENTS_DIR = ('<local-path>'
              'platform/valodi-esemenyek')
TMP = '/tmp/ggwb-proof-v9'
os.makedirs(TMP, exist_ok=True)
WINDOWS = ['0.5', '1.0', '2.0', '4.0']
model = felismero.Net(len(ck['classes']))
model.load_state_dict(sd); model.eval()
mean = torch.from_numpy(np.asarray(ck['mean'], dtype=np.float32))
std = torch.from_numpy(np.asarray(ck['std'], dtype=np.float32))

def torch_probs(paths):
    chans = [felismero.panel(p) for p in paths]
    x = torch.from_numpy(np.concatenate(chans, axis=0)[None])
    with torch.no_grad():
        probs = torch.softmax(model((x.float() / 255.0 - mean) / std),
                              dim=1).numpy()[0]
    return [float(p) for p in probs]

event_ids = sorted(d for d in os.listdir(EVENTS_DIR)
                   if os.path.isdir(os.path.join(EVENTS_DIR, d)))
ref = {'events': []}
for eid in event_ids:
    paths = [os.path.join(EVENTS_DIR, eid, f'spectrogram_{w}.png')
             for w in WINDOWS]
    images = []
    for w, p in zip(WINDOWS, paths):
        im = Image.open(p).convert('RGBA')
        rgba_path = os.path.join(TMP, f'{eid}_{w}.rgba')
        pil_path = os.path.join(TMP, f'{eid}_{w}.panel')
        np.asarray(im, dtype=np.uint8).tofile(rgba_path)
        felismero.panel(p).tofile(pil_path)
        images.append({'rgba': rgba_path, 'pil_panel': pil_path,
                       'w': im.size[0], 'h': im.size[1]})
    probs = torch_probs(paths)
    order = np.argsort(-np.asarray(probs))
    ref['events'].append({
        'id': eid, 'images': images,
        'torch': {'classes': ck['classes'], 'probs': probs,
                  'top': [{'class': ck['classes'][i], 'prob': probs[i]}
                          for i in order[:3]]}})
with open(os.path.join(TMP, 'ref.json'), 'w') as f:
    json.dump(ref, f)

js_code = """
const fs = require('fs');
const GGWB = require(%r + '/ggwb-cnn.js');
const ref = JSON.parse(fs.readFileSync('/tmp/ggwb-proof-v9/ref.json', 'utf8'));
const model = GGWB.decodeModel(JSON.parse(
  fs.readFileSync(%r + '/model-o4-v9.json', 'utf8')));
const out = [];
for (const ev of ref.events) {
  const panels = [], panelDiffs = [];
  for (const img of ev.images) {
    const rgba = fs.readFileSync(img.rgba);
    const panel = GGWB.panelFromRGBA(new Uint8Array(rgba), img.w, img.h,
      (img.w === 800 && img.h === 600) ? [120, 70, 680, 545]
                                       : [0, 0, img.w, img.h]);
    const pil = fs.readFileSync(img.pil_panel);
    let maxDiff = 0, diffCount = 0;
    for (let i = 0; i < panel.length; i++) {
      const d = Math.abs(panel[i] - pil[i]);
      if (d > maxDiff) maxDiff = d;
      if (d > 0) diffCount++;
    }
    panelDiffs.push({max_diff: maxDiff, diff_pixels: diffCount,
                     total: panel.length});
    panels.push(panel);
  }
  const t0 = process.hrtime.bigint();
  const r = GGWB.predictPanels(model, panels);
  const ms = Number(process.hrtime.bigint() - t0) / 1e6;
  out.push({id: ev.id, panel_diffs: panelDiffs,
            js: {top: r.top, probs: r.probs,
                 uncertain: r.uncertain, ms}});
}
console.log(JSON.stringify(out));
""" % (WEB, WEB)
js = json.loads(subprocess.run(['node', '-e', js_code],
                               capture_output=True, text=True,
                               check=True).stdout)
rows, max_conf_diff, max_prob_diff = [], 0.0, 0.0
for ev_ref, ev_js in zip(ref['events'], js):
    assert ev_ref['id'] == ev_js['id']
    t, j = ev_ref['torch'], ev_js['js']
    conf_diff = abs(t['top'][0]['prob'] - j['top'][0]['prob'])
    prob_diff = max(abs(a - b) for a, b in zip(t['probs'], j['probs']))
    max_conf_diff = max(max_conf_diff, conf_diff)
    max_prob_diff = max(max_prob_diff, prob_diff)
    rows.append({
        'event': ev_ref['id'], 'torch_class': t['top'][0]['class'],
        'torch_conf': t['top'][0]['prob'],
        'js_class': j['top'][0]['class'], 'js_conf': j['top'][0]['prob'],
        'class_match': t['top'][0]['class'] == j['top'][0]['class'],
        'top3_match': [x['class'] for x in t['top']] ==
                      [x['class'] for x in j['top']],
        'conf_diff_pp': conf_diff * 100,
        'max_prob_diff_pp': prob_diff * 100, 'js_ms': j['ms']})
result = {
    'model': 'o4-v9', 'seed': ck.get('seed'), 'events': event_ids,
    'comparisons': rows,
    'summary': {
        'n_comparisons': len(rows),
        'class_matches': sum(r['class_match'] for r in rows),
        'top3_matches': sum(r['top3_match'] for r in rows),
        'max_conf_diff_percentage_points': max_conf_diff * 100,
        'max_prob_diff_percentage_points': max_prob_diff * 100,
        'panel_max_pixel_diff': max(
            d['max_diff'] for e in js for d in e['panel_diffs']),
        'panel_diff_values': sum(
            d['diff_pixels'] for e in js for d in e['panel_diffs']),
        'panel_total_values': sum(
            d['total'] for e in js for d in e['panel_diffs']),
        'js_ms_min': min(r['js_ms'] for r in rows),
        'js_ms_max': max(r['js_ms'] for r in rows)}}
with open(os.path.join(BASE, 'bizonyitas-v9-eredmeny.json'), 'w') as f:
    json.dump(result, f, indent=2, ensure_ascii=False)
for r in rows:
    print(f"{r['event']}: torch {r['torch_class']} "
          f"{r['torch_conf']:.4%} | JS {r['js_class']} "
          f"{r['js_conf']:.4%} | elteres {r['conf_diff_pp']:.6f} "
          f"szazalekpont | JS {r['js_ms']:.0f} ms")
print(json.dumps(result['summary'], indent=2, ensure_ascii=False))
