"""Hostile audit C: self-test of tau2_upper_direct (independent_certificate_check.py) on beta in [0.99, 1.04].

Draws random points in random sub-boxes and random beta in each beta-subinterval, evaluates tau_g^2 pointwise with the
direct form of Lemma 4.5(c) and with the q-form of certify_gauge.py, and checks both are <= the box bound.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B selftest_interval_bound.py > selftest_interval_bound.out
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "code_C"))
sys.path.insert(0, here)
import numpy as np  # noqa: E402

import gauge_sector as gs  # noqa: E402
import spiral_pencil_fem as spf  # noqa: E402
from independent_certificate_check import PSI, boxes, exact_gradients, tau2_upper_direct  # noqa: E402


def tau2_direct(G, z, b):
    r2 = (z ** 2).sum(-1)
    x2 = 4 * r2 / (1 + r2) ** 2
    XG = -G[..., 0] * z[..., 1] + G[..., 1] * z[..., 0]
    return (1 + b ** 2 * x2) * ((1 - b * XG) ** 2 + (G ** 2).sum(-1) * (1 + r2) ** 2 / 4) - 1


def tau2_qform(G, z, b):
    r2 = (z ** 2).sum(-1)
    lam = 2 / (1 + r2)
    x2 = 4 * r2 / (1 + r2) ** 2
    f = lam ** 2 / (1 + b ** 2 * x2)
    q = np.stack([G[..., 0] + b * f * z[..., 1], G[..., 1] - b * f * z[..., 0]], -1)
    qX = -q[..., 0] * z[..., 1] + q[..., 1] * z[..., 0]
    return (1 + b ** 2 * x2) * ((q ** 2).sum(-1) / lam ** 2 + b ** 2 * qX ** 2)


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    b1, b2, nsub, m = 0.99, 1.04, 5, 16
    z0, tri, bmask = spf.spiral_mesh(PSI, 0.5 * (b1 + b2), 24)
    z = 1.02 * z0
    g, _ = gs.optimize_gauge(z, tri, b2)
    G, eG = exact_gradients(z, tri, g)
    lo, hi = boxes(z, tri, m)
    worst_gap, worst_form = np.inf, 0.0
    for (c1, c2) in zip(np.linspace(b1, b2, nsub + 1)[:-1], np.linspace(b1, b2, nsub + 1)[1:]):
        U = tau2_upper_direct(G, max(10 * eG, 1e-14), lo, hi, c1, c2)
        for _ in range(4):
            e = rng.integers(0, len(tri), 200000)
            s = rng.integers(0, m * m, 200000)
            t = rng.random((200000, 2))
            zp = lo[e, s] + t * (hi[e, s] - lo[e, s])
            bp = c1 + rng.random(200000) * (c2 - c1)
            v1 = tau2_direct(G[e], zp, bp)
            v2 = tau2_qform(G[e], zp, bp)
            worst_gap = min(worst_gap, (U[e, s] - np.maximum(v1, v2)).min())
            worst_form = max(worst_form, np.abs(v1 - v2).max())
    print(f"beta in [{b1}, {b2}]: 8e5 random (box point, beta) per subinterval, {nsub} subintervals")
    print(f"  min(box upper bound - point value of tau^2) = {worst_gap:.3e}  (>= 0 required)")
    print(f"  max |direct form - q-form| at the sample points = {worst_form:.2e}")
