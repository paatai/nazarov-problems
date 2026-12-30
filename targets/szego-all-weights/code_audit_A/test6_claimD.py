# Curated by Paata Ivanisvili
# Test 6: Claim D. (3) linear part of Psi_A at the free state against b(S)x=0; (4) expansion for A=x^2;
# formulas (9.4),(9.5) for one double zero, checked with the independent minimizer.
import numpy as np
from krein_min import *
rng = np.random.default_rng(21)
print('(4) A=x^2: max |remainder|/R^3 over 60 random directions')
W = Weight([0, 0])
for R in (0.2, 0.1, 0.05, 0.025):
    m = 0
    for _ in range(60):
        a = rng.uniform(0, 2 * np.pi)
        q, pi = R * np.cos(a), R * np.sin(a)
        o = minimizer(W, [q], [np.sqrt(1 + pi)])
        q1, pi1 = o.Psi[0], o.Psi[1] ** 2 - 1
        m = max(m, abs(q1 + q * (1 - R / 2)) / R ** 3, abs(pi1 + pi * (1 - R / 2) - 0.5 * (pi ** 2 - q ** 2)) / R ** 3)
    print(f"  R={R}: {m:.3f}")
print('(9.4),(9.5):')
for c in (-0.6, 0.0, 0.3, 0.5, 1.0):
    W = Weight([2 * c, 2 * c])
    nb, n1, n2 = 1 + 4 * c * c, -4 * c, 2 + 4 * c * c
    err = []
    regime = []
    for _ in range(25):
        q = 0.15 * rng.uniform(-1, 1); p = 1 + 0.08 * rng.uniform(-1, 1)
        o = minimizer(W, [q], [p])
        # rho_s from Hankel system, then lambda = root
        big = evalP(W, o.P, 5); cm = moments_from_chi(big.chi)
        H = np.array([[cm[i + j] for i in range(3)] for j in range(3)])
        rho = np.linalg.solve(H, W.nu[:3])
        assert np.min(Pl.polyval(np.linspace(-9, 9, 40001), rho)) > -1e-9, (q, p, rho)
        lam = max(Pl.polyroots(rho), key=lambda z: z.imag)
        if abs(lam.imag) < 1e-6:
            lam = complex(lam.real, 0)
        mod = abs(lam - q) ** 2
        q1 = 2 * lam.real - q + (n1 / nb - q) * (1 + mod / p ** 2)
        p2 = (n2 - 2 * q * n1 + q * q * nb) * (p * p + mod) / (nb * p * p) + 2 * (lam.real - q) * (q1 - q) - (q1 - q) ** 2 - mod - p * p
        err.append(max(abs(q1 - o.Psi[0]), abs(np.sqrt(p2) - o.Psi[1])))
        if lam.imag > 0:
            ze = (lam - np.sqrt(lam - 2) * np.sqrt(lam + 2)) / 2
            if abs(ze) > 1: ze = 1 / ze
            err.append(abs(nb * (np.conj(lam) - q) - (p * p + mod) * (nb * ze - 4 * c * ze ** 2 + ze ** 3)))
            regime.append('complex')
        else:
            regime.append('real b=%.3f' % lam.real)
    print(f"  c={c}: max error {max(err):.1e}; regimes: complex {regime.count('complex')}, real {len(regime)-regime.count('complex')}", sorted(set(r for r in regime if r != 'complex'))[:3])
print('(3) linear part: |b-recursion defect|/|s| for s->0')
for name, z in (('x^2', [0, 0]), ('(x-1)^2', [1, 1]), ('x^2(x-1)^2', [0, 0, 1, 1]), ('(x-1)^4', [1] * 4), ('(2-x)^2', [2, 2]), ('(4-x^2)^2', [2, 2, -2, -2]), ('(2-x)^4', [2] * 4)):
    W = Weight(z); k, d = W.k, W.d
    b = np.array([1.0])
    for i in range(0, d, 2):
        b = Pl.polymul(b, [1.0, -z[i], 1.0])
    line = []
    for eps in (1e-2, 1e-3, 1e-4):
        m = []
        for _ in range(5):
            x = eps * rng.uniform(-1, 1, d)            # x_1..x_d : x_1=q_0,x_2=2(p_1-1),...
            q = x[0::2]; p = 1 + x[1::2] / 2
            o = minimizer(W, q, p)
            if o.res > 1e-9: continue
            y = np.concatenate([x, [o.Psi[0], 2 * (o.Psi[1] - 1)]])
            m.append(max(abs(b @ y[0:d + 1]), abs(b @ y[1:d + 2])) / np.max(np.abs(x)))
        line.append(max(m) if m else np.nan)
    print(f"  {name:12s}", " ".join(f"{v:.3f}" for v in line), "(eps=1e-2,1e-3,1e-4)", flush=True)
