# Curated by Paata Ivanisvili
"""python3 redo.py n [rounds] : (parts of n must be stopped) all open boxes of the parts of n are united with neighbours (cover.coarsen) and distributed again"""
import json, sys, glob
import cover as C
n = int(sys.argv[1]); F = sorted(glob.glob('../data/part_n%d_*/n%d_state.json' % (n, n))); S = [json.load(open(f)) for f in F]; T = {}
for s in S:
    for t in s['todo'] + s.get('stuck', []): T[tuple(t[0])] = 1
    s.pop('stuck', None)
T = [[list(b), None, []] for b in sorted(T, key=lambda b: (float(b[0]), float(b[2]), float(b[4])))]; k = len(T)
for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 1): T = C.coarsen(T, wmax=n >= 38)
T.sort(key=lambda t: -abs(float(t[0][0]) + float(t[0][1]) - 1.96) - abs(float(t[0][2]) + float(t[0][3]) - 2.28))
for i, (f, s) in enumerate(zip(F, S)): s['todo'] = T[i::len(F)]; json.dump(s, open(f, 'w'))
print(n, 'open boxes', k, '->', len(T))
