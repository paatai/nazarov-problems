# Curated by Paata Ivanisvili
"""Numerical test (evidence only) of Lemma 1, of (4.3) and of the bound f <= m(kappa) for random polytopes that contain e, -e, z_0 and lie in B(z_0, sqrt(1+b^2))."""
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(5); worst = 0; worst3 = 9; worstm = 9
for trial in range(12):
    b = rng.uniform(0, 0.8); z0 = np.array([0, b, 0.0]); n = rng.integers(3, 12)
    X = rng.normal(size=(n, 3)); X = z0 + X / np.linalg.norm(X, axis=1)[:, None] * np.sqrt(1 + b * b) * rng.uniform(0.3, 1, size=(n, 1)) ** (1 / 3)
    Z = np.vstack([[1, 0, 0], [-1, 0, 0], z0, X]); H = ConvexHull(Z); A, c = H.equations[:, :3], -H.equations[:, 3]

    def f(om, m=30000):
        r = np.linspace(0, 2.6, m); z = np.outer(r, om); rhs = c[None] - z @ A[:, 1:].T; ae = A[:, 0]
        hi = np.where(ae > 1e-12, rhs / np.where(ae > 1e-12, ae, 1), np.inf).min(1); lo = np.where(ae < -1e-12, rhs / np.where(ae < -1e-12, ae, 1), -np.inf).max(1)
        ok = (rhs[:, np.abs(ae) <= 1e-12] >= -1e-12).all(1); L = np.where(ok, np.maximum(hi - lo, 0), 0); return np.trapezoid(L * r, r)
    ang = rng.uniform(-np.pi, np.pi, 24); F = [f(np.array([np.cos(a), np.sin(a)])) for a in ang]
    gauge = lambda x: 1e9 if (v := f(x / np.linalg.norm(x))) < 1e-7 else np.linalg.norm(x) * v ** -0.5
    for i in range(0, 24, 2):
        x1 = np.array([np.cos(ang[i]), np.sin(ang[i])]) * rng.uniform(.2, 2); x2 = np.array([np.cos(ang[i + 1]), np.sin(ang[i + 1])]); s = x1 + x2
        if min(F[i], F[i + 1]) > 1e-3: worst = max(worst, gauge(s) / (gauge(x1) + gauge(x2)))
    for x in Z[2:]:
        r = np.linalg.norm(x[1:]); 
        if r > 1e-3: worst3 = min(worst3, f(x[1:] / r) / (r * r / 3))
    for a, v in zip(ang, F):
        k = b * np.cos(a); H_ = k + np.sqrt(1 + k * k); r = np.linspace(0, H_, 4000); worstm = min(worstm, np.trapezoid(2 * r * np.sqrt(np.maximum(1 + 2 * k * r - r * r, 0)), r) - v)
print("largest gauge(x1+x2)/(gauge(x1)+gauge(x2)) = %.6f (must be <= 1)" % worst); print("smallest f(omega)/(r^2/3) for points of K = %.6f (must be >= 1)" % worst3); print("smallest m(kappa)-f = %.6f (must be >= 0)" % worstm)
