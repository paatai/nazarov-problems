"""Independent spot checks (evidence only) for constructor_A:
 (1) Prop 5.1: 3-term cyclic sum of K_1(y-x).K_1(z-x) = 1/(2R^2) for random triangles in R^3 (and 0 for collinear).
 (2) L16: max_{R>1} g(R), g(R) = int_{-1}^1 (R-t)/(1+R^2-2Rt) dt, and |g| < 1 inside.
 (3) (2.6.2) at m = 3, 4: P_h * |.|^{alpha-m} = (|.|^2+h^2)^{(alpha-m)/2}, P_h = c h^alpha (|z|^2+h^2)^{-(m+alpha)/2}.
 (4) (2.6.1) at m = 2, s = 1.5 for a NON-radial sum of Gaussians: tangential and normal off-plane field computed
     directly vs. via the in-plane field E.  E is computed by Gaussian subordination (1-D integral in t).
Single-threaded numpy/scipy/mpmath.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import mpmath as mp
from scipy.special import gamma as G

rng = np.random.default_rng(1)

# (1) Menger identity
K = lambda v: v / np.sum(v * v)
worst = 0.0
for _ in range(2000):
    x, y, z = rng.normal(size=(3, 3))
    lhs = K(y - x) @ K(z - x) + K(x - y) @ K(z - y) + K(x - z) @ K(y - z)
    a, b, c = np.linalg.norm(y - z), np.linalg.norm(x - z), np.linalg.norm(x - y)
    area = 0.5 * np.linalg.norm(np.cross(y - x, z - x))
    R = a * b * c / (4 * area)
    worst = max(worst, abs(lhs - 1 / (2 * R * R)) / (1 / (2 * R * R)))
x, y, z = np.array([0., 0, 0]), np.array([1., 2, 3]), np.array([2.5, 5, 7.5])
col = K(y - x) @ K(z - x) + K(x - y) @ K(z - y) + K(x - z) @ K(y - z)
print(f"(1) Menger cyclic identity: max rel. error over 2000 random triangles = {worst:.2e}; collinear sum = {col:.2e}")

# (2) L16
g = lambda R: mp.quad(lambda t: (R - t) / (1 + R * R - 2 * R * t), [-1, 1])
Rst = mp.findroot(lambda R: mp.diff(g, R), 1.2)
inside = max(abs(g(mp.mpf(k) / 100)) for k in range(1, 100))
print(f"(2) L16: argmax R = {mp.nstr(Rst, 8)}, max g = {mp.nstr(g(Rst), 8)}; max |g| inside (R<1, grid) = {mp.nstr(inside, 6)}")

# (3) (2.6.2) in m = 3, 4 by radial quadrature (mpmath)
mp.mp.dps = 25


def conv_radial(m, alpha, h, X):
    """(P_h * |.|^{alpha-m})(X e_1) in R^m via polar coordinates around 0 of the |.|^{alpha-m} factor."""
    p = (m + alpha) / 2
    J0 = mp.pi ** (mp.mpf(m) / 2) * mp.gamma(alpha / 2) / mp.gamma(p)
    c = 1 / J0
    sig_m2 = 2 * mp.pi ** (mp.mpf(m - 1) / 2) / mp.gamma(mp.mpf(m - 1) / 2)   # |S^{m-2}|
    # int_{R^m} c h^a (|X e1 - y|^2 + h^2)^{-p} |y|^{alpha-m} dy, y = r w, w.e1 = cos th
    inner = lambda r: mp.quad(lambda th: (X * X + r * r - 2 * X * r * mp.cos(th) + h * h) ** (-p) * mp.sin(th) ** (m - 2),
                              [0, mp.pi])
    val = mp.quad(lambda r: inner(r) * r ** (alpha - m) * r ** (m - 1), [0, X / 2, X, 2 * X + 1, mp.inf])
    return c * h ** alpha * sig_m2 * val


for m, s in [(3, 2.0), (3, 2.5), (4, 3.4), (3, 1.5)]:
    alpha = mp.mpf(m) - s + 1
    for h, X in [(1, 0.7), (0.5, 2.0)]:
        h, X = mp.mpf(h), mp.mpf(X)
        lhs = conv_radial(m, alpha, h, X)
        rhs = (X * X + h * h) ** ((alpha - m) / 2)
        print(f"(3) m={m} s={s} alpha={mp.nstr(alpha, 3)} h={h} |x|={X}: conv={mp.nstr(lhs, 14)}  closed={mp.nstr(rhs, 14)}")

# (4) (2.6.1) at m = 2, s = 1.5, non-radial Gaussian sum
s, m = 1.5, 2
alpha = m - s + 1
bumps = [(1.0, np.array([0.3, -0.2]), 0.35), (0.6, np.array([-0.8, 0.5]), 0.2), (1.4, np.array([0.9, 0.9]), 0.5)]
xs = np.linspace(-40, 40, 1601)
dx = xs[1] - xs[0]
tt = np.exp(xs)


def E_field(Y):
    """in-plane field E(y) = int K_s(z-y) f(z) dz at points Y (N,2), f = sum A exp(-|z-c|^2/(2 sg^2))."""
    out = np.zeros_like(Y)
    for A, c, sg in bumps:
        a = 1 / (2 * sg * sg)
        R2 = np.sum((Y - c) ** 2, axis=1)
        # int_0^inf t^{(s-1)/2} a (t+a)^{-1-m/2} pi^{m/2} exp(-t a R^2/(t+a)) dt, t = e^x (trapezoid in x)
        w = tt ** ((s - 1) / 2) * a * (tt + a) ** (-1 - m / 2) * np.pi ** (m / 2) * tt * dx
        I = np.exp(-np.outer(R2, tt * a / (tt + a))) @ w
        out += A * (c - Y) * (I / G((s + 1) / 2))[:, None]
    return out


def f_dens(Y):
    return sum(A * np.exp(-np.sum((Y - c) ** 2, axis=1) / (2 * sg * sg)) for A, c, sg in bumps)


x0, h = np.array([0.1, 0.4]), 0.6
# polar grid around x0: r = h tan(theta)
th_n, th_w = np.polynomial.legendre.leggauss(400)
th = (th_n + 1) * np.pi / 4
thw = th_w * np.pi / 4
ph = np.arange(256) * 2 * np.pi / 256
TH, PH = np.meshgrid(th, ph, indexing="ij")
Rr = h * np.tan(TH)
jac = h / np.cos(TH) ** 2 * Rr * (2 * np.pi / 256) * thw[:, None]
Y = np.stack([x0[0] + Rr * np.cos(PH), x0[1] + Rr * np.sin(PH)], axis=-1).reshape(-1, 2)
D = Y - x0
r2 = np.sum(D * D, axis=1)
J = jac.reshape(-1)
fv = f_dens(Y)
T_dir = np.sum((D * ((r2 + h * h) ** (-(s + 1) / 2) * fv * J)[:, None]), axis=0)
N_dir = -h * np.sum((r2 + h * h) ** (-(s + 1) / 2) * fv * J)
EY = np.concatenate([E_field(Y[i:i + 4096]) for i in range(0, len(Y), 4096)])
J0 = np.pi ** (m / 2) * G(alpha / 2) / G((m + alpha) / 2)
c = 1 / J0
wh = (r2 + h * h) ** (-(m + alpha) / 2)
T_E = c * h ** alpha * np.sum(EY * (wh * J)[:, None], axis=0)
N_E = c * h ** (alpha - 1) * np.sum(np.sum(D * EY, axis=1) * wh * J)
print(f"(4) s=1.5, non-radial f, point (x0,h)=({x0},{h}):")
print(f"    T direct = {T_dir},  T via E = {T_E}")
print(f"    N direct = {N_dir:.12f},  N via E = {N_E:.12f}")
