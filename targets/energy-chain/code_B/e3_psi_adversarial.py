"""E3: adversarial search for large dPsi/dt at the maximizing window, with long windows
(so that the two ends are independent).  State = [left block L0 sites][middle: m sites at level h]
[right block R0 sites][zeros].  Hill-climb the end blocks and s=sqrt(f).
Theory (Theorem B2): sup = 1 + max_z ( z(1+sqrt(3+2z-4z^2))/4 - z^2 ) ~ 1.1218 (multi-site windows),
                     single-site windows <= 1.
Also records the end values (x,A) and (B,z,w) of the maximizing window."""
import numpy as np
from e2_psi_check import psi_max, dpsi

rng = np.random.default_rng(11)
L0, m, R0 = 6, 25, 8


def build(left, h, right):
    return np.concatenate([left, np.full(m, h), right, np.zeros(6)])


def score(left, h, right, s):
    u = build(left, h, right)
    P, i, j = psi_max(u, s, len(u) - 3)
    return dpsi(u, s, i, j), i, j, u


best_overall = -1e9
for rep in range(60):
    left = rng.random(L0) * 2; right = rng.random(R0) * 2; h = 1.0 + rng.random(); s = rng.random()
    val, i, j, u = score(left, h, right, s)
    step = 0.3
    for it in range(6000):
        l2 = left.copy(); r2 = right.copy(); s2 = s
        c = rng.integers(0, 3)
        if c == 0:
            k = rng.integers(0, L0); l2[k] = max(0.0, l2[k] + rng.normal(0, step))
        elif c == 1:
            k = rng.integers(0, R0); r2[k] = max(0.0, r2[k] + rng.normal(0, step))
        else:
            s2 = min(1.0, max(0.0, s + rng.normal(0, 0.1)))
        v2, i2, j2, u2 = score(l2, h, r2, s2)
        if v2 > val:
            val, left, right, s, i, j, u = v2, l2, r2, s2, i2, j2, u2
        if it % 2000 == 1999:
            step *= 0.5
    if val > best_overall:
        best_overall = val
        x = s if i == 0 else u[i - 1]
        print("rep %2d dPsi=%.5f window [%d,%d] len %d | x=%.4f A=%.4f | B=%.4f z=%.4f w=%.4f" %
              (rep, val, i, j, j - i + 1, x, u[i], u[j], u[j + 1], u[j + 2]), flush=True)
print("best:", best_overall)
zs = np.linspace(0, 1, 100001)
print("theory multi-site bound c* = %.6f" % (1 + np.max(zs * (1 + np.sqrt(3 + 2 * zs - 4 * zs ** 2)) / 4 - zs ** 2)))
