# Curated by Paata Ivanisvili
# Checks (evidence only): Proposition 4 (a) on random functions on the cube; the integrals of Proposition 3 by quadrature;
# (4.1); the constants in Theorem 2 (HS_p => N_p) for a sample of p.
import numpy as np, math
from scipy.special import roots_hermitenorm
rng = np.random.default_rng(0)
n = 5; N = 1 << n
pop = np.array([bin(i).count("1") for i in range(N)])
H = np.array([[(-1) ** bin(i & j).count("1") for j in range(N)] for i in range(N)])
worst = 0
for _ in range(300):
    c = rng.standard_normal(N); f = H @ c; Nf = H @ (pop * c)
    F2 = f * f; NF2 = H @ (pop * (H @ F2 / N))
    D4 = sum(np.mean(((f - f[np.arange(N) ^ (1 << i)]) / 2) ** 4) for i in range(n))
    Gam = sum(((f - f[np.arange(N) ^ (1 << i)]) / 2) ** 2 for i in range(n))
    lhs = np.mean(f ** 3 * Nf); rhs = 0.75 * np.mean(F2 * NF2) + D4
    worst = max(worst, abs(lhs - rhs) / abs(lhs)); g = np.mean(f * f * Gam)
    assert g <= lhs * (1 + 1e-12) and lhs <= 3 * g * (1 + 1e-12)
print("Prop. 4(a) relative error %.1e" % worst)
x, w = roots_hermitenorm(40); w = w / w.sum()
X, Y = np.meshgrid(x, x, indexing="ij"); W = np.outer(w, w); r2 = X**2 + Y**2
f = Y * (6 - r2); Lf = Y * (14 - 3 * r2)
print("Prop. 3: E f^4 = %.6f, E f^3 Lf = %.6f, ratio %.8f (49/15 = %.8f)" % ((W*f**4).sum(), (W*f**3*Lf).sum(), (W*f**3*Lf).sum()/(W*f**4).sum(), 49/15))
g = 5*x - x**3; Lg = 11*x - 3*x**3
print("         projections: ratio %.8f (89/27 = %.8f)" % ((w*g**3*Lg).sum()/(w*g**4).sum(), 89/27))
a, b = rng.standard_normal((2, 10**6)) * np.exp(rng.normal(0, 2, (2, 10**6)))
for p in (2.5, 4, 7):
    M = lambda t: np.sign(t) * np.abs(t) ** (2 / p)
    print("(4.1) p=%.1f: max ratio %.6f (<= 1)" % (p, (np.abs(M(a) - M(b)) ** p / (2 ** (p - 2) * (a - b) ** 2)).max()))
for p in (2.5, 4, 7):
    t0 = 2 ** (1 - 3 * p); print("p=%.1f: (2^(p-1) k t)^(1/p) = %.6f, required 0.25" % (p, (2 ** (p - 1) * t0) ** (1 / p)))
