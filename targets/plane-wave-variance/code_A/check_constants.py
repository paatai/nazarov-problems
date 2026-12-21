"""Numerical checks of the explicit numbers used in constructor_A.md (evidence only).

Run with: OMP_NUM_THREADS=1 nice -n 10 python3 check_constants.py
"""
import math

import numpy as np
from scipy import integrate, special, stats

ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"[{'OK' if cond else 'FAIL'}] {name} {detail}")


# Lemma P2: C_AH = e^{1/2} pi^{3/2} / sqrt(2) < 7
c_ah = math.exp(0.5) * math.pi ** 1.5 / math.sqrt(2)
check("C_AH < 7", c_ah < 7, f"C_AH = {c_ah:.4f}")

# Lemma P2 sanity: int_{D(rho)} J_0(|x|)^2 dx / rho stays below C_AH (phi = 1, ||phi|| = 1)
for rho in (1.0, 10.0, 100.0, 1000.0):
    val, _ = integrate.quad(lambda r: special.j0(r) ** 2 * 2 * math.pi * r, 0, rho, limit=4000)
    check(f"int_D({rho:g}) J0^2 <= C_AH*rho", val <= c_ah * rho, f"ratio = {val / rho:.4f}")

# Lemma P2 sanity: a narrow cap phi = 1_{|psi|<pi w}/sqrt(w) (||phi||_{L2(sigma)} = 1); worst ratio over w and rho
def cap_ratio(w, rho, n_r=200, n_t=64):
    # h(x) = (1/sqrt(w)) * (1/2pi) int_{-pi w}^{pi w} e^{i x . lambda(psi)} dpsi
    psis = np.linspace(-math.pi * w, math.pi * w, 401)
    rs = np.linspace(0, rho, n_r)
    ts = np.linspace(0, 2 * math.pi, n_t, endpoint=False)
    total = 0.0
    for r in rs[1:]:
        xs = r * np.cos(ts)[:, None] * np.cos(psis)[None, :] + r * np.sin(ts)[:, None] * np.sin(psis)[None, :]
        h = np.trapezoid(np.exp(1j * xs), psis, axis=1) / (2 * math.pi) / math.sqrt(w)
        total += np.mean(np.abs(h) ** 2) * 2 * math.pi * r * (rs[1] - rs[0])
    return total / rho


worst = max(cap_ratio(w, rho) for w in (0.002, 0.01, 0.05, 0.2) for rho in (5.0, 20.0, 80.0))
check("narrow caps: int_D(rho)|h|^2 / rho <= C_AH", worst <= c_ah, f"worst ratio = {worst:.4f}")

# (FB1): J_0(|x-y|) = sum_j e_j(x) e_j(y) (Graf), truncated at k = 80
rng = np.random.default_rng(1)
err = 0.0
for _ in range(20):
    x, y = rng.uniform(-15, 15, 2), rng.uniform(-15, 15, 2)
    r1, t1 = np.hypot(*x), math.atan2(x[1], x[0])
    r2, t2 = np.hypot(*y), math.atan2(y[1], y[0])
    s = special.j0(r1) * special.j0(r2)
    s += sum(2 * special.jv(k, r1) * special.jv(k, r2) * math.cos(k * (t1 - t2)) for k in range(1, 81))
    err = max(err, abs(s - special.j0(np.hypot(*(x - y)))))
check("(FB1) Graf addition", err < 1e-10, f"max err = {err:.2e}")

# Lemma P5: gradient variance 1/2 per coordinate (-d^2/dr^2 J_0 at 0 = 1/2)
check("Var dF = 1/2", abs(-(special.jvp(0, 1e-6, 2)) - 0.5) < 1e-6)

# (Levy'): Phi^{-1}(3/4) < 0.675 and 2 e^{-1.35^2/8} > 1
check("Phi^-1(3/4) < 0.675", stats.norm.ppf(0.75) < 0.675, f"{stats.norm.ppf(0.75):.5f}")
check("2exp(-1.35^2/8) > 1", 2 * math.exp(-1.35 ** 2 / 8) > 1, f"{2 * math.exp(-1.35 ** 2 / 8):.4f}")

# Lemma P1: kappa >= J_0(1) > 0.76
check("J_0(1) > 0.76", special.j0(1.0) > 0.76, f"{special.j0(1.0):.5f}")

