"""Writer's checks for paper/busemann-petty-5 (main.tex).

Part 1 extracts from the stored JSON outputs every summary number quoted in Section 5 of the paper.
Part 2 checks a few closed-form facts used in Sections 2-4 (exact or to rounding).
Run from this directory:  python3 writer_checks.py > writer_checks.txt
"""
import json
import math
import os
from fractions import Fraction

import numpy as np
import sympy as sp
from scipy.special import eval_gegenbauer, gamma

here = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(here, name)) as f:
        return json.load(f)


print("Part 1. Summaries of the stored outputs")

# 1a. iteration of T: K -> (IK)^o, normalised (rev_iterate_3.0_4.0.json)
it = load("rev_iterate_3.0_4.0.json")
for n in ("3.0", "4.0"):
    keys = [k for k in it if k.startswith(f"n={n} ")]
    res40 = max(it[k]["last"]["res"] for k in keys)
    conv = all(it[k]["after5"]["convex"] and it[k]["last"]["convex"] for k in keys)
    fail0 = [k.split(" ", 1)[1] for k in keys if not it[k]["first"]["convex"]]
    print(f"  iteration n={n}: {len(keys)} starts, max residual after 40 steps = {res40:.2e}, "
          f"convex after 5 and 40 steps in all runs: {conv}; convexity test fails at step 0 for {len(fail0)}: {', '.join(fail0)}")
for n, rate in (("3.0", 0.75), ("4.0", 0.6)):
    tr = it[f"n={n} cylinder"]["res_trace"]
    ratios = [tr[i + 1] / tr[i] for i in range(len(tr) - 1) if tr[i + 1] >= 1e-6]
    print(f"  cylinder n={n}, residual every 5 steps:", " ".join(f"{x:.3g}" for x in tr))
    print("  successive ratios (residuals >= 1e-6):", " ".join(f"{x:.3f}" for x in ratios), f"; ({rate})^5 = {rate ** 5:.4f}")

# 1b. least-squares search (newton_rev.json)
nw = load("newton_rev.json")
good = [k for k in nw if nw[k]["res"] <= 1e-12]
bad = [k for k in nw if nw[k]["res"] > 1e-12]
print(f"  least squares: {len(good)}/{len(nw)} runs with residual <= 1e-12 (max {max(nw[k]['res'] for k in good):.2e});"
      f" others: " + ", ".join(f"{k} res={nw[k]['res']:.2e}" for k in bad))

# 1c. Santalo functional on bodies of revolution (lyapunov_test.json, santalo_random.json) and in R^3 (santalo_3d.json)
lt = load("lyapunov_test.json")
sr = load("santalo_random.json")
s3 = load("santalo_3d.json")
rev = []
ctrl = []
for src, d in (("lyapunov_test", lt), ("santalo_random", sr)):
    for k, v in d.items():
        rec = (src, k, v["Psi_K"], v["Psi_IK"])
        (ctrl if k.split(" ", 1)[1].startswith("ellipse") else rev).append(rec)
three = [("santalo_3d", k, v["Psi_K"], v["Psi_IK"]) for k, v in s3.items() if k not in ("ball", "ellipsoid_1_2_0.5")]
ctrl3 = [("santalo_3d", k, v["Psi_K"], v["Psi_IK"]) for k, v in s3.items() if k in ("ball", "ellipsoid_1_2_0.5")]
allc = rev + three
dup = sorted(set(lt) & set(sr))
same = all(lt[k]["Psi_K"] == sr[k]["Psi_K"] and lt[k]["Psi_IK"] == sr[k]["Psi_IK"] for k in dup)
print(f"  Santalo: non-ellipsoidal cases: {len(rev)} bodies of revolution + {len(three)} in R^3 = {len(allc)};"
      f" Psi(IK) > Psi(K) in {sum(1 for r in allc if r[3] > r[2])}")
print(f"  cases in both lyapunov_test and santalo_random: {', '.join(dup)} (identical values: {same});"
      f" distinct bodies-of-revolution cases: {len(rev) - len(dup)}")
