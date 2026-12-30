# Curated by Paata Ivanisvili
"""Own test (no proof) of the statement behind Theorem T: F := [log max_[0,1]|p| - int log|p|dw_E]/m - log(4/|E|) should be <= 0 for small |E|, all lists.  By Lemma 3.6 the maximiser has all m zeros in E, so p is given by
its zeros in E and its gaps; Nelder-Mead over both, several sets E with 1-3 intervals; n = 2..6.  Also the direct quotient sup_I|p|/sup_E'|p| (E' = best set of the same measure for this p) against (4/|E|)^m: t3_quotient.py.
The optimiser works with 20 nodes per interval; the reported value is computed again with 300 nodes (for spread > 2 pi p can have more than m zeros in E, and a coarse rule gives false positive values)."""
import sys, time, numpy as np, mpmath as mp
from scipy.optimize import minimize
sys.path.insert(0, __file__.replace("n129_T_audit_code/t2_functional.py", "n129_C2b_audit_code")); from t1_canonical_and_B import nodes, randE
mp.mp.dps = 60; rng = np.random.default_rng(int(sys.argv[1])); sec = float(sys.argv[2]); X = np.linspace(0, 1, 41)
def coef(L, t):
    m = len(t); A = mp.matrix(m, m); b = mp.matrix(m, 1)
    for i in range(m):
        for j in range(m): A[i, j] = mp.expj(L[j]*t[i])
        b[i] = -mp.expj(L[m]*t[i])
    return list(mp.lu_solve(A, b))+[mp.mpf(1)]
def setup(E, nq=20): t, w, e = nodes(E, 2000); c = np.array([(w*np.log(np.abs(t-b))).sum()-np.log(2)/2000 for a, b in E]); x, wt, _ = nodes(E, nq); return c, x, wt, 2*e          # U_E = c_j on the j-th interval (value at its right end point)
def F(u, g, E, st):
    c, x, wt, d = st; m = len(g); l = E[:, 1]-E[:, 0]; cs = np.r_[0, np.cumsum(l)]; s = np.sort(np.clip(u, 1e-6, 1-1e-6))*cs[-1]; j = np.minimum(np.searchsorted(cs, s, "right")-1, len(l)-1); t = E[j, 0]+s-cs[j]+np.arange(m)*1e-7*d
    L = [mp.mpf(0)]+[mp.mpf(float(v))+mp.mpf(k+1)*mp.mpf("1e-9") for k, v in enumerate(np.cumsum(g))]; T = [mp.mpf(float(v)) for v in t]; cc = coef(L, T); lq = lambda y: float(mp.log(abs(sum(a*mp.expj(b*mp.mpf(float(y))) for a, b in zip(cc, L)))+mp.mpf("1e-300")))
    top = max(lq(y) for y in X); smooth = sum(w*(lq(y)-np.log(np.abs(y-t)+1e-300).sum()) for y, w in zip(x, wt)); return (top-smooth-c[j].sum())/m-np.log(4/d)
best = {}; t0 = time.time(); cnt = 0
while time.time()-t0 < sec:
    n = 2+cnt % 5; m = n-1; d = [.001, .01, .05, .2, .5, .8][(cnt//5) % 6]; cnt += 1; K = rng.integers(1, 4)
    if K == 1: a = rng.choice([0, 1-d, (1-d)/2, rng.random()*(1-d)]); E = np.array([[a, a+d]])
    elif K == 2 and rng.random() < .6: q = rng.choice([.5, rng.random()*.8+.1]); E = np.array([[0, d*q], [1-d*(1-q), 1]])
    else: E = randE(K, d)
    st = setup(E); G = [(.01, .3), (.3, 3), (3, 9)][rng.integers(3)]
    f = lambda v: -F(np.abs(np.mod(v[:m]+1, 2)-1), np.clip(np.exp(v[m:]), 1e-3, 40), E, st)
    try: r = minimize(f, np.r_[rng.random(m), np.log(rng.uniform(*G, m))], method="Nelder-Mead", options={"maxiter": 60+25*m, "xatol": 1e-5, "fatol": 1e-6})
    except Exception: continue
    g = np.clip(np.exp(r.x[m:]), 1e-3, 40); S = g.sum(); val = F(np.abs(np.mod(r.x[:m]+1, 2)-1), g, E, setup(E, 300)); key = (d, "S<=.1m" if S <= .1*m else "S<=4m" if S <= 4*m else "S>4m")
    if val > best.get(key, (-9,))[0]: best[key] = (val, n, np.round(g, 2).tolist(), np.round(E, 4).tolist())
print(cnt, "optimisations"); [print("  |E|=%5.3f %-7s largest F = %+.4f   n=%d gaps %s E %s"%(*k, *v)) for k, v in sorted(best.items())]