# Lemma P3/P6: A_0 = pi j01^2 > 18; 9/j01^2 < 2 (Lemma 7'(i)); R^2/j01^2 <= 0.18 R^2
j01 = special.jn_zeros(0, 1)[0]
check("A_0 > 18", math.pi * j01 ** 2 > 18, f"A_0 = {math.pi * j01 ** 2:.4f}")
check("9/j01^2 < 2", 9 / j01 ** 2 < 2, f"{9 / j01 ** 2:.4f}")
check("1/j01^2 <= 0.18", 1 / j01 ** 2 <= 0.18, f"{1 / j01 ** 2:.4f}")

# Lemma G: 522/(96e) >= 2; 525/log 2 <= 760; (4R+2)*760R <= 3100R^2 and P(E_grid) <= e^{-R} for R >= 100
check("522/(96e) >= 2", 522 / (96 * math.e) >= 2, f"{522 / (96 * math.e):.5f}")
check("525/log2 < 760", 525 / math.log(2) < 760, f"{525 / math.log(2):.2f}")
for R in (100, 1000):
    check(f"(4R+2)760R <= 3100R^2 at R={R}", (4 * R + 2) * 760 * R <= 3100 * R ** 2)
    lhs = (4 * R + 2) * math.exp(-2 * R) + math.pi * (526 * R) ** 2 * math.exp(-2 * R)
    check(f"P(E_grid) <= e^-R at R={R}", lhs <= math.exp(-R))

# Section 6.4: |I| <= (2R+83)^2 <= 9R^2 for R >= 83
check("(2R+83)^2 <= 9R^2 at R=83", (2 * 83 + 83) ** 2 <= 9 * 83 ** 2)

# Lemma 3': L/sqrt2 - 1 >= L/4 for L >= 4; (L+2)^2 <= 2.25 L^2 for L >= 4
check("L/sqrt2-1 >= L/4 (L=4)", 4 / math.sqrt(2) - 1 >= 1)
check("(L+2)^2 <= 2.25L^2 (L=4)", 36 <= 2.25 * 16)

# Prop 5' Step 1: (56/9)^{1/2} <= K_2/4 with K_2 >= 2 sqrt(8 pi)
m2 = math.sqrt(8 * math.pi)
check("sqrt(56/9) <= 2*m2/4", math.sqrt(56 / 9) <= 2 * m2 / 4, f"{math.sqrt(56 / 9):.4f} <= {2 * m2 / 4:.4f}")
check("K_2^2 delta'/1792 >= delta/26000", 100 / 1792 / 1444 >= 1 / 26000, f"{100 / 1792 / 1444:.3e} vs {1 / 26000:.3e}")

# Lemma 7': complexified circle
check("3 sinh(0.02) < 0.0601 < 16/(96e)", 3 * math.sinh(0.02) < 0.0601 < 16 / (96 * math.e),
      f"{3 * math.sinh(0.02):.5f}, {16 / (96 * math.e):.5f}")
check("3 cosh(0.02) <= 3.001", 3 * math.cosh(0.02) <= 3.001)

# Lemma 10': 4 l22 / sqrt(30) <= 2 m22 / 12
l22, m22 = math.sqrt(154), math.sqrt(968 * math.pi)
check("Lemma 10' margin", 4 * l22 / math.sqrt(30) <= 2 * m22 / 12, f"{4 * l22 / math.sqrt(30):.4f} <= {2 * m22 / 12:.4f}")

# Lemma 8': Gram matrices (J_0(|x_j - x_k|)) for m points on the circle of radius 5/2 are positive definite
for m in (1, 3, 6, 10, 14):
    pts = 2.5 * np.exp(2j * math.pi * np.arange(1, m + 1) / m)
    gram = special.j0(np.abs(pts[:, None] - pts[None, :]))
    lam = np.linalg.eigvalsh(gram).min()
    check(f"Gram m={m} positive definite", lam > 0, f"min eig = {lam:.3e}, det = {np.linalg.det(gram):.3e}")

# Corollary V: 4 - 2/p = 10/3 + 4/(3m+6)
for m in (3, 6, 30):
    p = 3 + 6 / m
    check(f"exponent identity m={m}", abs((4 - 2 / p) - (10 / 3 + 4 / (3 * m + 6))) < 1e-12)

print("ALL OK" if ok else "SOME CHECK FAILED")
