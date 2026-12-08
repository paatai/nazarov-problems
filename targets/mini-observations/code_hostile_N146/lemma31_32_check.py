"""Hostile audit N146: sanity checks of Lemma 3.1 (Remez-type, A = 2e) and Lemma 3.2 (Markov-type, B = 2e^2)
of constructor_B_N146.md (evidence only).

Lemma 3.1: ||p||_I <= (A|I|/|E|)^k ||p||_E for deg p <= k, E subset of I closed.
  Tested on (i) the Chebyshev extremal T_k(2x/|E| - 1) with E = [0,|E|], I = [0,1] (sharp Remez case),
  (ii) random complex polynomials and E = random unions of intervals.
Lemma 3.2: ||p^(j)||_[-1,1] <= (B n^2/j)^j ||p|| ; tested on T_n (extremal for V. Markov) and random complex p.
"""
import numpy as np
from numpy.polynomial import chebyshev as Ch
from numpy.polynomial import polynomial as P

rng = np.random.default_rng(146)
A = 2 * np.e
B = 2 * np.e ** 2

print("Lemma 3.1 (i): Chebyshev extremal, worst ratio log(||p||_I/||p||_E) / log((A|I|/|E|)^k)")
worst = 0.0
for k in [1, 2, 5, 10, 30]:
    for s in [0.5, 0.1, 0.01, 1e-3]:
        val = np.log(np.cosh(k * np.arccosh(2 / s - 1)))  # T_k(2/s-1), ||T||_E = 1
        bound = k * np.log(A / s)
        worst = max(worst, val / bound)
print(f"  max over k,|E|: {worst:.4f}  (<= 1 required)")

print("Lemma 3.1 (ii): random complex polynomials, E = union of random intervals")
worst = 0.0
xs = np.linspace(0, 1, 20001)
for trial in range(400):
    k = rng.integers(1, 12)
    roots = rng.normal(0.5, 0.4, k) + 1j * rng.normal(0, 0.3, k)
    pv = np.abs(np.prod(xs[:, None] - roots[None, :], axis=1))
    nint = rng.integers(1, 5)
    mask = np.zeros_like(xs, dtype=bool)
    for _ in range(nint):
        a = rng.uniform(0, 1)
        w = rng.uniform(0.002, 0.08)
        mask |= (xs >= a) & (xs <= a + w)
    Elen = mask.mean()
    if Elen <= 0:
        continue
    r = np.log(pv.max() / pv[mask].max()) / (k * np.log(A / Elen))
    worst = max(worst, r)
print(f"  max ratio of logs over 400 trials: {worst:.4f}  (<= 1 required)")

print("Lemma 3.2: T_n^{(j)}(1) vs (B n^2/j)^j, and random complex p")
worst = 0.0
for n in [1, 2, 5, 10, 40, 100]:
    for j in range(1, n + 1):
        # V. Markov: ||T_n^{(j)}|| = T_n^{(j)}(1) = prod_{i<j} (n^2 - i^2)/(2i+1)
        logT = sum(np.log((n * n - i * i) / (2 * i + 1)) for i in range(j))
        worst = max(worst, logT / (j * np.log(B * n * n / j)))
print(f"  Chebyshev: max log ratio = {worst:.4f} (<= 1 required)")
worst = 0.0
xs = np.cos(np.linspace(0, np.pi, 4001))
for trial in range(300):
    n = rng.integers(2, 25)
    c = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
    pn = np.max(np.abs(Ch.chebval(xs, c)))
    for j in range(1, n + 1):
        dj = Ch.chebder(c, j)
        val = np.max(np.abs(Ch.chebval(xs, dj))) / pn
        if val > 0:
            worst = max(worst, np.log(val) / (j * np.log(B * n * n / j)))
print(f"  random complex: max log ratio = {worst:.4f} (<= 1 required)")
