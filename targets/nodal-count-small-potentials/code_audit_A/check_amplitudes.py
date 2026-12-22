# Curated by Paata Ivanisvili
"""Corollary 6.3: near points x of K an eigenfunction is 2 Re(a1 exp(i S1/h) + a2 exp(i S2/h)) + O(h), |a_i|^2 -> rho_i = 1/(4 pi T |d_tau average(omega_i)|).
The covectors are computed from the average of V over great circles, the phases by integrating them along geodesics, the amplitudes by a linear fit
on a disc of radius 1.2 wavelengths.  Nothing from the eigenfunction enters except its values and its shift mu."""
import sys, numpy as np, scipy.linalg as sla
from sphere_nodal import *
from scipy.optimize import brentq
n = int(sys.argv[1]); eps = float(sys.argv[2]); eta = float(sys.argv[3]); L = int(sys.argv[4]); target = float(sys.argv[5]); npts = int(sys.argv[6])
rng = np.random.default_rng(11)
terms = [(1.0, (0, 2, 0)), (2.0, (0, 0, 2)), (eps, (4, 0, 0))]
if eta: terms += [(eta, (1, 1, 2)), (0.7 * eta, (0, 1, 3)), (-0.6 * eta, (3, 0, 1)), (0.5 * eta, (1, 2, 0)), (0.4 * eta, (0, 0, 1)), (-0.8 * eta, (3, 1, 0))]
Vf = lambda Q: sum(c * Q[..., 0] ** a * Q[..., 1] ** b * Q[..., 2] ** d for c, (a, b, d) in terms)
S16 = np.arange(16) * np.pi / 8
def frame(x):
    a = np.array([0.31, 0.52, 0.79]) if abs(x @ [0.31, 0.52, 0.79]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(x, a); u /= np.linalg.norm(u); return u, np.cross(x, u)
def avg(w):
    w = w / np.linalg.norm(w); u, v = frame(w); return Vf(np.cos(S16)[:, None] * u + np.sin(S16)[:, None] * v).mean()
def gradavg(w):
    u, v = frame(w); h = 1e-5
    return ((avg(w + h * u) - avg(w - h * u)) * u + (avg(w + h * v) - avg(w - h * v)) * v) / (2 * h)
def roots_on_circle(x, mu, M=720):
    u, v = frame(x); f = lambda s: avg(np.cos(s) * u + np.sin(s) * v) - mu
    s = np.linspace(0, np.pi, M // 4 + 1); val = np.array([f(a) for a in s]); out = []
    for i in range(len(s) - 1):
        if val[i] * val[i + 1] < 0:
            r = brentq(f, s[i], s[i + 1], xtol=1e-13); out.append(np.cos(r) * u + np.sin(r) * v)
    return out
def follow(x, w0, mu):
    """omega on C_x with average = mu near w0"""
    u, v = frame(x); f = lambda s: avg(np.cos(s) * u + np.sin(s) * v) - mu; s = np.arctan2(w0 @ v, w0 @ u)
    for _ in range(12):
        h = 1e-5; s -= f(s) / ((f(s + h) - f(s - h)) / (2 * h))
    return np.cos(s) * u + np.sin(s) * v
H, B = hamiltonian(n, terms, 1.0, L); k0 = sum(2 * l + 1 for l in range(B.l0, n))
w, vec = sla.eigh(H.toarray(), subset_by_index=[k0, k0 + 2 * n], overwrite_a=True)
j = np.argmin(np.abs(w - target)); mu, c = w[j], vec[:, j]; hinv = n + 0.5
# T = int_gamma dl/|grad average| by following the flow of grad(average) x omega on one component
p = np.array([1.0, 0, 0]); u, v = frame(p)
r = brentq(lambda s: avg(np.cos(s) * p + np.sin(s) * u) - mu, 1e-3, np.pi / 2 - 0.05) if avg(np.cos(np.pi / 2 - 0.05) * p + np.sin(np.pi / 2 - 0.05) * u) < mu else None
y = np.cos(r) * p + np.sin(r) * u; Y = lambda q: np.cross(gradavg(q), q); dt = 0.01; y0 = y.copy(); T = 0; prev = None
for step in range(200000):
    k1 = Y(y); k2 = Y(y + dt / 2 * k1); k3 = Y(y + dt / 2 * k2); k4 = Y(y + dt * k3); yn = y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); yn /= np.linalg.norm(yn)
    d0 = (y - y0) @ Y(y0); d1 = (yn - y0) @ Y(y0)
    if step > 10 and d0 < 0 <= d1 and np.linalg.norm(yn - y0) < 0.2: T += dt * (-d0) / (d1 - d0); break
    T += dt; y = yn
print(f"n={n} eps={eps} eta={eta} L={L}: mu={mu:.5f}, period T={T:.4f} (steps {step})", flush=True)
tab = []; tries = 0
while len(tab) < npts and tries < 40 * npts:
    tries += 1
    x = rng.normal(size=3); x /= np.linalg.norm(x); om = roots_on_circle(x, mu)
    if len(om) != 2: continue
    tau = [np.cross(o, x) for o in om]; der = [abs(gradavg(o) @ t) for o, t in zip(om, tau)]
    if min(der) < 0.25: continue          # stay away from the caustic
    rho = [1 / (4 * np.pi * T * d) for d in der]
    e1, e2 = frame(x); R = 1.2 * 2 * np.pi / n; q = rng.uniform(-R, R, (400, 2)); q = q[np.hypot(*q.T) < R][:80]
    A = np.zeros((len(q), 4)); val = np.zeros(len(q)); P = []
    for m, (a, b) in enumerate(q):
        d = np.hypot(a, b); dr = (a * e1 + b * e2) / d; pt = np.cos(d) * x + np.sin(d) * dr; P.append(pt)
        for i in (0, 1):
            f = [np.cross(om[i], x) @ dr]
            for s in (d / 2, d):
                z = np.cos(s) * x + np.sin(s) * dr; tz = -np.sin(s) * x + np.cos(s) * dr; f.append(np.cross(follow(z, om[i], mu), z) @ tz)
            S = d / 6 * (f[0] + 4 * f[1] + f[2]); A[m, 2 * i] = 2 * np.cos(hinv * S); A[m, 2 * i + 1] = -2 * np.sin(hinv * S)
    P = np.array(P); val = eval_points(B, c, np.arccos(P[:, 2]), np.arctan2(P[:, 1], P[:, 0]))
    sol, *_ = np.linalg.lstsq(A, val, rcond=None); res = np.linalg.norm(A @ sol - val) / np.linalg.norm(val)
    a2 = [sol[0] ** 2 + sol[1] ** 2, sol[2] ** 2 + sol[3] ** 2]
    tab.append([a2[0] / rho[0], a2[1] / rho[1], rho[0] / rho[1], a2[0] / a2[1], res])
    if len(tab) <= 6: print(f"  x={np.round(x,3)}: |a1|^2/rho1={tab[-1][0]:.3f} |a2|^2/rho2={tab[-1][1]:.3f}; rho1/rho2={tab[-1][2]:.3f} fitted ratio {tab[-1][3]:.3f}; relative residual {res:.3f}", flush=True)
tab = np.array(tab)
print(f"  {len(tab)} points: |a_i|^2/rho_i mean {tab[:, :2].mean():.3f} sd {tab[:, :2].std():.3f}; max |log(fitted ratio/predicted ratio)| {np.abs(np.log(tab[:,3]/tab[:,2])).max():.3f} median {np.median(np.abs(np.log(tab[:,3]/tab[:,2]))):.3f}; residual median {np.median(tab[:,4]):.3f}")
