# Curated by Paata Ivanisvili
# The sharpest test of Theorem 1.3(i), n = 1: for a random set A and every component of A let x be the right end point of the sharp-core in this component,
# and let nu ~ e^{sr} on (0,z) be the measure for which condition (5.1) at x is tight.  Take mu = nu.  Theorem 1.3(i): quotient >= 1; if no other points of
# the core lie in (x,z) and no point of B lies in (0,x), it must be EQUAL to 1.  Masses are computed with 60 digits.
import numpy as np, warnings, sys, time
from mpmath import mp, mpf, exp
from fast_sharp import core
warnings.filterwarnings('ignore'); mp.dps = 60; rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
allq = []; eq = []; t0 = time.time()
for it in range(N):
    delta = float(rng.uniform(.05, .95)); m = int(rng.integers(1, 7)); x = np.sort(rng.random(2*m)); w = rng.random()**2
    B = [(float(a), float(a+(b-a)*w)) for a, b in zip(x[::2], x[1::2])]
    c, a1, a2 = core(B, delta, info=True); ends = [0.0]+[t for iv in B for t in iv]+[1.0]
    for k in range(m):
        j, s = a1[k]; z = B[j][1]
        if not np.isfinite(s) or abs(s) > 3e3: continue
        s = mpf(float(s)); M = lambda a, b: (exp(s*(b-z))-exp(s*(a-z)))/s if s != 0 else mpf(b)-mpf(a)
        cut = lambda I: sum(M(mpf(a), min(mpf(b), mpf(z))) for a, b in I if a < min(b, z))
        T = M(mpf(0), mpf(z)); mc = cut(c)/T; mA = cut([(ends[i], ends[i+1]) for i in range(0, len(ends), 2)])/T
        if mc <= 0: continue
        Q = mA/mc**mpf(delta); allq.append(float(Q-1))
        inside = [I for I in c if I[0] < z]
        if k == 0 and len(inside) == 1 and inside[0][0] == 0.0 and abs(inside[0][1]-c[0][1]) < 1e-15 and 1e-3 < mc < 1-1e-3: eq.append(float(Q-1))
allq = np.array(allq); eq = np.array(eq)
print("seed %s: %d sets, %d tight measures: smallest quotient - 1 = %.1e, number below -1e-9: %d" % (sys.argv[1], N, len(allq), allq.min(), (allq < -1e-9).sum()))
print("   outer component, nontrivial core, no other core points: %d cases, quotient - 1 between %.1e and %.1e (must be 0); %.0fs" % (len(eq), eq.min(), eq.max(), time.time()-t0))
