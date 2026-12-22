# Curated by Paata Ivanisvili
# p = 2 version of the projection principle in the plane: with c_n(theta) = <f_n, h_n(<.,theta>)>,
# is min_theta sum n c_n^2 / sum c_n^2 <= sum n |f_n|^2 / sum |f_n|^2 ?   (exact, no quadrature)
import numpy as np
from math import comb
rng = np.random.default_rng(11)
ths = np.linspace(0, np.pi, 401)[:-1]
bad = 0; worst = 0; total = 0
for trial in range(3000):
    d = rng.integers(1, 6); D = d + rng.integers(1, 6)
    s2 = 0.0; num = 0.0
    c = np.zeros((len(ths), D + 1))
    for n in range(d, D + 1):
        # random real element of level n in the complex Hermite basis: F_k, k = n, n-2, ..., -n, F_{-k} = conj(F_k)
        ks = np.arange(-n, n + 1, 2)
        F = rng.standard_normal(len(ks)) + 1j * rng.standard_normal(len(ks))
        F = (F + np.conj(F[::-1])) / 2
        if rng.random() < 0.6:
            F *= rng.random(len(ks)) < 0.4
            F = (F + np.conj(F[::-1])) / 2
        F = F * np.exp(rng.normal(0, 1))
        w2 = np.array([comb(n, (n - k) // 2) for k in ks]) / 2.0**n
        e = np.real(np.exp(1j * np.outer(ths, ks)) @ (np.sqrt(w2) * F))
        c[:, n] = e
        m2 = float((np.abs(F)**2).sum())
        s2 += m2; num += n * m2
    if s2 == 0: continue
    total += 1
    R = num / s2
    den = (c**2).sum(1)
    nn = (c**2 @ np.arange(D + 1))
    ok = den > 1e-12 * den.max()
    m = (nn[ok] / den[ok]).min()
    if m > R + 1e-9:
        bad += 1; worst = max(worst, m - R)
print("p=2: %d trials, violations %d, worst excess %.4f" % (total, bad, worst))
