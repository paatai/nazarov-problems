"""Sanity checks for the geometric part of the reconstruction (no part of the proof).

1. Formula for the great-circle mean K_eps of V_eps = sum d_j x_j^2 + eps x_1^4.
2. For x whose great circle x^perp meets {K_eps = E} in exactly four points +-z1, +-z2:
   the two derivatives of K_eps along x^perp have equal modulus iff kappa*sin(4 alpha) = 0,
   where kappa cos(4(theta-theta_1)) is the 4th harmonic and theta_0 the direction of the 2nd harmonic.
3. Closed formulas for z(x) = A exp(2 i (theta_0-theta_1)).
4. Area of the shadow region {x : x^perp misses {K = E}} as E tends to the saddle value.
"""
import numpy as np

rng = np.random.default_rng(1)
d = np.array([0.0, 1.0, 2.3])


def V(x, eps):
    return (d * x**2).sum(-1) + eps * x[..., 0] ** 4


def K(z, eps):
    return 0.5 * (d.sum() - (d * z**2).sum(-1)) + 3 * eps / 8 * (1 - z[..., 0] ** 2) ** 2


def gradK(z, eps):
    g = -d * z
    g = g.copy()
    g[..., 0] += 3 * eps / 8 * 2 * (1 - z[..., 0] ** 2) * (-2 * z[..., 0])
    return g


def frame(x):
    a = np.array([0.3, -0.5, 0.8])
    u = np.cross(x, a)
    u /= np.linalg.norm(u)
    return u, np.cross(x, u)


# 1. mean over great circles
err = 0
s = np.linspace(0, 2 * np.pi, 400, endpoint=False)
for _ in range(200):
    z = rng.normal(size=3)
    z /= np.linalg.norm(z)
    u, w = frame(z)
    circ = np.cos(s)[:, None] * u + np.sin(s)[:, None] * w
    err = max(err, abs(V(circ, 0.7).mean() - K(z, 0.7)))
print("max error of the formula for K_eps:", err)

# 2./3. asymmetry
from scipy.optimize import brentq


def analyse(x, E, eps, M=720):
    rho = 1 - x[0] ** 2
    f1 = (np.array([1.0, 0, 0]) - x[0] * x) / np.sqrt(rho)
    f2 = np.cross(x, f1)
    F = lambda th: K(np.cos(th) * f1 + np.sin(th) * f2, eps) - E
    th = np.linspace(0, np.pi, M + 1) + 1e-4
    val = np.array([F(t) for t in th])
    roots = [brentq(F, th[i], th[i + 1], xtol=1e-14) for i in range(M) if val[i] * val[i + 1] < 0]
    if len(roots) != 2:
        return None
    dF = []
    for r in roots:
        z = np.cos(r) * f1 + np.sin(r) * f2
        tau = -np.sin(r) * f1 + np.cos(r) * f2
        dF.append(gradK(z, eps) @ tau)
    # closed formulas in the frame (f1,f2), theta_1 = 0
    q11 = (d[0] - 2 * d[0] * x[0] ** 2 + x[0] ** 2 * (d * x**2).sum()) / rho
    q22 = (d[1] * x[2] ** 2 + d[2] * x[1] ** 2) / rho
    q12 = x[0] * x[1] * x[2] * (d[2] - d[1]) / rho
    zc = -0.5 * (0.5 * (q11 - q22) + 1j * q12) + 3 * eps / 8 * (rho**2 / 2 - rho)
    # z = A e^{2 i alpha0}: F = B + Re(z e^{-2 i th}) + (3 eps/64) rho^2 cos 4 th
    kap = 3 * eps * rho**2 / 64
    B = np.mean([K(np.cos(t) * f1 + np.sin(t) * f2, eps) for t in np.linspace(0, np.pi, 64, endpoint=False)])
    tt = rng.uniform(0, np.pi, 5)
    mod = np.array([B + (zc * np.exp(-2j * t)).real + kap * np.cos(4 * t) - E - F(t) for t in tt])
    al = np.angle(zc) / 2
    return dF[0] + dF[1], abs(dF[0]), kap * np.sin(4 * al), abs(mod).max()


saddle = K(np.array([0.0, 1.0, 0.0]), 0.0)
for eps in (0.0, 0.05, 0.4):
    out = []
    for _ in range(400):
        x = rng.normal(size=3)
        x /= np.linalg.norm(x)
        r = analyse(x, saddle + 0.1, eps)
        if r:
            out.append(r)
    out = np.array(out)
    print(f"eps={eps}: samples {len(out)}, model error {out[:,3].max():.1e}, "
          f"max|asym| {abs(out[:,0]).max():.3e}, median|asym|/|J| {np.median(abs(out[:,0])/out[:,1]):.3e}")
    if eps:
        ratio = out[:, 0] / out[:, 2]
        print("   asym/(kappa sin 4alpha): min |ratio|", abs(ratio).min(), " max", abs(ratio).max())
        print("   sign pattern constant for asym*sin4alpha:", np.unique(np.sign(ratio)))

# 4. shadow area for eps = 0: x^perp misses {q = s} iff mu_1(x) > s, (s in (d1,d2))
N = 200000
x = rng.normal(size=(N, 3))
x /= np.linalg.norm(x, axis=1)[:, None]
P = np.eye(3)[None] - x[:, :, None] * x[:, None, :]
Q = P @ np.diag(d) @ P + 1e3 * x[:, :, None] * x[:, None, :]
mu1 = np.linalg.eigvalsh(Q)[:, 0]
for s0 in (0.5, 0.8, 0.9, 0.95, 0.99, 0.999):
    print(f"s={s0}: fraction of the sphere in the shadow region {np.mean(mu1 > s0):.4f}")
