# Curated by Paata Ivanisvili
# N213, text V: independent check by the integrator (no proof uses it).
# (1) the blind reader's identity for the four-point sum (his (V1.1)), exact rational arithmetic, m = 2, 3, 4, 5;
# (2) S2: S(g) >= 0 for random flip generators, n = 3; (3) Theorem A: second differences of log ||R_t : L^q(mu) -> L^2(F dmu)|| for random F >= 0, n = 2, 3, also F with zeros.
import numpy as np, itertools, random
from fractions import Fraction as Fr
random.seed(5); rng = np.random.default_rng(5)
def four(a, b, c, d, m):                                  # values at x, xi, xj, xij; the sum in S1
    val = {0: a, 1: b, 2: c, 3: d}; s = 0
    for x in range(4):
        v, p, q = val[x], val[x ^ 1], val[x ^ 2]
        s += Fr(1, 4) * ((v**m - p**m) * (v**m - q**m) / v**(m - 1) + Fr(m - 1, 2) * ((v - p) * (v**m - q**m) + (v - q) * (v**m - p**m)) - m * v**(m - 1) * (v - p) * (v - q))
    return s
h = lambda r, m: r**m - m * r + m - 1
bad = 0
for m in (2, 3, 4, 5):
    for _ in range(300):
        a, b, c, d = [Fr(random.randint(1, 60), random.randint(1, 60)) for _ in range(4)]
        rhs = Fr(1, 4) * ((a**(m - 1) + d**(m - 1)) * a * d * h(b * c / (a * d), m) + (b**(m - 1) + c**(m - 1)) * b * c * h(a * d / (b * c), m))
        bad += four(a, b, c, d, m) != rhs
print("identity (V1.1), 1200 random rational cases, mismatches:", bad)
def flip(n, B):
    N = 2**n; P = np.zeros((N, N)); P[np.arange(N), np.arange(N) ^ B] = 1; return P
def gen(n, dens=.5):
    N = 2**n; A = np.zeros((N, N))
    for B in range(1, N):
        if rng.random() < dens: A += rng.exponential() * (np.eye(N) - flip(n, B)) / 2
    return A
mn = 1e9
for _ in range(4000):
    n = 3; q = 2 + rng.exponential() * 3; g = np.exp(rng.normal(size=8) * rng.choice([.1, 1, 3])); A = gen(n); G = g**(q - 1); w = g**(q - 2)
    t = [((A @ G)**2 / w).mean(), (q - 2) * ((A @ g) * (A @ G)).mean(), (q - 1) * (w * (A @ g)**2).mean()]; mn = min(mn, (t[0] + t[1] - t[2]) / (abs(t[0]) + abs(t[1]) + t[2] + 1e-300))
print("S2, 4000 random cases, smallest relative value:", f"{mn:.2e}")
def norm(R, F, q, it=4000):                               # ||R : L^q -> L^2(F)||, positive kernel: iterate g -> (R' F R g)^{1/(q-1)}
    N = len(F); g = np.ones(N)
    for _ in range(it):
        u = (R.T @ (F * (R @ g)))**(1 / (q - 1)); u /= (u**q).mean()**(1 / q)
        if abs(u - g).max() < 1e-14: break
        g = u
    return np.sqrt((F * (R @ g)**2).mean())
from scipy.linalg import expm
worst = 1e9
for _ in range(400):
    n = int(rng.integers(2, 4)); q = 2 + rng.exponential() * 3 + .05; A = gen(n, .6) + 1e-3 * sum((np.eye(2**n) - flip(n, 1 << i)) / 2 for i in range(n)); F = np.exp(rng.normal(size=2**n) * 2) * (rng.random(2**n) < .7)
    if F.sum() == 0: F[0] = 1.
    t0 = rng.exponential() * 1.5 + .06; e = .05; v = [np.log(norm(expm(-(t0 + s * e) * A), F, q)) for s in (-1, 0, 1)]; worst = min(worst, (v[0] - 2 * v[1] + v[2]) / e**2)
print("Theorem A, 400 random cases (n = 2, 3), smallest second difference quotient of the log-norm:", f"{worst:.3e}")
