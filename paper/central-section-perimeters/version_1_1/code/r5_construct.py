"""R5: non-convex Lipschitz bodies of revolution with all central sections of perimeter 2*pi.

rho(theta) = g(|theta_3|); g = 1 on [0, z0]; on (z0, z0+eta] g' = X = Phi_-(y, g, B) (steep root), on (z0+eta, 1]
g' = X = Phi_+(y, g, B) (small root), where X solves  (y/(2g)) X^2 + X + B(y) = 0,
  B(y) = (1/pi) int_0^y X(z)^2 Xi(y,z) dz,  Xi(y,z) = int_0^1 sqrt(v/(1-v)) (g^2 - X^2 z^2 v)/(g^2 + X^2 (y^2-z^2) v)^{3/2} dv,
(g, X evaluated at z).  This is the derivative of  g(y) = 1 - (y/pi) int_0^y g'^2 Theta(y,z) dz, which is equivalent to
per(s) = 2 pi for all s.  Solved by trapezoid collocation (O(h^2)); then perimeters are recomputed independently.
"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import roots_jacobi

xj, wj = roots_jacobi(48, -0.5, 0.5)
VJ = (xj + 1) / 2; WJ = wj / 2


def Xi(y, z, G, X):
    z = np.atleast_1d(z); G = np.atleast_1d(G); X = np.atleast_1d(X)
    num = G[:, None] ** 2 - (X[:, None] * z[:, None]) ** 2 * VJ[None, :]
    den = (G[:, None] ** 2 + X[:, None] ** 2 * (y * y - z[:, None] ** 2) * VJ[None, :]) ** 1.5
    return (num / den) @ WJ


def roots(y, G, B, branch):
    disc = 1 - 2 * y * B / G
    if disc < 0:
        raise RuntimeError("negative discriminant at y=%g" % y)
    return G / y * (-1 + branch * np.sqrt(disc))


def solve(z0, eta, n1, n2):
    y1 = z0 + eta
    zs1 = np.linspace(z0, y1, n1 + 1); h1 = eta / n1
    zs2 = np.linspace(y1, 1.0, n2 + 1); h2 = (1 - y1) / n2
    X1 = np.zeros(n1 + 1); G1 = np.ones(n1 + 1)
    X2 = np.zeros(n2 + 1); G2 = np.ones(n2 + 1)
    w1 = np.full(n1 + 1, h1); w1[0] = w1[-1] = h1 / 2
    w2 = np.full(n2 + 1, h2); w2[0] = w2[-1] = h2 / 2
    Bs1 = np.zeros(n1 + 1); Bs2 = np.zeros(n2 + 1)
    # phase 1
    X1[0] = roots(z0, 1.0, 0.0, -1)
    for i in range(1, n1 + 1):
        y = zs1[i]
        hist = np.sum(w1[:i] * X1[:i] ** 2 * Xi(y, zs1[:i], G1[:i], X1[:i])) / np.pi
        x = X1[i - 1]
        for _ in range(50):
            G = G1[i - 1] + h1 / 2 * (X1[i - 1] + x)
            B = hist + (h1 / 2) * x ** 2 * Xi(y, y, G, x)[0] / np.pi
            xn = roots(y, G, B, -1)
            if abs(xn - x) < 1e-15: x = xn; break
            x = xn
        X1[i] = x; G1[i] = G1[i - 1] + h1 / 2 * (X1[i - 1] + x); Bs1[i] = B
    # phase 2
    G2[0] = G1[-1]
    B = np.sum(w1 * X1 ** 2 * Xi(y1, zs1, G1, X1)) / np.pi
    X2[0] = roots(y1, G2[0], B, +1); Bs2[0] = B
    for j in range(1, n2 + 1):
        y = zs2[j]
        hist = (np.sum(w1 * X1 ** 2 * Xi(y, zs1, G1, X1)) +
                np.sum(w2[:j] * X2[:j] ** 2 * Xi(y, zs2[:j], G2[:j], X2[:j]))) / np.pi
        x = X2[j - 1]
        for _ in range(50):
            G = G2[j - 1] + h2 / 2 * (X2[j - 1] + x)
            B = hist + (h2 / 2) * x ** 2 * Xi(y, y, G, x)[0] / np.pi
            xn = roots(y, G, B, +1)
            if abs(xn - x) < 1e-16: x = xn; break
            x = xn
        X2[j] = x; G2[j] = G2[j - 1] + h2 / 2 * (X2[j - 1] + x); Bs2[j] = B
    return dict(z0=z0, y1=y1, zs1=zs1, X1=X1, G1=G1, zs2=zs2, X2=X2, G2=G2, B1=Bs1, B2=Bs2)


def make_interp(sol):
    z0, y1 = sol['z0'], sol['y1']
    segs = [(sol['zs1'], sol['X1'], sol['G1']), (sol['zs2'], sol['X2'], sol['G2'])]
    def gX(z):
        z = np.abs(np.asarray(z, float)); sgn = 1.0
        g = np.ones_like(z); X = np.zeros_like(z)
        for zs, Xs, Gs in segs:
            m = (z > zs[0]) & (z <= zs[-1])
            if not np.any(m): continue
            zz = z[m]
            i = np.clip(np.searchsorted(zs, zz) - 1, 0, len(zs) - 2)
            hloc = zs[i + 1] - zs[i]; d = zz - zs[i]
            sl = (Xs[i + 1] - Xs[i]) / hloc
            X[m] = Xs[i] + sl * d
            g[m] = Gs[i] + Xs[i] * d + sl * d * d / 2
        return g, X
    return gX


XL, WL = leggauss(400)


def gl_pieces(bps, f, nsub=8):
    tot = 0.0
    for a, b in zip(bps[:-1], bps[1:]):
        if b <= a: continue
        edges = np.linspace(a, b, nsub + 1)
        for aa, bb in zip(edges[:-1], edges[1:]):
            x = (bb - aa) / 2 * XL + (aa + bb) / 2
            tot += (bb - aa) / 2 * np.sum(WL * f(x))
    return tot


def per_1d(sol, gX, s):
    z0, y1 = sol['z0'], sol['y1']
    bps = [0.0]
    for zb in (z0, y1):
        if s > zb: bps.append(np.arcsin(zb / s))
    bps.append(np.pi / 2)
    def f(t):
        g, X = gX(s * np.sin(t))
        return np.sqrt(g ** 2 + (s * np.cos(t) * X) ** 2)
    return 4 * gl_pieces(sorted(bps), f)


def per_3d(sol, gX, u):
    z0, y1 = sol['z0'], sol['y1']
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    th = np.cross(a, u); th /= np.linalg.norm(th); ta = np.cross(u, th)
    # gamma_3(t) = th3 cos t + ta3 sin t = S sin(t + ph)
    S = np.hypot(th[2], ta[2]); ph = np.arctan2(th[2], ta[2])
    bps = [0.0, 2 * np.pi]
    for zb in (z0, y1):
        if S > zb:
            for base in (np.arcsin(zb / S), np.pi - np.arcsin(zb / S), np.pi + np.arcsin(zb / S), 2 * np.pi - np.arcsin(zb / S)):
                bps.append((base - ph) % (2 * np.pi))
    def f(t):
        gam = np.cos(t)[:, None] * th + np.sin(t)[:, None] * ta
        dgam = -np.sin(t)[:, None] * th + np.cos(t)[:, None] * ta
        z = gam[:, 2]
        g, X = gX(z)
        drho = X * np.sign(z) * dgam[:, 2]
        return np.sqrt(g ** 2 + drho ** 2)
    return gl_pieces(sorted(bps), f, nsub=16)


def report(z0, eta, n1, n2, n3d=40, seed=0):
    sol = solve(z0, eta, n1, n2)
    gX = make_interp(sol)
    gall = np.concatenate([sol['G1'], sol['G2']])
    ss = np.concatenate([np.linspace(0, 1, 201), np.linspace(z0, min(1, z0 + 3 * eta), 101)])
    dev1 = max(abs(per_1d(sol, gX, s) - 2 * np.pi) for s in ss)
    rng = np.random.default_rng(seed)
    dev3 = 0.0
    for _ in range(n3d):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        dev3 = max(dev3, abs(per_3d(sol, gX, u) - 2 * np.pi))
    jump = sol['X2'][0] - sol['X1'][-1]
    print("z0=%.3f eta=%.4g n1=%d n2=%d: min g=%.6f max g=%.12f | X(z0+)=%.5f X(y1-)=%.5f X(y1+)=%.6f (jump %+.4f)"
          " | max_s|per-2pi| (1D, %d s)=%.3e | max|per-2pi| (3D, %d random planes)=%.3e"
          % (z0, eta, n1, n2, gall.min(), gall.max(), sol['X1'][0], sol['X1'][-1], sol['X2'][0], jump,
             len(ss), dev1, n3d, dev3))
    sys.stdout.flush()
    return sol, gX


if __name__ == "__main__":
    print("Convergence study, z0=0.5, eta=0.01:")
    for k in (1, 2, 4):
        sol, gX = report(0.5, 0.01, 25 * k, 500 * k)
    print("Other parameters:")
    report(0.5, 0.001, 50, 2000)
    report(0.5, 4e-4, 40, 2000)
    sol, gX = report(0.3, 0.02, 100, 2000)
    # control: perturb the solution slightly (g -> g with X scaled on phase 2) and show per is no longer constant
    sol, gX = report(0.5, 0.01, 100, 2000)
    sol_bad = dict(sol); sol_bad['X2'] = sol['X2'] * 1.5
    G2 = np.empty_like(sol['G2']); G2[0] = sol['G2'][0]
    h2 = sol['zs2'][1] - sol['zs2'][0]
    for j in range(1, len(G2)): G2[j] = G2[j - 1] + h2 / 2 * (sol_bad['X2'][j - 1] + sol_bad['X2'][j])
    sol_bad['G2'] = G2
    gXb = make_interp(sol_bad)
    print("control (phase-2 slope x1.5): max_s|per-2pi| = %.3e" %
          max(abs(per_1d(sol_bad, gXb, s) - 2 * np.pi) for s in np.linspace(0, 1, 101)))
    # meridian convexity test: u = 1/m(phi), m(phi) = g(sin phi); one-sided derivatives at phi1 = arcsin(y1)
    y1 = sol['y1']; g1 = sol['G1'][-1]
    phi1 = np.arcsin(y1)
    up_minus = -sol['X1'][-1] * np.cos(phi1) / g1 ** 2
    up_plus = -sol['X2'][0] * np.cos(phi1) / g1 ** 2
    print("meridian gauge u=1/m at latitude asin(y1): u'(-)=%.5f > u'(+)=%.5f  => downward jump => NOT convex" %
          (up_minus, up_plus))
    np.savetxt("r5_profile_z0_0.5_eta_0.01.txt",
               np.column_stack([np.concatenate([sol['zs1'], sol['zs2']]),
                                np.concatenate([sol['G1'], sol['G2']]),
                                np.concatenate([sol['X1'], sol['X2']])])[::10],
               header="z  g(z)  g'(z)   (every 10th node; phase-1 nodes then phase-2 nodes; z0=0.5, eta=0.01)", fmt="%.10f")
