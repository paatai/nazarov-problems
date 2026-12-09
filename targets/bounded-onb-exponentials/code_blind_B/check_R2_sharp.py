"""Evidence: |A_{a,b}(phi)| <= (2/pi) log cot(delta/4) + N(delta) on random admissible instances,
including windows whose lower edge sits exactly at the critical frequency."""
import numpy as np
from check_R2 import A, a_sharp, min_sin

rng = np.random.default_rng(2026)
cache = {}
worst = 0
for trial in range(20000):
    d = round(rng.uniform(0.02, 1.5), 2)
    if d not in cache:
        cache[d] = a_sharp(d)
    phi = rng.uniform(d + 1e-9, np.pi - d - 1e-9)
    Lam = 10 ** rng.uniform(-0.5, 2.7)
    amin = int(np.ceil(-Lam * min_sin(phi, d)))
    a = amin + int(rng.integers(0, 3))
    b = a + int(rng.integers(0, int(2.5 * Lam) + 10))
    worst = max(worst, abs(A(a, b, Lam, phi)) / cache[d])
print("max |A| / ((2/pi) log cot(delta/4) + N(delta)) =", worst)
