# Curated by Paata Ivanisvili
"""Direct test of Theorems T and S for n = 2..6 (extended precision, no proof): sup_I|p|/sup_E|p| * (|E|/4)^(n-1) for I = [0,1] and the best set E of measure delta for p (a sublevel set), maximised over zeros (real or complex) and
gaps (also almost repeated frequencies) by Nelder-Mead from random starts.  Theorem T claims <= 1 for small delta, Theorem S <= 1 for all delta if the spread is small."""
import sys, time, numpy as np, mpmath as mp
from scipy.optimize import minimize
mp.mp.dps = 34; rng = np.random.default_rng(int(sys.argv[1])); sec = float(sys.argv[2]); LD = np.clongdouble; G0 = np.concatenate([(np.arange(2400)+.5)/2400]).astype(np.longdouble)
def ratio(z, g, d):
    m = len(g); L = [mp.mpf(0)]+[mp.mpf(float(v))+(k+1)*mp.mpf("1e-7") for k, v in enumerate(np.cumsum(g))]; Z = [mp.mpc(complex(v))+k*mp.mpf("1e-8") for k, v in enumerate(z)]; A = mp.matrix(m, m); b = mp.matrix(m, 1)
    for i in range(m):
        for j in range(m): A[i, j] = mp.expj(L[j]*Z[i])
        b[i] = -mp.expj(L[m]*Z[i])
    c = list(mp.lu_solve(A, b))+[mp.mpf(1)]; s = max(abs(v) for v in c); v = np.zeros(len(G0), LD)
    for a, l in zip(c, L): a = a/s; v += (np.longdouble(mp.nstr(a.real, 25))+LD(1j)*np.longdouble(mp.nstr(mp.mpc(a).imag, 25)))*np.exp(LD(1j)*np.longdouble(mp.nstr(l, 25))*G0)
    w = np.abs(v); k = max(1, int(round(d*len(G0)))); return float(w.max()/np.partition(w, k-1)[k-1])
best = {}; t0 = time.time(); cnt = 0
while time.time()-t0 < sec:
    n = 2+cnt % 5; m = n-1; d = [.03, .1, .3, .6, .9][(cnt//5) % 5]; cnt += 1
    if n >= 5 and d < .05: continue
    G = [(1e-6, .05), (.05, 1.), (1., 8.)][rng.integers(3)]; x0 = np.r_[rng.choice([0, 1])+rng.normal(size=m)*d*.5 if rng.random() < .5 else rng.random(m), rng.normal(size=m)*d*.1, np.log(rng.uniform(*G, m))]
    try: r = minimize(lambda v: -np.log(ratio(v[:m]+1j*v[m:2*m], np.clip(np.exp(v[2*m:]), 1e-6, 30), d))-m*np.log(d/4), x0, method="Nelder-Mead", options={"maxiter": 70+30*m})
    except Exception: continue
    g = np.clip(np.exp(r.x[2*m:]), 1e-6, 30); key = (d, "S<=.1m" if g.sum() <= .1*m else "S>.1m"); val = np.exp(-r.fun)
    if val > best.get(key, (0,))[0]: best[key] = (val, n, np.round(g, 2).tolist())
print(cnt, "optimisations"); [print("  |E|=%4.2f %-7s largest quotient*(|E|/4)^(n-1) = %.4f  (n=%d, gaps %s)"%(*k, *v)) for k, v in sorted(best.items())]
