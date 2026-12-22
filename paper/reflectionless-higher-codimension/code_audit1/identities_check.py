# Curated by Paata Ivanisvili
# Independent tests of formulas of the paper (no proof depends on them).
import numpy as np
from math import gamma, pi, log, sqrt
from scipy.special import digamma
from scipy.integrate import quad

rng = np.random.default_rng(7)
K = lambda x, n: x / np.linalg.norm(x) ** (n + 1)
Phi = lambda x, n: -np.linalg.norm(x) ** (1 - n) / (n - 1)

def sfb(y, z, n):
    ny, nz, r = (np.linalg.norm(v) for v in (y, z, y - z))
    return (r ** (1 - n) - nz ** (1 - n)) / ny ** (n + 1) + (n - 1) * K(y, n) @ K(y - z, n)

def sfb2(y, z, n):
    return (n - 1) / np.linalg.norm(y) ** (n + 1) * (y @ K(y - z, n) - Phi(y - z, n) + Phi(z, n))

def Brsf(y, z, n):            # (1.2) of the paper on square functions, x = 0, s = n
    p, q, r = (np.linalg.norm(v) for v in (y, z, y - z))
    return ((r ** (1 - n) - q ** (1 - n)) / p ** (n + 1) + (r ** (1 - n) - p ** (1 - n)) / q ** (n + 1)
            + (n - 1) * (K(y, n) @ K(y - z, n) + K(z, n) @ K(z - y, n)))

# 1. (5.1) and the kernel of the square function paper; homogeneity; (5.2)
err, sup = 0.0, [0.0, 0.0, 0.0]
for _ in range(40000):
    d = int(rng.integers(3, 9)); n = int(rng.integers(2, d))
    y = rng.normal(size=d); z = rng.normal(size=d) * np.exp(rng.normal() * 2)
    if rng.random() < .3: z = y + 1e-2 * rng.normal(size=d)
    a, a2, c = sfb(y, z, n), sfb2(y, z, n), sfb(z, y, n)
    B = a + c
    scale = abs(a) + abs(c)
    err = max(err, abs(a - a2) / scale, abs(B - Brsf(y, z, n)) / scale)
    ny, nz, r = (np.linalg.norm(v) for v in (y, z, y - z)); t = abs(log(nz / ny))
    if t <= log(2):
        sup[0] = max(sup[0], abs(B) * ny ** (n + 1) * r ** (n - 1))
        sup[1] = max(sup[1], scale * ny ** n * r ** n)
    else:
        sup[2] = max(sup[2], scale * np.exp(t) * ny ** n * nz ** n)
print("1. (5.1) = (1.2) of [RSF]: relative error %.1e;  sup of the quotients in (5.2): %.1f %.1f %.1f" % (err, *sup))

# 2. trace formula (3.1), and the lower bound (3.5)
e1, m2 = 0.0, 1e9
for _ in range(4000):
    d = int(rng.integers(4, 9)); n = int(rng.integers(2, d))
    z = rng.normal(size=d); H = np.linalg.qr(rng.normal(size=(d, n + 1)))[0]
    r = np.linalg.norm(z)
    D2 = np.eye(d) * r ** (-n - 1) - (n + 1) * r ** (-n - 3) * np.outer(z, z)
    zp = z - H @ (H.T @ z)
    e1 = max(e1, abs(np.trace(H.T @ D2 @ H) - (n + 1) * zp @ zp / r ** (n + 3)) * r ** (n + 1))
    T = np.linalg.qr(rng.normal(size=(d, n)))[0]; Q = np.eye(d) - T @ T.T
    q = Q @ z; s = q @ q
    W = Q * (1 + s) ** -.5 - np.outer(q, q) * (1 + s) ** -1.5
    m2 = min(m2, np.trace(H.T @ W @ H) * (1 + s) ** 1.5)
print("2. (3.1): error %.1e;  (3.5): smallest quotient %.4f (must be >= 1)" % (e1, m2))

