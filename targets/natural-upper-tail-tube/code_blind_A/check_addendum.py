"""Curated by Paata Ivanisvili.

Sanity check of Step 2 of the proof of S2 (Addendum A.1); evidence only.
For random admissible frequencies omega_0..omega_m (m = 2, 3, 4) it checks, for good k,
  g >= 1/8 on the segment I_k,  g <= -1/8 on the boundary of the cell C_k,  |I_k| >= delta,
and the density of good cells against the bound theta_1/(16 pi) * d.
"""
import numpy as np

rng = np.random.default_rng(11)
T0 = np.arccos(7 / 8)


def run(m, delta, lam):
    th1 = min(0.99, np.arccos(1 - 1 / (8 * (m - 0.25))))
    Q, _ = np.linalg.qr(rng.normal(size=(m, m)))
    W = np.zeros((m, m))  # rows omega_1..omega_m
    W[0] = Q[0] * (2 * T0 / delta) * rng.uniform(0.7, 1.0)
    for j in range(1, m):
        W[j] = lam * (Q[j] + 0.05 * rng.normal(size=m))
    Winv = np.linalg.inv(W)  # columns: dual basis; x = Winv @ s has omega_j.x = s_j
    corners = np.array(np.meshgrid(*[[-np.pi, np.pi]] * m)).reshape(m, -1)
    X = Winv @ corners
    diam = max(np.linalg.norm(X[:, a] - X[:, b]) for a in range(X.shape[1]) for b in range(X.shape[1]))
    v = rng.normal(size=m)
    w0 = v / np.linalg.norm(v) * th1 / (4 * diam) * rng.uniform(0.5, 1.0)
    dens = abs(np.linalg.det(W)) / (2 * np.pi) ** m
    seg = 2 * T0 * np.linalg.norm(Winv[:, 0])

    def g(x):  # x: m x n
        return np.cos(W @ x).sum(axis=0) - (m - 0.25) * np.cos(w0 @ x)

    K = rng.integers(-4000, 4000, size=(m, 20000))
    xk = Winv @ (2 * np.pi * K)
    phase = np.abs((w0 @ xk + np.pi) % (2 * np.pi) - np.pi)
    good = np.where(phase <= th1 / 2)[0]
    lo, hi = np.inf, -np.inf
    for i in good[:400]:
        t = np.linspace(-T0, T0, 41)
        s = np.zeros((m, 41)); s[0] = t
        lo = min(lo, g(xk[:, [i]] + Winv @ s).min())
        s = rng.uniform(-np.pi / 3, np.pi / 3, size=(m, 600))
        s[rng.integers(0, m, 600), np.arange(600)] = rng.choice([-1, 1], 600) * np.pi / 3
        s[:, :m * 2] = 0
        for j in range(m):
            s[j, 2 * j], s[j, 2 * j + 1] = np.pi / 3, -np.pi / 3
        hi = max(hi, g(xk[:, [i]] + Winv @ s).max())
    return th1, dens, seg, lo, hi, good.size / 20000 * dens / (th1 / (16 * np.pi) * dens)


print("%2s %6s %7s | %7s %10s %8s %9s %9s %18s" %
      ("m", "delta", "Lambda0", "theta1", "density d", "|I_k|", "min I_k", "max dC_k", "good/claimed dens."))
for m in (2, 3, 4):
    for delta in (1.0, 0.3):
        for lam in (20.0, 200.0):
            th1, d, seg, lo, hi, r = run(m, delta, lam)
            assert seg >= delta and lo >= 1 / 8 - 1e-9 and hi <= -1 / 8 + 1e-9 and r >= 1
            print("%2d %6.2f %7.0f | %7.4f %10.3g %8.3f %9.4f %9.4f %18.2f" % (m, delta, lam, th1, d, seg, lo, hi, r))
print("all checks passed: |I_k| >= delta, g >= 1/8 on I_k, g <= -1/8 on the cell boundary")
