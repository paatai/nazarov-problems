# Curated by Paata Ivanisvili
"""(4.4) and its time integral, and the summation in Lemma 5.1, Step 3 (evidence only).

Scale invariance: take l=0, c_1=1.  h=4r, a=1 (4^{l gamma}=1), u=t/h.  For b=1 the inner integral is explicit:
  int 1{|xi'|<h} e^{-t/|xi'|}/|xi'| dsigma = (1/|g|) int_{J cap (-h,h)} e^{-t/|eta|} d eta/|eta| ,
with int_0^y e^{-t/eta} d eta/eta = E_1(t/y).  <K> = 16 |g|^gamma * that, averaged over the angle phi of v_* (log-refined at 0).
"""
import numpy as np
from scipy.special import exp1

rng = np.random.default_rng(2)
ph = np.concatenate([10.0 ** np.linspace(-9, -1, 400), np.linspace(0.1, np.pi, 300)[1:]])
wph = np.diff(np.concatenate([[0.0], 0.5 * (ph[1:] + ph[:-1]), [np.pi]])) / np.pi


def I(y, t):               # int_0^y e^{-t/eta} deta/eta for y>=0
    return np.where(y > 0, exp1(t / np.maximum(y, 1e-300)), 0.0)


def meanK(xi, xis, a, b, gam, r, t):
    h = 4 * r
    g = np.sqrt((xi - xis) ** 2 + (a - b) ** 2 + 4 * a * b * np.sin(ph / 2) ** 2)
    lo, hi = (xi + xis) / 2 - g / 2, (xi + xis) / 2 + g / 2
    lo, hi = np.clip(lo, -h, h), np.clip(hi, -h, h)
    val = np.where((lo < 0) & (hi > 0), I(hi, t) + I(-lo, t), np.abs(I(np.abs(hi), t) - I(np.abs(lo), t)))
    return 16 * np.sum(wph * g ** (gam - 1) * val)


print("ratio <K(t)> / [4^{-m(1-gamma)} E_1(u)(1+|log u|+log(4^m/r))], maximum over random pairs of class m")
for gam in (0.0, 0.5, 1.0):
    for r in (1 / 8, 1e-2, 1e-4):
        row = []
        for m in (0, 1, 3, 6):
            best = 0.0
            for it in range(1500):
                S = 4.0 ** (2 * m) * 16 ** rng.random()
                th = rng.random() * np.pi / 2
                V, W = np.sqrt(S) * np.cos(th), np.sqrt(S) * np.sin(th)
                if rng.random() < 0.5:     # almost equal speeds: small |g| possible
                    W = V * (1 + 10 ** rng.uniform(-8, 0))
                    s = np.sqrt(S / (V * V + W * W)); V *= s; W *= s
                k = rng.integers(0, 3)
                c1 = rng.uniform(-1, 1) if k == 0 else 10 ** rng.uniform(-6, 0) * rng.choice([-1, 1])
                c2 = c1 * (1 + 10 ** rng.uniform(-8, 0) * rng.choice([-1, 1])) if k == 1 else rng.uniform(-1, 1)
                c2 = np.clip(c2, -1, 1)
                u = 10 ** rng.uniform(-6, 1.3)
                K = meanK(V * c1, W * c2, V * np.sqrt(1 - c1 * c1), W * np.sqrt(1 - c2 * c2), gam, r, u * 4 * r)
                best = max(best, K / (4.0 ** (-m * (1 - gam)) * exp1(u) * (1 + abs(np.log(u)) + np.log(4.0 ** m / r))))
            row.append(best)
        print(f"gamma={gam:.1f} r={r:.0e}  m=0,1,3,6: " + "  ".join(f"{x:8.3f}" for x in row), flush=True)

print("\nLemma 5.1, Step 3: extremal sequence of (5.5) with equality, shells l+1..l+M, abar_l=1; Y/delta_l should not depend on M")
C6 = 5.0
for q in (6, 8):
    dl = 4.0 ** (-q) / (8 * C6)
    for M in (2, 5, 20, 60):
        # y_i = 4^{q(i-1)} abar_i, i=1..M (l=0), y_0-term separately
        A = np.zeros((M, M)); rhs = np.zeros(M)
        for lp in range(M):
            d = dl * 4.0 ** (-2 * lp)
            for i in range(1, M + 1):
                c = 0.0
                if i >= lp + 2: c += 4.0 ** (1.5 * (i - lp) - q * (i - lp - 1))
                if i >= max(lp, 1): c += d * 4.0 ** (-0.5 * (i - lp) - q * (i - lp - 1))
                A[lp, i - 1] = C6 * c
            if lp == 0: rhs[0] = C6 * dl
        y = np.linalg.solve(np.eye(M) - A, rhs)
        print(f"q={q} M={M:3d}: min y={y.min():.2e}  Y/delta_l = {y.sum()/dl:.4f}   bound C_4 = 4*C_6 = {4*C6:.0f}")
