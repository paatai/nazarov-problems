"""Independent check of Theorem C: polygonal lengths of central sections of the 3-D fold body (no derivatives, no s-reduction).
Usage: python3 revolution_branches.py 0.5 0.05 1600 /tmp/fold.npz ; python3 fold_3d_check.py /tmp/fold.npz
"""
import sys
import numpy as np

d = np.load(sys.argv[1])
zz, RR, zs = d['z'], d['R'], float(d['zs'])


def Rfun(z):
    a = np.abs(z)
    return np.where(a <= zs, 1.0, np.interp(a, zz, RR))


rng = np.random.default_rng(1)
M = int(sys.argv[2]) if len(sys.argv) > 2 else 400000
t = 2 * np.pi * np.arange(M + 1) / M
worst = 0.0
for alpha in list(np.linspace(0, np.pi / 2, 13)) + list(rng.uniform(0, np.pi / 2, 7)):
    u = np.array([np.sin(alpha), 0.0, np.cos(alpha)])
    e1 = np.array([0.0, 1.0, 0.0])
    e2 = np.cross(u, e1)
    th = rng.uniform(0, 2 * np.pi)
    e1, e2 = np.cos(th) * e1 + np.sin(th) * e2, -np.sin(th) * e1 + np.cos(th) * e2
    X = np.cos(t)[:, None] * e1[None, :] + np.sin(t)[:, None] * e2[None, :]
    P = Rfun(X[:, 2])[:, None] * X
    L = np.sum(np.linalg.norm(np.diff(P, axis=0), axis=1))
    worst = max(worst, abs(L - 2 * np.pi))
    print(f"angle(u, axis) = {np.degrees(alpha):6.2f} deg: polygonal perimeter - 2 pi = {L - 2 * np.pi:+.2e}")
print(f"worst |per - 2 pi| over 20 directions: {worst:.2e}; body: sup|R-1| = {np.max(np.abs(RR - 1)):.4f}")
