# Curated by Paata Ivanisvili
"""Evidence only: random tests of the exact formulas and exponents in the paper
"Radial Fourier multipliers, cone multipliers and endpoint local smoothing ...".
No proof depends on this file."""
import math, random
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(1)

def sphere(d):
    x = rng.normal(size=d)
    return x / np.linalg.norm(x)

worst = 0.0
for d in (3, 4, 5):
    for _ in range(300):
        # Lemma 2.2: |grad Phi|^2 = (b-u)^2 + b u |w-w_*|^2
        b, u = rng.uniform(0, 5, 2)
        w, ws = sphere(d), sphere(d)
        g = b * w - u * ws
        worst = max(worst, abs(g @ g - ((b - u) ** 2 + b * u * ((w - ws) @ (w - ws)))))
        # Lemma 2.2: b - u<w,w_*> = (b-u) + u |w-w_*|^2 / 2
        worst = max(worst, abs((b - u * (w @ ws)) - ((b - u) + u * ((w - ws) @ (w - ws)) / 2)))
        # (3.1): pi_w(P) = b + <z,v> - a gamma_D(v)
        D = rng.uniform(10, 100)
        th = sphere(d)
        v = rng.normal(size=d); v -= (v @ th) * th; v *= rng.uniform(0, 3) / np.linalg.norm(v)
        y, r = rng.normal(size=d) * 50, rng.uniform(1, 100)
        w = math.sqrt(1 - (v @ v) / D ** 2) * th + v / D
        z = (y - (y @ th) * th) / D
        a = (y @ th) / D ** 2
        gam = (v @ v) / (1 + math.sqrt(1 - (v @ v) / D ** 2))
        worst = max(worst, abs((r + y @ w) - ((r + y @ th) + z @ v - a * gam)))
print("exact formulas of Lemma 2.2 and (3.1): largest error %.1e" % worst)

# exponents
for d in range(3, 12):
    s = F(d - 1, 2); q = F(2 * (d + 1), d - 1); qc = F(2 * d, d - 1)
    pst = F(2 * (d + 1), d + 3); pc = F(2 * d, d + 1)
    assert 1 / pst + 1 / q == 1 and 1 / pc + 1 / qc == 1 and 1 < pst < pc < 2
    assert s * (F(1, 2) - 1 / q) - s + F(d) / q == 0          # proof of 3.1(a), decoupling
    assert s * (F(1, 2) - 1 / q) == 1 / q                      # proof of 3.1(b)
    assert F(d - 1) / pst - s == 2 / q and F(d - 1) / pc - s == 1 / qc
    assert -s + 1 / qc + F(d - 1) / qc == 0 and qc == d / s     # (3.5)
    for p in (F(101, 100), (1 + pst) / 2, (1 + pc) / 2):
        al = F(d) / p - F(d + 1, 2)
        assert -1 - d / p - s + F(d - 1) / p + F(d + 1) / p == al    # Lemma 7.3
        assert d * (F(1, 2) - (1 - 1 / p)) - F(1, 2) == al
        assert 1 - (d + 1) - d / p + 2 * d / p == -d * (1 - 1 / p)   # Theorem 1.1, Step 2
    for ps, qs in ((pst, q), (pc, qc)):
        assert 1 / (qs - 2) == (ps - 1) / (2 - ps)              # fixed point of (4.2)
print("exponents of Sections 3, 4, 7: correct for d = 3..11")

# Lemma 6.2(b)
bad = 1e9
for _ in range(200000):
    W = np.array([sphere(3) for _ in range(4)])
    n = np.cross(W[1] - W[0], W[2] - W[0]); n /= np.linalg.norm(n)
    h = n @ W[0]
    c = W[3] @ n
    rad = math.sqrt(max(0, 1 - h * h)); p = W[3] - c * n; lp = np.linalg.norm(p)
    dist = math.sqrt((c - h) ** 2 + (lp - rad) ** 2)
    sig = min(np.linalg.norm(W[0] - W[1]), np.linalg.norm(W[0] - W[2]), np.linalg.norm(W[1] - W[2]), dist, 1.0)
    det = abs(np.linalg.det(np.hstack([W, np.ones((4, 1))])))
    bad = min(bad, det / (sig ** 5 / 8))
print("Lemma 6.2(b): smallest quotient determinant / (sigma^5/8) in 200000 tests: %.2f" % bad)

# chain (6.14), (6.15): exponents for kappa = 1e-4, in base-2 logarithms
kap = 1e-4
for lx, lt in ((1e7, 2e8), (3e7, 1.7e10)):
    Lam = math.log(lt / lx); m = math.ceil(Lam / kap)
    H = [lx] + [math.ceil(math.exp(j * Lam / m) * lx) for j in range(1, m)] + [lt]
    ra = [H[j] / H[j - 1] for j in range(1, m + 1)]
    tot = 0.0; q = 0.0
    for j in range(m + 1):
        tot += H[j]; q = max(q, tot / H[j])
    print("chain: ratios of logarithms in [1+%.3f kappa, 1+%.3f kappa]; largest quotient in (6.15): %.4f / kappa" %
          ((min(ra) - 1) / kap, (max(ra) - 1) / kap, q * kap))
print("from (6.14) alone the quotient can be as large as (2+kappa)/kappa: %.4f / kappa" % (2 + kap))

# numbers of Lemma 6.3 (powers of H)
k = 1e-4
n0 = 1 - 0.012 - 1e-9
print("Lemma 6.3: 14 kappa = %.4f <= 0.002; n0 >= H^%.3f; 4*0.987 = %.3f > 3*(1+kappa)+0.01+0.32 = %.4f" %
      (14 * k, n0, 4 * 0.987, 3 * (1 + k) + 0.33))
print("Lemma 6.4: 4*0.0021 = %.4f < 0.019; N <= H^%.4f < H^0.999" % (4 * 0.0021, 0.2 + k + 0.0084))

# Section 7.4: subordination formula for Theorem 1.3
from math import gamma
for _ in range(5):
    l0, l = sorted(rng.uniform(0.1, 3, 2)); l += 0.2; x = rng.uniform(0, 1)
    # substitution t = 1-(1-x)w with w = 1-u^(1/(l-l0)) removes the end point singularity
    e = l - l0; N = 200000
    uu = (np.arange(N) + 0.5) / N
    om = uu ** (1 / e)                       # 1-t = (1-x) om
    val = (1 - x) ** l * np.mean((1 - om) ** l0) / e
    exact = (1 - x) ** l * gamma(l0 + 1) * gamma(e) / gamma(l + 1)
    assert abs(val / exact - 1) < 1e-3
print("beta integral in Section 7.4: correct")
