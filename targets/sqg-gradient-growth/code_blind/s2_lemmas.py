"""S2 evidence: test Lemma 3 (D(g) >= (4pi/57)|g|^3/m), Lemma 4 (|S| <= 3(2pi)^(-1/3)(D m)^(1/3)) and the pointwise
condition |S||g|^2 <= D/2 on many smooth periodic test functions.

D(g) is computed exactly (for trigonometric polynomials resolved by the grid) from D = 2 g.Lambda g - Lambda|g|^2 (identity F6).
For a shape theta, the condition |S||g|^2 <= D/2 is homogeneous of degree 1 in the amplitude, so each shape has a critical
half-oscillation m_crit = m * min_x D/(2|S||g|^2) (all x) and m_crit_max (only at the maximiser of |g|). Prop. 5 says m_crit >= 0.1122.
"""
import numpy as np
from spec import Grid

rng = np.random.default_rng(12345)
cD = 4 * np.pi / 57
cS = 3 * (2 * np.pi) ** (-1.0 / 3)
mstar = (2 * np.pi ** 1.5 / (171 * np.sqrt(3))) ** (2.0 / 3)


def analyse(g, th):
    F = g.fft(th)
    m = 0.5 * (th.max() - th.min())
    t1, t2 = g.grad(F)
    A2 = t1 ** 2 + t2 ** 2
    A = np.sqrt(A2)
    L1, L2 = g.ifft(g.kk * 1j * g.k1 * F), g.ifft(g.kk * 1j * g.k2 * F)
    D = 2 * (t1 * L1 + t2 * L2) - g.Lam(g.fft(A2))
    du = g.grad_u(F)
    s11, s22 = du[0][0], du[1][1]
    s12 = 0.5 * (du[0][1] + du[1][0])
    Snorm = np.sqrt(s11 ** 2 + s12 ** 2)  # eigenvalues +-sqrt(s11^2+s12^2) since s22=-s11
    mask = A > 1e-6 * A.max()
    r3 = (D * m / np.where(mask, A ** 3, 1))[mask]
    r4 = (Snorm / (cS * np.cbrt(np.maximum(D, 1e-300) * m)))[mask]
    crit = (m * D / (2 * np.maximum(Snorm * A2, 1e-300)))[mask]
    imax = np.unravel_index(np.argmax(A2), A2.shape)
    crit_max = m * D[imax] / (2 * max(Snorm[imax] * A2[imax], 1e-300))
    return r3.min(), r4.max(), crit.min(), crit_max, D.min() / (A2.max() ** 1.5 / m)


def random_shape(g, K0, decay):
    F = np.zeros((g.N, g.N), dtype=complex)
    sel = (np.abs(g.k1) <= K0) & (np.abs(g.k2) <= K0) & (g.kk > 0)
    F[sel] = (rng.standard_normal(sel.sum()) + 1j * rng.standard_normal(sel.sum())) * (g.kk[sel] ** (-decay))
    th = g.ifft(F)
    return th - th.mean()


g64 = Grid(64)
g256 = Grid(256)
worst = {"r3": (np.inf, None), "r4": (0, None), "crit": (np.inf, None), "critmax": (np.inf, None)}


def record(name, res):
    r3, r4, crit, critmax, _ = res
    if r3 < worst["r3"][0]:
        worst["r3"] = (r3, name)
    if r4 > worst["r4"][0]:
        worst["r4"] = (r4, name)
    if crit < worst["crit"][0]:
        worst["crit"] = (crit, name)
    if critmax < worst["critmax"][0]:
        worst["critmax"] = (critmax, name)


for trial in range(300):
    K0 = int(rng.integers(1, 13))
    decay = float(rng.uniform(0.0, 3.0))
    th = random_shape(g64, K0, decay)
    record(f"random K0={K0} decay={decay:.2f} #{trial}", analyse(g64, th))

X1, X2 = g256.x1, g256.x2
special = {
    "sin x1": np.sin(X1),
    "sin x1 + sin x2": np.sin(X1) + np.sin(X2),
    "sin x1 sin x2": np.sin(X1) * np.sin(X2),
    "S3 datum": (np.sin(X1) + 0.25 * np.cos(2 * X1)) - (np.sin(X2) + 0.25 * np.cos(2 * X2)),
    "f(x1)-f(x2), f=sin+0.5cos2": (np.sin(X1) + 0.5 * np.cos(2 * X1)) - (np.sin(X2) + 0.5 * np.cos(2 * X2)),
}
for a in [1.0, 2.0, 4.0, 8.0]:
    special[f"tanh({a} sin x1)"] = np.tanh(a * np.sin(X1))
    special[f"tanh({a} sin x1) tanh({a} sin x2)"] = np.tanh(a * np.sin(X1)) * np.tanh(a * np.sin(X2))
    special[f"tanh({a}(sin x1+sin x2))"] = np.tanh(a * (np.sin(X1) + np.sin(X2)))
for s in [0.3, 0.6, 1.0]:
    r2 = (2 - 2 * np.cos(X1 - np.pi)) + (2 - 2 * np.cos(X2 - np.pi))
    special[f"bump exp(-r^2/{s}^2)"] = np.exp(-r2 / s ** 2)
    special[f"vortex-like r e^(-r^2/s^2) cos(phi), s={s}"] = 2 * np.sin(X1 - np.pi) * np.exp(-r2 / s ** 2)
for name, th in special.items():
    res = analyse(g256, th - th.mean())
    record(name, res)
    print(f"{name:42s} min D m/|g|^3={res[0]:.4f}  max |S|/(cS(Dm)^1/3)={res[1]:.4f}  m_crit={res[2]:.4f}  m_crit(at argmax)={res[3]:.4f}")

print()
print(f"Lemma 3 constant 4pi/57 = {cD:.4f}; smallest observed D m/|g|^3 = {worst['r3'][0]:.4f}  ({worst['r3'][1]})")
print(f"Lemma 4: largest observed |S|/(3(2pi)^(-1/3)(Dm)^(1/3)) = {worst['r4'][0]:.4f} (must be <= 1)  ({worst['r4'][1]})")
print(f"Prop 5: m_* = {mstar:.4f}; smallest observed m_crit over all points = {worst['crit'][0]:.4f}  ({worst['crit'][1]})")
print(f"        smallest observed m_crit at the maximiser of |g| = {worst['critmax'][0]:.4f}  ({worst['critmax'][1]})")
