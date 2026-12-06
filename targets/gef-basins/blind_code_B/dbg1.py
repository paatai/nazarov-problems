import numpy as np, time, pickle
from explore import *
from gef_land import GEFLand
L = GEFLand(100)
sk = skeleton(L, R=5.0)
pickle.dump((L.c, sk), open('sk100.pkl','wb'))
mres = analyse_max(L, sk, Rin=3.0)
for r in mres:
    im = r[0]; m = r[1]
    br, arcs, cons = max_arcs(L, sk, im)
    print('max', im, m, 'deg', len(br), 'cons', cons)
    for b in br: print('   ang %.3f sad %d sgn %d zl %d zr %d' % b)
    th, hit = max_circle_zeros(L, m, r=0.03, nth=1440)
    # compress
    seq = []
    for h in hit:
        if not seq or seq[-1] != h: seq.append(h)
    print('   circle seq', seq)
