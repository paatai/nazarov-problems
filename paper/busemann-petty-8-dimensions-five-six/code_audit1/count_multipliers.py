# Curated by Paata Ivanisvili
# Largest number of non-zero multipliers eta_H in the certificates of the three files (first proof) and of the second proof.
import json
import os
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', '')
def nz(v): return sum(1 for x in v if x)
best = {}
def upd(k, name, c): 
    v = nz(c); best[k] = max(best.get(k, (0, '')), (v, name))
for c in json.load(open(C+'p8_n5_certificates.json')):
    for k, z in c.items():
        if k in ('empty', 'N1', 'b', 'b1', 'T', 'D1', 'v'): upd('n5', k, z[2])
        if k == 'far': [upd('n5 region', k, t[2]) for t in z]
        if k == 'final':
            for f in z:
                if f[0] != 'D1>DT': upd('n5', 'F', f[2]['eta'])
for c in json.load(open(C+'p8_n6_certificates.json')):
    for k, z in c.items():
        if isinstance(z, list) and len(z) >= 2 and isinstance(z[1], list): upd('n6', k, z[1])
r = json.load(open(C+'region_n6.json'))
for k, z in r.items():
    if isinstance(z, list) and len(z) == 3 and isinstance(z[2], list) and k != 'far': upd('n6 region', k, z[2])
    if k == 'far': [upd('n6 region', k, t[2]) for t in z]
S = json.load(open(C+'second_n6_certificates.json'))
for s in S['strips']:
    for k in ('lo', 'hi'): upd('second', 'strip '+k, s[k][2:] if False else s[k][2:])
for c in S['cells']:
    if c['kind'] == 'empty': upd('second', 'E', c['E'][1:]); continue
    for k in ('b',): 
        if k in c: upd('second', 'F', c[k])
    for k in ('cu', 'cd', 'cX', 'cY'):
        if k in c: upd('second', k, c[k][2:])
    for z in c['cM']: upd('second', 'mu', z[2:])
for k, v in best.items(): print(k, v)
