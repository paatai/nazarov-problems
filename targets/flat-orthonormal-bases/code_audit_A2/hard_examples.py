# Curated by Paata Ivanisvili
# Hostile audit A2 of N187, Theorem 6 on hard frequency sets (eps=1, a=1/2). J=[0,1] and J=[0,12].
import numpy as np, sys, time
from split_check import report
def cantor(m, ratio, base):          # 2^m points: two copies of level m-1 at distance base*ratio^(m-1)
    s = [0.0]
    for k in range(m): s = s+[x+base*ratio**k for x in s]
    return [(x, 1) for x in sorted(s)]
mode = sys.argv[1]; t0 = time.time(); Js = [(0.0, 1.0), (0.0, 12.0)]
def rep(name, Xi):
    for J in Js: report(name+' J=[0,%g]' % J[1], Xi, 1.0, J)
if mode == 'scales':                 # the example that forbids a cut at every gap: 0 and 2^i with multiplicity 2^i/K
    for K in (3.0, 6.0, 12.0):
        for M in (4, 6): rep('0, 2^i (mult 2^i/%g), i<=%d' % (K, M), [(0.0, 1)]+[(float(2**i), int(round(2**i/K))) for i in range(1, M+1) if round(2**i/K) >= 1])
if mode == 'cantor':
    for base in (5.0, 6.5, 8.0, 10.0):
        for r in (2.0, 2.3):
            for m in (3, 4, 5): rep('Cantor 2^%d pts, base %g ratio %g' % (m, base, r), cantor(m, r, base))
if mode == 'cantor3':                # ratio 2 above gives arithmetic progressions; here ratio 3 (standard Cantor set), also with double points
    for base in (4.0, 5.0, 6.5):
        for m in (3, 4): rep('Cantor3 2^%d pts, base %g ratio 3' % (m, base), cantor(m, 3.0, base))
    rep('Cantor3 2^4 double pts, base 9 ratio 3', [(x, 2) for x, _ in cantor(4, 3.0, 9.0)])
    report('Cantor3 2^5 pts, base 5 ratio 3 J=[0,1]', cantor(5, 3.0, 5.0), 1.0, (0.0, 1.0))
if mode == 'clusters':
    for n in (2, 4, 8):
        for d in (4.0, 5.0, 6.0, 8.0): rep('5 clusters of %d at distance %g n' % (n, d), [(k*d*n, n) for k in range(5)])
if mode == 'random':
    for N in (12, 24, 40):
        for dens in (3.0, 6.0, 12.0):
            rng = np.random.default_rng(int(N*dens)); rep('random N=%d mean gap %g' % (N, dens), [(float(x), 1) for x in np.sort(rng.random(N))*N*dens])
if mode == 'gaps':
    rep('tiny and huge gaps', [(0.0, 1), (1e-5, 1), (2e-5, 1), (1.0, 2), (9.0, 1), (9.0+1e-7, 1), (40.0, 3), (300.0, 1), (308.0, 1), (316.5, 1)])
    rep('cluster 12 next to single points', [(0.0, 12)]+[(26.0+7.5*k, 1) for k in range(8)])
    rep('cluster 20 next to single points', [(0.0, 20)]+[(41.0+7.5*k, 1) for k in range(10)])
print('time %.0f s' % (time.time()-t0))
