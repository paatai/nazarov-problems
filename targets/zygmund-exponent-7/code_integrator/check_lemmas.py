# Curated by Paata Ivanisvili
# Lemma 4.1 (two-sided extension) with the constant that the proof in the paper gives, and Lemma 2.2, random tests.
import numpy as np
from math import comb
rng = np.random.default_rng(3)
worst = 0.0
for trial in range(4000):
    m = int(rng.integers(1, 6)); D = int(rng.integers(2 * m, 40))
    z = rng.normal(size=m) + 1j * rng.normal(size=m)
    if trial % 3 == 0:
        z = np.exp(2j * np.pi * rng.random(m))
    if trial % 3 == 1:
        z = 1 + 0.05 * z
    a = np.poly(z)[::-1]; a = a / np.linalg.norm(a)
    # unknown u with prescribed 2m end values and right-hand side g: solve the banded linear system
    ends = np.exp(2j * np.pi * rng.random(2 * m))
    g = (rng.normal(size=D - m + 1) + 1j * rng.normal(size=D - m + 1)) * 10.0 ** rng.integers(-3, 1)
    # least restrictive: u of minimal residual; choose u from the left values and g, then impose the right values by LS
    A = np.zeros((D - m + 1, D + 1), complex)
    for i in range(D - m + 1):
        A[i, i:i + m + 1] = a
    free = list(range(m, D - m + 1))
    fixed = list(range(m)) + list(range(D - m + 1, D + 1))
    u = np.zeros(D + 1, complex); u[fixed] = ends
    sol = np.linalg.lstsq(A[:, free], g - A[:, fixed] @ ends, rcond=None)[0]
    u[free] = sol
    gg = A @ u
    B = comb(D + m, m)
    bound = B * ((D + 1) * 2 ** m * B * (m + np.abs(gg).sum()) + m * 2 ** m)
    worst = max(worst, np.abs(u).max() / bound)
print('Lemma 4.1: max |u| / bound of the proof =', worst)
assert worst <= 1
worst = 0.0
for trial in range(300):
    q = int(rng.integers(1, 9)); lam = np.sort(rng.random(q)) * 10 ** rng.uniform(-1, 2)
    t = np.linspace(-1, 1, 4001); E = np.exp(2j * np.pi * np.outer(t, lam))
    G = E.conj().T @ E * (t[1] - t[0]); e0 = np.ones(q)
    val = np.real(e0 @ np.linalg.lstsq(G, e0, rcond=1e-12)[0])
    worst = max(worst, val / (8 * q))
print('Lemma 2.2 (s = 2, l = 1): best constant / 8q =', worst)
assert worst <= 1