m = min(rev, key=lambda r: r[3] - r[2])
md = dict(lt, **sr)[m[1]]
print(f"  smallest margin (bodies of revolution): {m[3] - m[2]:.2e} ({m[0]}: {m[1]}; its deficit 1-Psi(K) = {1 - md['Psi_K']:.2e})")
for src, d in (("lyapunov_test", lt), ("santalo_random", sr)):
    sub = [r for r in rev if r[0] == src]
    ms = min(sub, key=lambda r: r[3] - r[2])
    print(f"    smallest margin within {src}: {ms[3] - ms[2]:.2e} ({ms[1]})")
cyl3 = s3["cylinder"]
cylr = sr["n=3.0 cylinder"]
print(f"  R^3 cylinder, 3d code vs code for bodies of revolution: |dPsi(K)| = {abs(cyl3['Psi_K'] - cylr['Psi_K']):.1e},"
      f" |dPsi(IK)| = {abs(cyl3['Psi_IK'] - cylr['Psi_IK']):.1e}")
m3 = min(three, key=lambda r: r[3] - r[2])
print(f"  smallest margin (R^3): {m3[3] - m3[2]:.4f} ({m3[1]})")
print(f"  ellipsoid controls (revolution): {len(ctrl)} cases, max |Psi(IK)-Psi(K)| = {max(abs(r[3] - r[2]) for r in ctrl):.2e}")
print("  R^3 controls: " + ", ".join(f"{r[1]}: Psi(K)={r[2]:.5f} Psi(IK)={r[3]:.5f}" for r in ctrl3))
for k in ("cube", "octahedron", "cuboctahedron", "prism_hex", "l1.2", "l1.5", "l3.0", "l6.0", "cylinder"):
    print(f"    {k}: {s3[k]['Psi_K']:.4f} -> {s3[k]['Psi_IK']:.4f}")
rnd = [r for r in three if r[1].startswith("random")]
print(f"    random polytopes: margins {min(r[3] - r[2] for r in rnd):.3f} to {max(r[3] - r[2] for r in rnd):.3f}")
for n in ("3.0", "4.0", "5.0", "6.0"):
    sub = [r for r in rev if r[1].startswith(f"n={n} ")]
    q = max(math.log(r[3]) / math.log(r[2]) for r in sub if 1 - r[2] > 1e-3)
    dr = max((1 - r[3]) / (1 - r[2]) for r in sub if 1 - r[2] > 1e-3)
    print(f"  bodies of revolution n={n}: {len(sub)} cases, max q = {q:.3f}, max deficit ratio = {dr:.3f}, 9/(n+1)^2 = {9 / (float(n) + 1) ** 2:.4f}")
q3 = max((math.log(r[3]) / math.log(r[2]), r[1]) for r in three)
d3 = max(((1 - r[3]) / (1 - r[2]), r[1]) for r in three)
print(f"  R^3: max q = {q3[0]:.3f} ({q3[1]}), max deficit ratio = {d3[0]:.3f} ({d3[1]})")
band = {k: v for k, v in lt.items() if "band" in k}
for k, v in lt.items():
    if "band" in k or k.endswith("cylinder"):
        print(f"  Banach-Mazur ({k}): d(K)-1 = {v['d_K'] - 1:.3e}, d(IK)-1 = {v['d_IK'] - 1:.3e}")

print()
print("Part 2. Closed-form checks")

# 2a. c_n = 2|S^{n-3}|/(n-1) and the ball: c_n * int_0^1 (1-x^2)^{(n-4)/2} dx = kappa_{n-1}
def sphere_area(m):  # |S^m|
    return 2 * math.pi ** ((m + 1) / 2) / gamma((m + 1) / 2)


def kappa(m):
    return math.pi ** (m / 2) / gamma(m / 2 + 1)


for n in range(3, 9):
    cn = 2 * sphere_area(n - 3) / (n - 1)
    integral = 0.5 * math.gamma(0.5) * math.gamma((n - 2) / 2) / math.gamma((n - 1) / 2)
    print(f"  n={n}: c_n = {cn:.6f}, c_n*int = {cn * integral:.12f}, kappa_(n-1) = {kappa(n - 1):.12f}")

