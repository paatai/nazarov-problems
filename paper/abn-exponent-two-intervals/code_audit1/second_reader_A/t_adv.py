# Curated by Paata Ivanisvili
"""Adversarial minimisation: Theorem 4.8 (one- and two-sided, up to 3+1 points), Prop. 4.7 ratio, Lemma 4.3, Lemma 4.5.
A negative relative slack below rounding (-1e-9) would be a counterexample. Control: a replaced by 1.02 a must go negative."""
import numpy as np, sys, time
from scipy.optimize import minimize
import comb
from comb import *
from t_recheck import setres, mvals
setres(2000, 400)     # resolved for the relative gaps allowed below (the first version had 200/80 nodes and gaps to 1e-5: false alarms, see t_recheck.py)

rng = np.random.default_rng(int(sys.argv[1]))
T = float(sys.argv[2])

def a2(D): return 2 * np.sqrt(D * (1 + D)) / (1 + 2 * D)

def build(x, N):
    x = np.clip(x, -2.5, 1.0)
    l, g = 10 ** x[:N], 10 ** x[N:2 * N - 1]
    out, s = [], 0
    for i in range(N):
        out.append([s, s + l[i]]); s += l[i] + (g[i] if i < N - 1 else 0)
    E = np.array(out)
    return E / l.sum()

def slack48(E, i0, fac=1.0):
    C = Comb(E)
    s = C.L - 2 * C.h[i0]
    for j in range(i0 + 1, len(E)):
        s -= 2 * fac * a2((E[j, 0] - E[j - 1, 1]) / C.L) * C.h[j]
    for j in range(i0 - 1, -1, -1):
        s -= 2 * fac * a2((E[j + 1, 0] - E[j, 1]) / C.L) * C.h[j]
    return s / (C.L - (E[i0, 1] - E[i0, 0]))

def ratio47(E):
    C = Comb(E)
    x = C.xi[-1]
    vel = 1 / (C.kappa()[-1] * (E.reshape(-1) - x))
    return np.sum(vel[1::2] - vel[0::2]) / (2 * a2((E[-1, 0] - E[-2, 1]) / C.L)) - 1

def l45(E):
    CM, CE = Comb(E[:-1]), Comb(E)
    return np.min((CE.xi[:-1] - CM.xi) / (E[:-1, 1] - E[:-1, 0]))

best = {}
t0 = time.time()
n = 0
while time.time() - t0 < T:
    n += 1
    N = int(rng.integers(2, 6)); i0 = int(rng.integers(0, N))
    x0 = np.concatenate([rng.uniform(-2.5, 0.5, size=N), rng.uniform(-2.5, 0.8, size=N - 1)])
    for name, F in (("Thm4.8", lambda E: slack48(E, i0)), ("control a*1.02", lambda E: slack48(E, i0, 1.02)), ("Prop4.7 ratio-1", ratio47), ("Lemma4.5 shift", l45)):
        def f(x):
            try:
                return F(build(x, N))
            except Exception:
                return 1.0
        try:
            s = minimize(f, x0, method="Nelder-Mead", options=dict(maxiter=250))
        except Exception:
            continue
        if s.fun < best.get(name, (9,))[0]:
            best[name] = (float(s.fun), N, i0, build(s.x, N).tolist())
for k, v in best.items():
    print(k, "min = %.6g" % v[0], "N", v[1], "i0", v[2], np.round(np.array(v[3]), 5).tolist())
    if k in ("Thm4.8", "Prop4.7 ratio-1", "Lemma4.5 shift"):
        print("     40 digits at this point (slack 4.8, ratio 4.7 - 1, shift 4.5):", mvals(v[3], v[2]), flush=True)
print("starts", n)
