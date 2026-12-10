"""Numerical sanity checks for constructor_A.md, sections 2-3 (evidence only, not proofs).

1. Lemma 2.3: (c_p(B) sin^q(pi/q))^(1/q) = b_2(p) B^(-1/p).
2. Step 6: k_U(r^q) q r^(q-1) >= m_R(r), m_R non-increasing on [1,R], and
   int_{r2}^R m_R(r)(r-1)^q dr >= (q/pi)(log R - log r2 - q/2 - 1 - 1/(2q)).
3. Remark 2.7: for f = exp(-pi x^2) the ray term equals (1/pi)(log U - 1/2) + o(1) times pi.
4. Lemma R on random instances (Hardy-Littlewood with the increasing rearrangement).
5. Example 3.3: |{xi<0 : |fhat_X(xi)| > s}| <= 3 sqrt(log(2/s)/pi), uniformly in X.
"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(0)


def b2(p):
    q = p / (p - 1)
    return 2 * np.pi * np.sin(np.pi / q) / (p ** (1 / p) * q ** (1 / q))


def cp(p, B):
    q = p / (p - 1)
    return (p - 1) * (2 * np.pi / p) ** q * B ** (-1 / (p - 1))


print("1. Lemma 2.3")
worst = 0.0
for p in [1.1, 1.5, 2.0, 3.0, 7.0]:
    q = p / (p - 1)
    for B in [0.3, 1.0, 4.0]:
        lhs = (cp(p, B) * np.sin(np.pi / q) ** q) ** (1 / q)
        rhs = b2(p) * B ** (-1 / p)
        worst = max(worst, abs(lhs / rhs - 1))
        s_star = (2 * np.pi / (p * B)) ** (1 / (p - 1))
        s = s_star * np.linspace(1e-6, 3, 600001)
        num = np.max(2 * np.pi * s - B * s ** p)
        worst = max(worst, abs(num / cp(p, B) - 1))
print("   max relative error:", worst)
print("   b2(2) - pi =", b2(2.0) - np.pi, "; b2(3) - b2(3/2) =", b2(3.0) - b2(1.5))


def kU(u, U):
    return (1 / np.pi) * (1 / (1 + u ** 2) - U ** 2 / (U ** 4 + u ** 2))


print("2. Step 6 kernel bounds and the lower-bound integral")
for q in [1.2, 2.0, 3.5]:
    for U in [1e2, 1e4, 1e8]:
        R = U ** (1 / q)
        r = np.linspace(1, R, 20001)
        mR = (q / np.pi) * np.maximum(0, r ** (q - 1) * (1 / (1 + r ** (2 * q)) - 1 / R ** (2 * q)))
        ok_dom = np.all(kU(r ** q, U) * q * r ** (q - 1) >= mR - 1e-15)
        ok_mono = np.all(np.diff(mR) <= 1e-15)
        t0 = 0.5
        r2 = max(2.0, 1 + t0)
        f = lambda x: (q / np.pi) * max(0.0, x ** (q - 1) * (1 / (1 + x ** (2 * q)) - 1 / R ** (2 * q))) * (x - 1) ** q
        val = quad(f, 1 + t0, R, limit=400, points=[2, 10, 100])[0]
        bound = (q / np.pi) * (np.log(R) - np.log(r2) - q / 2 - 1 - 1 / (2 * q))
        print(f"   q={q} U={U:.0e}: dominated={ok_dom} monotone={ok_mono} "
              f"integral={val:.4f} >= bound={bound:.4f}: {val >= bound}; (q/pi)log R={q/np.pi*np.log(R):.4f}")

print("3. Gaussian ray term: pi*int_0^U u k_U(u) du - (log U - 1/2)")
for U in [1e1, 1e3, 1e6]:
    val = np.pi * quad(lambda u: u * kU(u, U), 0, U, limit=400, points=[1, 10, 100])[0]
    print(f"   U={U:.0e}: {val - (np.log(U) - 0.5):.2e}")

print("4. Lemma R on random instances")
worst_gap = np.inf
for trial in range(200):
    n = 2000
    dx = 0.01
    x = dx * (np.arange(n) + 0.5)
    h = rng.exponential(1.0, n) * rng.choice([0.1, 1, 10], n)
    w = np.sort(rng.random(n))[::-1]          # non-increasing weight
    psi_at = np.sort(h)                        # increasing rearrangement: psi(s) at s = x - c
    lhs = np.sum(w * h) * dx
    rhs = np.sum(w * psi_at) * dx
    worst_gap = min(worst_gap, lhs - rhs)
print("   min (lhs - rhs) over 200 trials:", worst_gap, "(must be >= 0)")

print("5. Example 3.3 frequency-side majorant, uniform in X")
gam = lambda t: np.exp(-np.pi * t ** 2)
delta = 0.5
xi = np.linspace(-400, 0, 4_000_001)
dxi = xi[1] - xi[0]
worst_ratio = 0.0
for X in [5.0, 50.0, 300.0]:
    F = np.abs(gam(xi) + delta * gam(xi + X))
    for s in [0.9, 0.3, 1e-2, 1e-5, 1e-10]:
        meas = np.sum(F > s) * dxi
        worst_ratio = max(worst_ratio, meas / (3 * np.sqrt(np.log(2 / s) / np.pi)))
print("   max measure / (3 sqrt(log(2/s)/pi)):", round(worst_ratio, 4), "(must be <= 1)")