# 2b. R^4: the ellipsoid (R,R,R,Z) satisfies H(s) G(s) = Z R^3 s; H'(1-) = R - Z^2/R; endpoint curvature radii
R, Z, s, t = sp.symbols("R Z s t", positive=True)
H = sp.sqrt(Z ** 2 + (R ** 2 - Z ** 2) * s ** 2)        # support function of the ellipse at normal angle arcsin(s)
g = (R * Z / sp.sqrt(R ** 2 * t ** 2 + Z ** 2 * (1 - t ** 2))) ** 3   # rho(arccos t)^3 for the ellipse
G = R ** 3 * Z * s / sp.sqrt(Z ** 2 + (R ** 2 - Z ** 2) * s ** 2)       # candidate for int_0^s g
print("  ellipse: G(0) =", G.subs(s, 0), "; simplify(G' - g(s)) =", sp.simplify(sp.diff(G, s) - g.subs(t, s)))
print("  ellipse: simplify(H*G - Z*R^3*s) =", sp.simplify(H * G - Z * R ** 3 * s))
print("  ellipse: H'(1) - (R - Z^2/R) =", sp.simplify(sp.diff(H, s).subs(s, 1) - (R - Z ** 2 / R)))
y = sp.symbols("y")
X = R * sp.sqrt(1 - y ** 2 / Z ** 2)
print("  ellipse curvature radius at (R,0) minus Z^2/R:", sp.simplify(-1 / sp.diff(X, y, 2).subs(y, 0) - Z ** 2 / R))

# 2c. Funk-Hecke multipliers lambda_k = P_k^{(n)}(0) for even k and q_k; (n-1)|lambda_k| <= 3/(n+1) for k >= 4
worst = 0.0
for n in range(3, 11):
    for k in range(4, 41, 2):
        lam = eval_gegenbauer(k, (n - 2) / 2, 0.0) / eval_gegenbauer(k, (n - 2) / 2, 1.0)
        exact = (-1) ** (k // 2) * math.prod(range(1, k, 2)) / math.prod(range(n - 1, n + k - 2, 2))
        assert abs(lam - exact) < 1e-12
        worst = max(worst, (n - 1) * abs(lam) * (n + 1) / 3)
        qk = Fraction(n, 2) * (k * (k + n - 2) - 2 * n)
        assert qk > 0
print(f"  multipliers: exact formula matches Gegenbauer values (n=3..10, even k=4..40);"
      f" max of (n-1)|lambda_k|/(3/(n+1)) = {worst:.12f}; all q_k > 0")
print("  R^3, phi = P_k: predicted second-order coefficients of Psi(K)/Psi(B), Psi(IK)/Psi(B):")
for k in (4, 6):
    n = 3
    qk = Fraction(n, 2) * (k * (k + n - 2) - 2 * n)
    lam = Fraction((-1) ** (k // 2) * math.prod(range(1, k, 2)), math.prod(range(n - 1, n + k - 2, 2)))
    print(f"    k={k}: {float(-qk / (2 * k + 1)):.4f}, {float(-qk * (n - 1) ** 2 * lam ** 2 / (2 * k + 1)):.4f}")

# 2d. the linearised R^4 recursion terminates: a_{k+1} = ((2k+1)^2 - 9)/(2(k+1)(2k+1)) a_k
print("  linearised R^4 recursion factor at k=1:", Fraction((2 * 1 + 1) ** 2 - 9, 2 * 2 * 3))

# 2e. the cube: A(theta_t) = (4 - |eps|) sqrt(2 + eps^2), eps = sqrt(2) tan t; one-sided slopes and the kink
A = lambda tt: (4 - abs(math.sqrt(2) * math.tan(tt))) * math.sqrt(2 + 2 * math.tan(tt) ** 2)
for h in (1e-4, 1e-6):
    print(f"  cube: (A(t)-A(0))/t = {(A(h) - A(0)) / h:.6f}, (A(-t)-A(0))/t = {(A(-h) - A(0)) / h:.6f}, t={h:g}")

# 2f. n = 3 polar facet: h_Z(w) = R^3 (2 tan nu0/R) int_0^{2pi} |cos t| dt and r_F = Z/(2 pi R^2) h_Z = (4/pi) Z tan nu0
Rn, Zn, nu0 = 1.3, 0.7, 0.2
hZ = Rn ** 3 * (2 * math.tan(nu0) / Rn) * 4.0
print(f"  n=3 polar facet: r_F = {Zn / (2 * math.pi * Rn ** 2) * hZ:.12f}, (4/pi) Z tan nu0 = {4 / math.pi * Zn * math.tan(nu0):.12f}")
