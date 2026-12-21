"""Evidence only. Summarise /tmp/avl_audit/mc/*.txt written by torus_mc.py.

For each (b, d): mean N, Var N / d, Var Ntilde / d, Var N4 / d, Var(2N - Ntilde) / d, with bootstrap standard errors.
Constructor's prediction (Theorem V_X(a), (d)): Var N / d -> pi^2 sqrt(b) s2, Var Ntilde / d -> 4 pi^2 sqrt(b) s2,
Var(2N - Ntilde) / d -> 0, with s2 = sigma^2_BF(2) in [0.0145, 0.016] (N094 sheet, Monte Carlo).
Parameter-free checks: Var Ntilde / Var N -> 4 (not 2); Var N(b=2) / Var N(b=1) -> sqrt 2 at equal d (not 1 or 2).
Negative control: the naive area rule on S^1 x S^1 (4 pi^2 s2) fails for N4; the lift rule (16 pi^2 s2) is expected.
"""
import glob
import re
import numpy as np

rng = np.random.default_rng(0)


def boot(x, f, B=400):
    n = len(x)
    vals = [f(x[rng.integers(0, n, n)]) for _ in range(B)]
    return f(x), np.std(vals)


rows = {}
for fn in sorted(glob.glob("/tmp/avl_audit/mc/b*_d*.txt")):
    m = re.search(r"b(\d)_d(\d+)\.txt", fn)
    b, d = int(m.group(1)), int(m.group(2))
    a = np.loadtxt(fn, ndmin=2)
    if a.size == 0:
        continue
    rows[(b, d)] = a

s2lo, s2hi = 0.0145, 0.016
print("pred Var N/d: b=1 [%.3f, %.3f], b=2 [%.3f, %.3f]" % (np.pi**2 * s2lo, np.pi**2 * s2hi,
      np.pi**2 * np.sqrt(2) * s2lo, np.pi**2 * np.sqrt(2) * s2hi))
print(" b   d     n   E[N]/d   VarN/d        VarNt/d       VarN4/d       Var(2N-Nt)/d   VarNt/VarN")
for (b, d), a in sorted(rows.items()):
    N, Nt, N4 = a[:, 0], a[:, 1], a[:, 2]
    vN = boot(N, np.var)
    vNt = boot(Nt, np.var)
    vN4 = boot(N4, np.var)
    vC = boot(2 * N - Nt, np.var)
    r = boot(np.stack([N, Nt], 1), lambda z: np.var(z[:, 1]) / np.var(z[:, 0]))
    print("%2d %4d %5d  %.4f  %.4f(%.4f) %.4f(%.4f) %.4f(%.4f) %.4f(%.4f)  %.3f(%.3f)" % (
        b, d, len(N), N.mean() / d, vN[0] / d, vN[1] / d, vNt[0] / d, vNt[1] / d, vN4[0] / d, vN4[1] / d,
        vC[0] / d, vC[1] / d, r[0], r[1]))

print("\nratio Var N(b=2) / Var N(b=1) at equal d (prediction sqrt 2 = 1.414):")
for d in sorted({d for (b, d) in rows}):
    if (1, d) in rows and (2, d) in rows:
        v1, e1 = boot(rows[(1, d)][:, 0], np.var)
        v2, e2 = boot(rows[(2, d)][:, 0], np.var)
        q = v2 / v1
        print("  d=%d  %.3f +- %.3f" % (d, q, q * np.hypot(e1 / v1, e2 / v2)))

res = sorted(glob.glob("/tmp/avl_audit/mc/res_d80_ppl*.txt"))
if len(res) == 2:
    a6, a12 = np.loadtxt(res[0], ndmin=2), np.loadtxt(res[1], ndmin=2)
    if a6.shape == a12.shape and a6.size:
        agree = (a6 == a12).all(axis=1).mean()
        print("\ngrid check d=80 (same samples, 6 vs 12 points per correlation length): all three counts agree in %.1f%% of %d samples;"
              " max |dN| = %d" % (100 * agree, len(a6), np.abs(a6[:, 0] - a12[:, 0]).max()))
