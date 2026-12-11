"""Evidence only: for r_1..r_n > 0 and V_k i.i.d. uniform on (0,1),
sum_j E[min(1, min_{k != j} (r_k / r_j) V_k)] = 1   (Lemma 5.1 of constructor_H.md)."""
import numpy as np

rng = np.random.default_rng(7)
for trial in range(8):
    n = int(rng.integers(1, 30))
    r = np.exp(rng.normal(0, rng.uniform(0, 3), n))
    N = 200000
    V = rng.random((N, n))
    total = 0.0
    for j in range(n):
        if n == 1:
            total += 1.0
            continue
        others = np.delete(np.arange(n), j)
        Z = np.min(V[:, others] * (r[others] / r[j]), axis=1)
        total += np.mean(np.minimum(1.0, Z))
    print(f"n={n:2d}  log-spread of r = {np.log(r.max() / r.min()):6.2f}   sum_j E[...] = {total:.4f}  (claim: 1)")