# 3. the constant b and the potential of a flat measure
def bconst(n): return pi ** (n / 2) * gamma(.5) / gamma((n + 1) / 2)
def sphere(n): return 2 * pi ** (n / 2) / gamma(n / 2)
e3 = max(abs(sphere(n) * quad(lambda r: r ** (n - 1) * (1 + r * r) ** (-(n + 1) / 2), 0, np.inf)[0] - bconst(n)) for n in range(2, 7))
print("3. b: %.1e" % e3)

# 4. the identity of Lemma 5.2 without the term T:  int f(y) B(y,z) = -2(n-1) int f (u(y)-u(0))/|y|^{n+1} + J_f
#    for mu = H^n on the plane at height h = 1 above the base point 0 (so u(y)-u(0) = -b on the plane)
def test(n, f, Nr=240, Nth=120, Ns=420):
    gx, gw = np.polynomial.legendre.leggauss(Nr);  lr = 0.5 * (gx + 1) * 10 - 6; wr = gw * 5; r = np.exp(lr); wr = wr * r ** n * sphere(n)
    tx, tw = np.polynomial.legendre.leggauss(Nth); th = 0.5 * (tx + 1) * pi; wth = tw * pi / 2 * np.sin(th) ** (n - 2) * (2.0 if n == 2 else sphere(n - 1))
    sx, sw = np.polynomial.legendre.leggauss(Ns);  ls = 0.5 * (sx + 1) * 34 - 20; ws = sw * 17; s = np.exp(ls); ws = ws * s ** n
    I = J = 0.0
    for ri, wi in zip(r, wr):
        S, TH = np.meshgrid(s, th, indexing='ij')
        rho2 = ri * ri + S * S + 2 * ri * S * np.cos(TH)          # |z'|^2
        y2, z2 = ri * ri + 1, rho2 + 1
        ny, nz = np.sqrt(y2), np.sqrt(z2)
        yz = 0.5 * (y2 + z2 - S * S)
        b1 = (S ** (1 - n) - nz ** (1 - n)) / ny ** (n + 1) + (n - 1) * (y2 - yz) / (ny ** (n + 1) * S ** (n + 1))
        b2 = (S ** (1 - n) - ny ** (1 - n)) / nz ** (n + 1) + (n - 1) * (z2 - yz) / (nz ** (n + 1) * S ** (n + 1))
        W = ws[:, None] * wth[None, :]
        fy = f(np.log(ny))
        I += wi * np.sum(W * fy * (b1 + b2))
        J -= wi * np.sum(ws * np.sum(wth[None, :] * fy * (b1 - b2), axis=1))   # principal value: first over the spheres |y-z| = s
    main = 2 * (n - 1) * bconst(n) * np.sum(wr * f(0.5 * np.log(r * r + 1)) * (r * r + 1) ** (-(n + 1) / 2))
    return I, J, main
for n in (2, 3):
    for c, w in ((0.9, 3.0), (0.5, 6.0)):
        I, J, m = test(n, lambda t: np.exp(-w * (t - c) ** 2))
        print("4. n=%d: int f B = %.8f,  J_f = %.8f,  -2(n-1) int f (u-u(0))/|y|^{n+1} = %.8f,  defect %.1e" % (n, I, J, m, I - J - m))

# 5. (1.6) against the list of good pairs
bad = 0
for d in range(3, 61):
    for n in range(2, d):
        good = digamma(n / 2) + digamma((d - n) / 2) <= digamma(1.5) + digamma((d + 1) / 2) + 1e-13
        m = min(n, d - n)
        lst = d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)
        bad += good != lst
print("5. pairs with d <= 60 where (1.6) and the list differ:", bad)

# 6. theta_R -> 1 and the integral in Section 3.3
print("6. int_0^a (1+s^2)^(-3/2) ds - a/sqrt(1+a^2): %.1e" % max(abs(quad(lambda s: (1 + s * s) ** -1.5, 0, a)[0] - a / sqrt(1 + a * a)) for a in (.3, 1, 4, 20)))
