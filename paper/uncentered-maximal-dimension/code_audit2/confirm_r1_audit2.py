"""Audit 2, confirmation round (revision 1 of main.tex): independent checks of the numbers that revision 1 changed or added.

Reuses the helper functions of constants_audit2.py (definitions only; nothing from code/ is imported, the stored grid
suprema of code/lambda_newton.json are only read).
  1. slab ratio R_p in the ball basis at n = 2..6 (p = 1.5, 2, 4): the step from n = 1 to n = 2 (5 -> 4.67, 3 -> 2.98)
     and monotonicity afterwards (Section 7.1).
  2. heuristic rate: by the largest-slice condition, R(alpha) = max_r [sqrt(1 - q r^2) + r (1 + sqrt(1 - q))],
     q = e^{-2 alpha}; brute-force maximum over r and alpha of e^{-p alpha} R(alpha) against 1.612, 1.540, 1.466, the
     closed form sqrt(1 + (1 + sqrt(1-q))^2 / q), and the exact radii R_t at t = e^{-alpha n} for n = 80, 320, 640.
  3. R_p(1_B)^{1/n} at n = 320 from the entries of Table 2 (1.61, 1.53, 1.45).
  4. kappa_3(lambda) against the stored grid suprema of M_lambda f / f (agreement to 6e-6, Section 8).
  5. R_p(1_B) at n = 20 with finer grids, against the Gauss-Legendre values 2.284e4, 4469, 557.9 (caption of Table 2).
Output: confirm_r1_audit2.txt
"""
import json
import math
import numpy as np

src = open("constants_audit2.py").read()
ns = {}
exec(src[:src.index("# ---------------------------------------------------------------- A")], ns)
exec(src[src.index("def kappa"):src.index("for n in [3, 5, 10]:")], ns)
exec(src[src.index("def tgrid"):src.index("tab = {1:")], ns)
exec(src[src.index("def cdfV"):src.index("say(f\"  sanity n=1")], ns)
out = []


def say(s):
    print(s, flush=True)
    out.append(s)


PS = [1.5, 2.0, 4.0]

say("1. slab ratio R_p in the ball basis (trapezoid in t on tgrid(1e-8), as in constants_audit2.py)")
say("   n=1 exact: 5, 3, 1.6667")
for n in range(2, 7):
    v = ns["slab_ratio"](n, PS)
    say(f"   n={n}: R_p at p=1.5,2,4 = " + ", ".join(f"{x:.4f}" for x in v))

say("2. heuristic rate sup_alpha e^{-p alpha} R(alpha)")


def R_brute(alpha, m=200001):
    q = math.exp(-2 * alpha)
    r = np.linspace(0, 1 / math.sqrt(q), m)
    return float(np.max(np.sqrt(np.maximum(1 - q * r * r, 0)) + r * (1 + math.sqrt(1 - q))))


def R_closed(alpha):
    q = math.exp(-2 * alpha)
    return math.sqrt(1 + (1 + math.sqrt(1 - q)) ** 2 / q)


say("   max |R_brute - R_closed| over alpha in [0.001, 3]: %.1e" % max(abs(R_brute(a) - R_closed(a)) for a in np.linspace(1e-3, 3, 300)))
for p in PS:
    al = np.linspace(1e-5, 1.0, 20001)
    f = np.exp(-p * al) * np.array([R_closed(a) for a in al])
    i = int(np.argmax(f))
    say(f"   p={p}: sup = {f[i]:.5f} at alpha = {al[i]:.5f} (brute force in r there: {math.exp(-p * al[i]) * R_brute(al[i]):.5f});"
        f" q* = {math.exp(-2 * al[i]):.5f}, 1 - 1/(2p-1)^2 = {1 - 1 / (2 * p - 1) ** 2:.5f}")
for alpha in [0.01031, 0.05889, 0.14384]:
    ex = []
    for n in [80, 320, 640]:
        ex.append(f"n={n}: {ns['Rt_ball'](n, math.exp(-alpha * n), nr=400):.4f}")
    say(f"   alpha={alpha}: heuristic R(alpha) = {R_closed(alpha):.4f}; exact R_t at t=e^(-alpha n): " + ", ".join(ex))

say("3. R_p(1_B)^(1/n) at n=320 from Table 2 (1.8e66, 2.1e59, 2.2e51)")
say("   " + ", ".join(f"{v ** (1 / 320):.4f}" for v in [1.8e66, 2.1e59, 2.2e51]))

say("4. kappa_3(lambda) vs stored grid suprema of M_lambda f / f (code/lambda_newton.json)")
st = json.load(open("../code/lambda_newton.json"))["n3_ratio"]
for lam in ["0.03", "0.1", "0.3"]:
    k = ns["kappa"](3, float(lam))[0]
    g = st[lam]["sup_Mf_over_f_on_grid"]
    say(f"   lambda={lam}: kappa_3 = {k:.9f}, grid sup = {g:.9f}, kappa_3 - grid = {k - g:.2e}")

say("5. R_p(1_B) at n=20 (trapezoid in t), coarse and fine grids; Gauss-Legendre values in the caption: 2.284e4, 4469, 557.9")
for (m1, m2, nr) in [(150, 220, 200), (300, 600, 400)]:
    ts = ns["tgrid"](1e-12, m1, m2)
    Rn = np.array([ns["Rt_ball"](20, t, nr=nr) ** 20 for t in ts])
    vals = [np.trapezoid(p * ts ** (p - 1) * Rn, ts) + ts[0] ** p * Rn[0] * p / (p - 1) for p in PS]
    say(f"   grid(m1={m1},m2={m2},nr={nr}): " + ", ".join(f"{v:.5g}" for v in vals))

open("confirm_r1_audit2.txt", "w").write("\n".join(out) + "\n")
