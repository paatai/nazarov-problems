# Curated by Paata Ivanisvili
"""python3 repair.py n : repairs the files of dimension n after interrupted runs, before the final check (nothing is trusted here; check_cover.py verifies everything again):
broken lines are dropped, leaves whose V-mode references are missing or do not contain them are dropped, then every part of the root rectangle which is not covered is put on the todo list and proved with the driver maine"""
import json, sys, os
import cover as C, check_cover as K
from rig import Q
from certify import str_q
n = int(sys.argv[1]); D = C.DATA; pf, cf, sf = (os.path.join(D, 'n%d_%s' % (n, z)) for z in ('pre.jsonl', 'certs.jsonl', 'state.json'))
def load(f):
    out = []; bad = 0
    for z in open(f) if os.path.exists(f) else ():
        try: out.append(json.loads(z)); continue
        except ValueError: bad += 1
        for k, y in enumerate(z.split('{"n":')[1:]):                 # a broken line may be followed by a good one without a line break
            try: out.append(json.loads('{"n":' + y))
            except ValueError: pass
    return out, bad
P, b1 = load(pf); L, b2 = load(cf); by = {}; dup = 0
for p in P:
    if p['id'] in by: dup += 1
    by[p['id']] = p
bx = lambda c: [Q(z) for z in c['box'] + c.get('iota', ['0', '2'])]
inside = lambda b, B: all(B[k] <= b[k] and b[k + 1] <= B[k + 1] for k in (0, 2, 4))
badp = set(i for i, p in by.items() if any(j not in by or not inside(bx(p), bx(by[j])) for j in p.get('pre', [])))
while True:
    more = set(i for i, p in by.items() if i not in badp and any(j in badp for j in p.get('pre', [])))
    if not more: break
    badp |= more
good = [c for c in L if not any(j not in by or j in badp or not inside(bx(c), bx(by[j])) for j in c.get('pre', []))]; S = json.load(open(sf)); root = [Q(z) for z in S['root']]; todo = []
B = [bx(c) for c in good]
while True:
    ok, w = K.covered(B, root)
    if ok: break
    a, b, c, d = w; H = [z for z in B if z[0] <= a and z[1] >= b and z[2] <= c and z[3] >= d]; pos = Q('0'); gap = None
    for i1, i2 in sorted((z[4], z[5]) for z in H):
        if i1 > pos: gap = (pos, i1); break
        if i2 > pos: pos = i2
    if gap is None: gap = (pos, Q('2'))
    t = [a, b, c, d, gap[0], gap[1]]; todo.append([[str_q(z) for z in t], None, []]); B.append(t)
print('n', n, 'broken lines', b1 + b2, 'double ids', dup, 'bad V-mode entries', len(badp), 'dropped leaves', len(L) - len(good), 'holes', len(todo), [t[0] for t in todo][:12], flush=True)
if todo or b1 + b2 or dup or badp or len(good) < len(L):
    os.replace(cf, cf + '.old'); open(cf, 'w').write(''.join(json.dumps(c, separators=(',', ':')) + '\n' for c in good))
    os.replace(pf, pf + '.old'); open(pf, 'w').write(''.join(json.dumps(p, separators=(',', ':')) + '\n' for i, p in by.items() if i not in badp))
S['todo'] = todo; json.dump(S, open(sf, 'w')); sys.exit(0 if not todo or C.maine(n, 1500) == 0 else 3)
