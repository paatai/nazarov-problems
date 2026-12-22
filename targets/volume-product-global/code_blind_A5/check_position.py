"""Lemma 2 (random H, quadrature) and Lemma 3 in R^3 for the extremal weights omega = (1+eps)^2 on {<Aw,w> > 0}, 1 elsewhere.  Evidence only."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(3)

# Lemma 2: E over S^(n-1) by Gaussian samples (common random numbers), n = 3, 5, 12
for n in (3, 5, 12):
    Z = rng.normal(size=(400000, n)); w2 = Z ** 2 / (Z ** 2).sum(1)[:, None]; q1 = 9; q2 = 0
    for _ in range(60):
        h = rng.normal(size=n); h -= h.mean(); h *= rng.uniform(.03, .1) / np.linalg.norm(h); H = np.linalg.norm(h)
        for t in (.3, .7, 1.0):
            e = np.exp(2 * t * h); dW = -(w2 @ (h * e)) * (w2 @ e) ** -1.5
            # variance reduction: subtract the exact mean 0 of <Hw,w>
            m = -(dW + w2 @ h).mean(); a = 2 * t * H * H * (n - 1) / (n * (n + 2)) * np.exp(-2 * H - .25 * np.exp(2 * H) * H * H)
            b = np.exp(5 * H) * (1 + H * H) * H * np.sqrt(2 / (n * (n + 2)))
            q1 = min(q1, m / a); q2 = max(q2, np.abs(dW).mean() / b)
    print(f"n={n}: min (-E W')/(bound a) = {q1:.4f} (>= 1), max E|W'|/(bound b) = {q2:.4f} (<= 1)")

# Lemma 3 in R^3: product quadrature on the sphere, H diagonal
x, wx = np.polynomial.legendre.leggauss(400); ph = (np.arange(800) + .5) * 2 * np.pi / 800
cz = x[:, None] * np.ones(800); sz = np.sqrt(1 - x ** 2)[:, None]
w1, w2_, w3 = (sz * np.cos(ph)) ** 2, (sz * np.sin(ph)) ** 2, cz ** 2; wt = wx[:, None] * np.ones(800) / 1600
eps = .009
for name, A in (("<Aw,w> = w3^2 - w1^2", w3 - w1), ("w3^2 - 1/3", w3 - 1 / 3), ("1/3 - w3^2", 1 / 3 - w3)):
    om = np.where(A > 0, (1 + eps) ** 2, 1.0)
    F = lambda p: -(wt * om * (np.exp(2 * p[0]) * w1 + np.exp(2 * p[1]) * w2_ + np.exp(-2 * p[0] - 2 * p[1]) * w3) ** -.5).sum()
    r = minimize(F, [0, 0], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-16, maxiter=4000)); p = r.x
    e = np.array([p[0], p[1], -p[0] - p[1]]); q = np.exp(2 * e[0]) * w1 + np.exp(2 * e[1]) * w2_ + np.exp(2 * e[2]) * w3
    mom = [(wt * om * v * np.exp(2 * ei) * q ** -1.5).sum() for v, ei in zip((w1, w2_, w3), e)]
    # rho of TK, as a function of the direction before the map: |Tw| rho_K(w)
    rT = np.sqrt(q) * om ** .5
    print(f"{name}: |H| = {np.linalg.norm(e):.6f} (bound (3.2): {.5*eps*(15/2)**.5*1.112:.4f}), max/min rho_TK = {rT.max()/rT.min():.6f} <= {np.exp(eps*3.224):.6f}; moments {mom[0]:.8f} {mom[1]:.8f} {mom[2]:.8f}")
