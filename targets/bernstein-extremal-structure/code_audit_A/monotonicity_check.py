# Curated by Paata Ivanisvili
"""Hostile audit A (EVIDENCE ONLY): formulas (10.1)-(10.3) of constructor_A.md and Corollary 6 at finite degree.
At finite m the identity E cosh psi_m(x) = sigma (F_m(ix) - (-ix)^p) is exact, so (10.1)-(10.3) hold exactly for psi_m with
f_k replaced by n^{p-2k} r_k; the derivatives of u, v are computed independently by central differences.
Also: harmonic-majorant bound 0 <= Im psi(z) - Im z' <= pi of Lemma 7.1 at random points of the quadrant.
Usage: python3 monotonicity_check.py p_num p_den m
"""
import sys
import random
from mpmath import mp, mpf, mpc, sinh, cosh, sin, cos, asin, acos, sqrt, pi, exp, log
from poly_structure import alternation, uv, polyval

num, den, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
p = mpf(num) / den
S = alternation(p, m)
n, sg, E = S['n'], S['sg'], S['e'] * mpf(S['n']) ** p
f = [S['r'][k] * mpf(n) ** (p - 2 * k) for k in range(m + 1)]
h = mpf(10) ** (-18)
worst2 = worst3 = mpf(0)
minN = mpf(10) ** 9
sgn_u = []
for x in [mpf(k) / 5 for k in range(1, 70)]:
    u, v = uv(S, x)
    up, vp = uv(S, x + h)
    um, vm = uv(S, x - h)
    du, dv = (up - um) / (2 * h), (vp - vm) / (2 * h)
    N = sum(abs(p - 2 * k) * abs(f[k]) * x ** (2 * k) for k in range(m + 1)) / E
    N2 = sum(sg * (-1) ** k * (p - 2 * k) * f[k] * x ** (2 * k) for k in range(m + 1)) / E
    q = sinh(u) ** 2 + sin(v) ** 2                      # |sinh psi|^2
    worst2 = max(worst2, abs(x * q * dv - sin(v) * (N * cosh(u) - p * cos(v))) / (x * q * abs(dv)))
    worst3 = max(worst3, abs(x * q * du - sinh(u) * (p * cosh(u) - N * cos(v))) / (x * q * abs(du) + 1))
    minN = min(minN, N - p)
    assert abs(N - N2) < mpf(10) ** (-30) * N
    assert dv > 0
    sgn_u.append(du > 0)
print(f"p={num}/{den} m={m}: (10.1) sign pattern exact, min(N-p) = {mp.nstr(minN,5)}; relative defect of (10.2) {mp.nstr(worst2,2)}, of (10.3) {mp.nstr(worst3,2)};"
      f" v'>0 at all points; u'>0 at all points: {all(sgn_u)}")

# Lemma 7.1, Step 1 at random points: 0 <= Re Theta(t) - 2M Re arcsin(sqrt t) <= pi, Theta followed continuously from t = 0
random.seed(1)
mp.dps = 30
al, e, r, M = S['al'], S['e'], S['r'], S['M']
G = lambda t: sg * (polyval(r, t) - exp(al * log(t))) / e
lo, hi = mpf(10), mpf(-10)
for _ in range(12):
    R, th = mpf(10) ** random.uniform(-3, 1.5), random.uniform(0.02, 0.98) * pi
    K = 1500
    w = mpc(0, 0)
    prev = None
    for k in range(1, K + 1):
        t = R * (mpf(k) / K) ** 4 * mpc(cos(th), sin(th))
        c = acos(G(t))
        cands = [s * c + 2 * pi * j for s in (1, -1) for j in range(-1, M + 2)]
        cands = [z for z in cands if z.imag > -mpf(10) ** (-20)]
        w = min(cands, key=lambda z: abs(z - w))
    B = w.real - 2 * M * asin(sqrt(t)).real
    lo, hi = min(lo, B), max(hi, B)
print(f"   Lemma 7.1 at 12 random points of the half-plane: B between {mp.nstr(lo,6)} and {mp.nstr(hi,6)} (must lie in [0, pi])")
