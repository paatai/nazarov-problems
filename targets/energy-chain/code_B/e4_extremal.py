"""E4: (i) evaluate the right-end bound C_R of Theorem B2 and the constant c* = 1 + C_R;
(ii) targeted hill-climb for the true sup of dPsi/dt at maximizing windows (dissipation included),
starting near the configurations that saturate the left bound (x=1, A=2) and the right bound
(B ~ 0.73, z ~ 0.34, w ~ 1.4).  Ties (phi(0)=phi(1)=0) are broken by tiny perturbations."""
import numpy as np
from e2_psi_check import psi_max, dpsi

zs = np.linspace(0, 1, 200001)
Rz = zs * (1 + np.sqrt(3 + 2 * zs - 4 * zs ** 2)) / 4 - zs ** 2
print("C_R = %.6f at z=%.5f ; c* = 1 + C_R = %.6f" % (Rz.max(), zs[np.argmax(Rz)], 1 + Rz.max()))

rng = np.random.default_rng(5)
NL, NM, NR = 4, 12, 10


def full(left, mid, right):
    return np.concatenate([left, mid, right, np.zeros(5)])


def obj(v, s):
    u = v
    P, i, j = psi_max(u, s, len(u) - 3)
    return dpsi(u, s, i, j), i, j


best = -1e9; bestu = None
for rep in range(300):
    left = np.array([0.5, 0.5, 0.5, 0.999]) + 0.01 * rng.standard_normal(NL)
    mid = np.full(NM, 1.5 + rng.random()) + 0.05 * rng.standard_normal(NM)
    mid[0] = 2.0
    zz = 0.2 + 0.3 * rng.random()
    right = np.concatenate([[0.8 + 0.4 * rng.random(), zz, 1.2 + 0.25 * rng.random()],
                            rng.random(NR - 3)])
    u = np.clip(full(left, mid, right), 0, None); s = 0.5
    val, i, j = obj(u, s)
    step = 0.1
    nfree = NL + NM + NR
    for it in range(8000):
        u2 = u.copy(); k = rng.integers(0, nfree)
        u2[k] = max(0.0, u2[k] + rng.normal(0, step))
        s2 = s if rng.random() < 0.9 else min(1.0, max(0.0, s + rng.normal(0, 0.05)))
        v2, i2, j2 = obj(u2, s2)
        if v2 > val:
            val, u, s, i, j = v2, u2, s2, i2, j2
        if it % 2000 == 1999:
            step *= 0.5
    if val > best:
        best, bestu, bests, bi, bj = val, u.copy(), s, i, j
        x = s if i == 0 else u[i - 1]
        print("rep %3d sup-candidate %.5f window [%d,%d] x=%.4f A=%.4f B=%.4f z=%.4f w=%.4f u_{j-1}=%.4f"
              % (rep, val, i, j, x, u[i], u[j], u[j + 1], u[j + 2], u[j - 1] if j > 0 else -1), flush=True)
print("best found %.6f (rigorous bound %.6f)" % (best, 1 + Rz.max()))
np.save("e4_best_state.npy", np.concatenate([[bests], bestu]))
