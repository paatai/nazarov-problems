# Curated by Paata Ivanisvili
"""python3 moreparts.py n k : (parts of n stopped) the open boxes of dimension n are distributed over k parts; new part directories are created if necessary (more processes for one dimension)"""
import json, sys, glob, os
n, k = int(sys.argv[1]), int(sys.argv[2]); D = '../data'; F = ['%s/part_n%d_%d/n%d_state.json' % (D, n, i, n) for i in range(k)]; S = []
S0 = json.load(open(F[0]))
for i, f in enumerate(F):
    if os.path.exists(f): S.append(json.load(open(f)))
    else: os.makedirs(os.path.dirname(f)); S.append(dict(S0, todo=[], done=0, empty=0, sdp=0, fail=0, pre=100000 * (i + 1), cpu=0.0, pieces=0, amin=1.0, log=[])); S[-1].pop('stuck', None)
T = {}
for s in S:
    for t in s['todo'] + s.get('stuck', []): T[tuple(t[0])] = 1
    s.pop('stuck', None)
T = sorted(([list(b), None, []] for b in T), key=lambda t: -abs(float(t[0][0]) + float(t[0][1]) - 1.96) - abs(float(t[0][2]) + float(t[0][3]) - 2.28))
for i, (f, s) in enumerate(zip(F, S)): s['todo'] = T[i::k]; json.dump(s, open(f, 'w'))
print(n, 'open', len(T), 'parts', k)
