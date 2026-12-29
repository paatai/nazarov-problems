# Curated by Paata Ivanisvili
"""Floating-point tests of the general inequalities of arXiv:2612.41857v1 on special bodies.
They certify nothing; they look for wrong signs, constants and misprints.
 1  Proposition 2.2 on even log-concave laws on the line and on l_p balls; smallest J/A found by minimisation
 2  identity (A.1) for radial targets in R^2, R^3, R^6
 3  Sections 3 and 5 (elementary bounds, (5.3), (5.6)) on bodies of revolution with C_K=I
 4  Lemma 6.1 and (7.4), (7.6), (7.8) by sampling: ball, cube, cross-polytope, products, cylinder
 5  Sections 8-10: position, odd field components, energies, U_0 on bodies of revolution against the bounds of Section 11
 6  Lemmas 10.1 and 10.2 with the actual moments and row integrals, Proposition 9.2 with the actual energies
 7  Theorem 1.2 on bodies of revolution, cube and cross-polytope
usage: tests_special_bodies.py [numbers of the tests]"""
import sys
import numpy as np
from math import *
from scipy.integrate import cumulative_trapezoid, simpson
from scipy.optimize import brentq, minimize
from scipy.special import gammaln, gammainc, ndtr
np.seterr(all="ignore")
GX, GW = np.polynomial.legendre.leggauss(40); hG = .5 * log(2 * pi * e)
def Mn(n): return sqrt(pi) * exp(gammaln((n + 1) / 2) - gammaln(n / 2))
ell = lambda x: x - 1 - log(x)
# ------------------------------------------------------------------ bodies of revolution (axis x_1)
def panels(brk, n, ex):
    """nodes sin(phi), cos(phi) and log weights for the probability ~ cos^ex(phi) dphi on [0,pi/2]"""
    L = 1 / sqrt(n); p = sorted({0., pi / 2} | {min(k * L, pi / 2) for k in (.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 7, 8, 9.5, 11, 13, 15, 17.5, 20, 25, 30, 40, 60)} | {b for b in brk if 0 < b < pi / 2})
    p = np.array([x for i, x in enumerate(p) if i == 0 or x - p[i - 1] > 1e-13]); a, b = p[:-1], p[1:]
    x = ((b - a)[:, None] * GX / 2 + ((a + b) / 2)[:, None]).ravel(); lw = np.log(((b - a)[:, None] * GW / 2).ravel()) + ex * np.log(np.cos(x)); m = lw.max()
    return np.sin(x), np.cos(x), lw - m - log(np.exp(lw - m).sum())
def lint(l, g=1.): m = l.max(); return m + log((np.exp(l - m) * g).sum())
def lrho(k, p, t, c):
    if k == "cylinder": return np.log(np.minimum(p / t, 1 / c))
    if k == "cone": return -np.log(t / p + c)
    if k == "lp": return -np.log(t**p + c**p) / p
    if k == "slab": return np.log(np.minimum(1, p / t))
    if k == "capcone": return np.log(np.minimum(1 / (t * p[0] + c), p[1]))
def kinks(k, p):
    if k == "cylinder": return [p]
    if k == "slab": return [p / sqrt(1 - p * p)]
    if k == "capcone":
        F = lambda h: 1 / (sin(h) * p[0] + cos(h)) - p[1]; g = np.linspace(1e-9, pi / 2, 4000); v = [F(x) for x in g]
        return [tan(brentq(F, g[i], g[i + 1])) for i in range(3999) if v[i] * v[i + 1] < 0]
    return []
FAM = [("cylinder", .2), ("cylinder", 1.), ("cylinder", 5.), ("cone", 1.), ("cone", .1), ("lp", 1.2), ("lp", 1.5), ("lp", 3.), ("lp", 8.), ("slab", .3), ("slab", .1), ("slab", .03), ("capcone", (1., 1.2)), ("capcone", (.3, 1.5))]
def image(k, p, la):
    ks = [atan(la * x) for x in kinks(k, p)]
    def lr(t, c): q = np.hypot(t / la, c); return lrho(k, p, t / la / q, c / q) - np.log(q)
    return ks, lr
def covariance(n, t, c, lw, l): lV = lint(lw + n * l); return n * exp(lint(lw + (n + 2) * l, t * t) - lV), n * exp(lint(lw + (n + 2) * l, c * c / (n - 1)) - lV), lV
def angular(n, k, p):
    """image with Pi_2 f = 0, f ~ rho^(n-1): kinks, log radial function, nodes, measure f dsigma, a(K), entropy"""
    def cond(x): ks, lr = image(k, p, exp(x)); t, c, lw = panels(ks, n, n - 2); l = lw + (n - 1) * lr(t, c); return n * exp(lint(l, t * t) - lint(l)) - 1
    g = np.linspace(-9, 9, 361); v = np.array([cond(x) for x in g]); i = [i for i in range(360) if v[i] * v[i + 1] <= 0][0]
    ks, lr = image(k, p, exp(brentq(cond, g[i], g[i + 1], xtol=1e-15, rtol=1e-14))); t, c, lw = panels(ks, n, n - 2); l = lr(t, c); C1, C2, lV = covariance(n, t, c, lw, l)
    lM = lint(lw + (n - 1) * l); mu = np.exp(lw + (n - 1) * l - lM); return ks, lr, t, c, lw, l, mu, lM, .5 * (log(C1) + (n - 1) * log(C2)) - lV, (mu * ((n - 1) * l - lM)).sum(), C1, C2
def funk(n, ks, lr, lM, cu):
    """mean of f over the equator orthogonal to a direction with axis coordinate sqrt(1-cu^2)"""
    T, C, LW = panels([asin(min(1, sin(k) / cu)) for k in ks if sin(k) < cu], n, n - 3); x = cu * T; return exp(lint(LW + (n - 1) * lr(x, np.sqrt(1 - x * x)) - lM))
def orth(t, w, N):
    P = [np.ones_like(t) / sqrt(w.sum())]
    for k in range(1, N + 1):
        p = t * P[-1]
        for _ in range(2):
            for q in P[k % 2::2]: p = p - (w * p * q).sum() * q
        P.append(p / sqrt((w * p * p).sum()))
    return P
def etas(n, J):
    h = {0: 1.}
    for j in range(0, J, 2): h[j + 2] = -(j + 1) / (n + j - 1) * h[j]
    return h
def field(n, k, p, J=12):
    ks, lr, t, c, lw, l, mu, lM, a, ent, C1, C2 = angular(n, k, p); w = np.exp(lw); h = etas(n, J)
    tz, cz, lz = panels([pi / 2 - x for x in ks], n, n - 2); z = np.array([funk(n, ks, lr, lM, x) for x in cz]); wz = np.exp(lz); mean = (wz * z).sum(); z /= mean; D1, D2, lZ = covariance(n, tz, cz, lz, np.log(z))
    P, Qq = orth(t, w, J), orth(t, w * c * c / (n - 1), J); lam = lambda i: i * (n + i - 2)
    e1 = {j: n * (j * h[j - 1]) ** 2 * ((mu * t * P[j]).sum()) ** 2 for j in range(3, J, 2)}; e2 = {j: n * (j * h[j - 1]) ** 2 * ((mu * c * c / (n - 1) * Qq[j - 1]).sum()) ** 2 for j in range(3, J, 2)}
    d, en = {}, {}
    for nm, js in ((3, [3]), (5, [5]), (7, range(7, J, 2))): x, y = sum(e1[j] for j in js), sum(e2[j] for j in js); d[nm], en[nm] = max(x, y), x + (n - 1) * y
    z2 = {j: (h[j] * (mu * P[j]).sum()) ** 2 for j in range(2, J, 2)}; tr = C1 + (n - 1) * C2; ls = l + .5 * log(n / tr)
    return dict(a=a, b=.5 * (log(D1) + (n - 1) * log(D2)) - lZ, lZ=lZ, s1=sqrt(max(D1, D2)), zmax=z.max(), mean=mean, ent=ent, d=d, en=en, U0=n / 2 * (wz * (z - 1) ** 2 * (z * z + 2 * z + 3)).sum(), S=max(C1, C2) * n / tr,
                bs=sqrt(n / (n + 2)) * n / (n - 1) * exp(lint(lw + (n - 1) * ls) - lint(lw + n * ls)), split=sum(en.values()) / sum(n * (1 + lam(i)) * z2[i] for i in range(4, J - 1, 2)), pars=(wz * (z - 1) ** 2).sum() / sum(z2[i] for i in range(4, J, 2)))
# ------------------------------------------------------------------ the tests
def test1():
    X = np.linspace(0, 5, 24001); nodes = np.concatenate([np.linspace(0, 1.6, 8), np.linspace(1.8, 5, 6)])
    def JA(q):
        u = np.clip(np.interp(X, nodes, q), -14, 14); vpp = np.exp(u); dx = X[1]; vp = np.concatenate([[0], np.cumsum((vpp[1:] + vpp[:-1]) / 2) * dx]); v = np.concatenate([[0], np.cumsum((vp[1:] + vp[:-1]) / 2) * dx])
        f = np.exp(-v); w = np.full_like(X, 2 * dx); w[0] = w[-1] = dx; Z = (w * f).sum(); f /= Z; H = (w * f * (v + log(Z))).sum(); return hG + .5 * log((w * f * X * X).sum()) - H, 2 * hG - 2 * H - (w * f * u).sum()
    def obj(q): A, J = JA(q); return J / A if A > 1e-3 else 50 + 1 / max(A, 1e-9)
    rng = np.random.default_rng(0); best = min((minimize(obj, rng.normal(0, 2, 14) + np.linspace(-1, rng.uniform(0, 6), 14), method="L-BFGS-B", bounds=[(-10, 10)] * 14, options=dict(maxiter=100)) for _ in range(4)), key=lambda r: r.fun)
    print(f"1a line: smallest J/A found by minimisation {best.fun:.4f} (claim >= 5)")
    mA = mV = 0; mJ = 99
    for p in (1.05, 1.2, 1.5, 1.8, 2.2, 3, 4, 6, 10, 20):
        for ep in (.02, .2):
            x = np.linspace(-(12 if p < 1.5 else 7 if p < 3 else 4 if p < 6 else 2.2), (12 if p < 1.5 else 7 if p < 3 else 4 if p < 6 else 2.2), 200001); y = x * x + 1e-4; v = y ** (p / 2) + ep * x * x / 2; vpp = p * y ** (p / 2 - 1) + p * (p - 2) * x * x * y ** (p / 2 - 2) + ep
            f = np.exp(-(v - v.min())); f /= simpson(f, x=x); H = -simpson(f * np.log(np.maximum(f, 1e-300)), x=x); A = hG + .5 * log(simpson(f * x * x, x=x)) - H; J = 2 * hG - 2 * H - simpson(f * np.log(vpp), x=x)
            z = np.linspace(-7, 7, 20001); ph = np.exp(-z * z / 2) / sqrt(2 * pi); F = cumulative_trapezoid(f, x, initial=0); tau = ph / np.interp(np.interp(ndtr(z), F / F[-1], x), x, f); tau /= simpson(tau * ph, x=z)
            mA, mJ, mV = max(mA, A), min(mJ, J / A), max(mV, simpson((tau - 1) ** 2 * ph, x=z) / simpson((tau - 1 - np.log(tau)) * ph, x=z))
    print(f"1b |x|^p potentials: A <= {mA:.4f} (claim .18933), J/A >= {mJ:.2f} (5), E(tau-1)^2/E l(tau) <= {mV:.3f} (3.2)")
    rng = np.random.default_rng(1); r = []
    for d in (2, 3, 5, 10, 30):
        for p in (1.2, 1.5, 1.8, 2.3, 3, 5, 10):
            g = rng.gamma(1 / p, 1, (60000, d)) ** (1 / p); g /= (g**p).sum(1)[:, None] ** (1 / p); lV = d * (log(2) + gammaln(1 + 1 / p)) - gammaln(1 + d / p) - d / 2 * log(pi) + gammaln(d / 2 + 1)
            a = d / 2 * log(d * exp(gammaln(3 / p) + gammaln(d / p) - gammaln(1 / p) - gammaln((d + 2) / p))) - lV; D = (p - 1) * g ** (p - 2); G = g ** (p - 1); r.append(((-2 * lV - (np.log(D).sum(1) + np.log(1 + (2 - p) * (G * G / D).sum(1))).mean()) / a, a / d))
    print(f"1c l_p balls, d=2..30: J/a >= {min(r)[0]:.2f} (5), a/d <= {max(x[1] for x in r):.4f} (.18934)")
def test2():
    mx = 0
    for d in (2, 3, 6):
        for v, dv, ddv in ((lambda s: s * s / 2 + s**4 / 8, lambda s: s + s**3 / 2, lambda s: 1 + 1.5 * s * s), (lambda s: s * s / 20 + s**6 / 6, lambda s: s / 10 + s**5, lambda s: .1 + 5 * s**4)):
            for G, dG in ((lambda x: x * x, lambda x: 2 * x), (lambda x: x / (1 + x), lambda x: 1 / (1 + x) ** 2)):
                s = np.linspace(1e-9, 9, 600001); w = s ** (d - 1) * np.exp(-v(s)); F = cumulative_trapezoid(w, s, initial=0); r = np.linspace(.004, 7.2, 40001); h = np.interp(gammainc(d / 2, r * r / 2), F / F[-1], s)
                gr = r ** (d - 1) * np.exp(-r * r / 2) / (2 ** (d / 2 - 1) * gamma(d / 2)); h1 = gr / (h ** (d - 1) * np.exp(-v(h)) / F[-1]); h2 = h1 * ((d - 1) / r - r - ((d - 1) / h - dv(h)) * h1); x = h / r; Ct = (h1 - x) / r; dd = (G(h1) - G(x)) / (h1 - x)
                I = lambda f: simpson(f * gr, x=r); L = I(G(h1) * (1 - h1**2 * ddv(h)) + (d - 1) * G(x) * (1 - x * x * dv(h) / h)); R = I(h2**2 * (G(h1) / h1**2 + dG(h1) / h1) + (d - 1) * Ct**2 * (G(h1) / x**2 + 2 * dd / x + 2 * G(x) / (h1 * x) + dG(x) / h1)); mx = max(mx, abs(L / R - 1))
    print(f"2  identity (A.1), radial targets: largest relative difference of the two sides {mx:.1e}")
def test3():
    o = dict(s=0, hs=0, Zlow=9, Zhigh=0, V=0, tr=-9, bZ=0, cen=0, sgn=-9)
    for n in (3, 4, 5, 8, 12, 22, 23, 46, 57):
        M = Mn(n); u = M * sqrt(2 / (n + 1)); Bn = (u**n * (u * u - 1) - 2 * (u - 1)) / (u**n - 1 - n * (u - 1)); Rn = sqrt(3) / 2 * M * (n + 1) / (n * sqrt(n + 2)); cm = 1 / ((n + 1) * (n + 3)); cp = 3 * cm / (n + 5)
        for k, p in FAM:
            la = 1.
            for _ in range(80):
                ks, lr0 = image(k, p, la); t, c, lw = panels(ks, n, n - 2); C1, C2, _v = covariance(n, t, c, lw, lr0(t, c))
                if abs(C1 / C2 - 1) < 1e-13: break
                la *= sqrt(C2 / C1)
            lr = lambda T, C: lr0(T, C) - .5 * log(C2); l = lr(t, c); w = np.exp(lw); a = -lint(lw + n * l); tz, cz, lz = panels([pi / 2 - x for x in ks], n, n - 2); s = exp(a) * np.array([funk(n, ks, lr, 0., x) for x in cz]); wz = np.exp(lz)
            ph = np.linspace(0, pi / 2, 2001); rr = np.exp(lr(np.sin(ph), np.maximum(np.cos(ph), 1e-300))); hK = (tz[:, None] * (rr * np.sin(ph))[None] + cz[:, None] * (rr * np.cos(ph))[None]).max(1); E1, E2, lZ = covariance(n, tz, cz, lz, np.log(s)); b = .5 * (log(E1) + (n - 1) * log(E2)) - lZ
            o["s"] = max(o["s"], s.max() / u); o["hs"] = max(o["hs"], (hK * s).max() / M); o["Zlow"] = min(o["Zlow"], exp(lZ)); o["V"] = max(o["V"], (wz * hK ** (-float(n))).sum() * exp(-a)); o["tr"] = max(o["tr"], (E1 + (n - 1) * E2) / n - 1 - Bn * (1 - exp(-lZ)))
            if lZ > 1e-9: o["Zhigh"] = max(o["Zhigh"], lZ / a); o["bZ"] = max(o["bZ"], b / ((n * Bn / 2 - 1) * lZ))
            r = np.exp(l); A = (w * r**n).sum(); T2, _c, LW2 = panels([], n - 1, n - 3); W2 = np.exp(LW2); ix = np.linspace(0, len(t) - 1, 40).astype(int)
            h = np.array([M * .5 * sum(((w * r ** (n + 1))[:, None] * W2[None] * np.abs(t[i] * t[:, None] + sg * c[i] * c[:, None] * T2[None])).sum() for sg in (1, -1)) for i in ix]) / A; kk = (r[ix] / h).max() * 1.0005; o["cen"] = max(o["cen"], h.max() / Rn)
            for L in (.5, 1.04, 1.5): o["sgn"] = max(o["sgn"], (w * r**n * (r**3 / kk - r - r ** (n + 2) / (4 * A * L) * (cm * (r - L) ** 2 + cp * (r + L) ** 2))).sum() / A)
    print("3  n=3..57:", f"s/u_n <= {o['s']:.5f}, h_K s/M <= {o['hs']:.5f}, h_(Gamma T)/R_n <= {o['cen']:.5f}, Z >= {o['Zlow']:.6f}, log Z/a <= {o['Zhigh']:.3f}, V e^-a <= {o['V']:.6f}, (5.3) trace excess {o['tr']:.1e} <= 0, b/((nB/2-1)log Z) <= {o['bZ']:.3f}, (5.6) {o['sgn']:.1e} <= 0")
def sample(rng, k, n, N):
    if k == "ball": g = rng.normal(size=(N, n)); return g / np.linalg.norm(g, axis=1)[:, None] * rng.random((N, 1)) ** (1 / n) * sqrt(n + 2)
    if k == "cube": return rng.uniform(-sqrt(3), sqrt(3), (N, n))
    if k == "cross": g = rng.exponential(size=(N, n)); return g * rng.choice([-1, 1], (N, n)) / g.sum(1)[:, None] * rng.random((N, 1)) ** (1 / n) * sqrt((n + 1) * (n + 2) / 2)
    if k == "cylinder": return np.hstack([rng.uniform(-sqrt(3), sqrt(3), (N, 1)), sample(rng, "ball", n - 1, N)])
    x, y = k.split("*"); return np.hstack([sample(rng, x, n // 2, N), sample(rng, y, n - n // 2, N)])
def test4():
    rng = np.random.default_rng(3); H = lambda q: -q * log(q) - (1 - q) * log(1 - q); mx = [0, 0, 0]; cnt = 0; r6 = 0
    for n in (23, 40, 57):
        L0, D0, rho = 8 * (n + 1) / ((n + 2) * (n + 3)), (4 * n + 2) / ((n + 2) * (n + 3)), (n + 2) ** 2 / (n * (n + 4)); C = 1 - (rho * (1 + D0) - 1) / (rho * L0); z = np.linspace(0, 1, 2001)
        pj = lambda j: (1 - z) ** (j + 1) / (j + 1) + sum(factorial(j) / factorial(j - i) * n**i / prod(n + l for l in range(1, i + 1)) * (1 - z) ** (j - i) * z ** (i + 1) for i in range(j + 1)); p1, p2, p4 = pj(1), pj(2), pj(4)
        for k in ("ball", "cube", "cross", "ball*ball", "cylinder", "cross*cube"):
            Y = sample(rng, k, n, 60000); lb, U = np.linalg.eigh(Y.T @ Y / len(Y)); W = Y @ (U / np.sqrt(lb)) @ U.T; th = Y / np.linalg.norm(Y, axis=1)[:, None]
            for v in [np.eye(n)[0], np.eye(n)[-1], np.ones(n) / sqrt(n)] + [x / np.linalg.norm(x) for x in rng.normal(size=(4, n))]: x = np.abs(Y @ v); x /= sqrt((x * x).mean()); r6 = max(r6, (x**4).mean() / np.interp(np.interp(-x.mean(), -p1 / np.sqrt(p2), z), z, p4 / p2**2))
            for m_ in (1, 2, n // 4, n // 2, n - 1, n):
                ft = (th[:, :m_] ** 2).sum(1) if m_ < n else np.abs(th).max(1)
                for sg in (1, -1):
                    for qq in (.5, .7, .85, .95, .99):
                        om = (sg * ft <= np.quantile(sg * ft, qq)).astype(float); q = om.mean(); x = np.clip(np.linalg.eigvalsh((om[:, None] * W).T @ W / len(W)), 1e-12, 1 - 1e-12); m = x.mean(); cnt += 1; K = q * np.log(q / x) + (1 - q) * np.log((1 - q) / (1 - x))
                        mx[0] = max(mx[0], np.maximum(K - .37868, 0).mean() / (2 * H(q) / n)); mx[1] = max(mx[1], ((x - m) ** 2).mean() / (L0 * (q * (1 - q) - (m - q) ** 2 / D0))); et = []
                        for t in np.linspace(-log(q) * 1.001, 3 - log(q), 300):
                            f = t - 1 + exp(-t)
                            if f < (1 - q) * t and (t - 2 + (t + 2) * exp(-t)) / f <= 1 + q * log(q) / (1 - q): et.append((1 - q) ** 2 * ((t * t - 2 * f) / f**2 - 1))
                        if et: mx[2] = max([mx[2]] + [(np.maximum(q + C * u - x, 0) ** 2).mean() / (rho * L0 * min(et) + C * u * u) for u in (0, .09, .17, .3)])
    print(f"4  {cnt} groups: left/right of (7.4) <= {mx[0]:.3f}, (7.6) <= {mx[1]:.3f}, (7.8) <= {mx[2]:.3f}; Lemma 6.1: fourth moment/bound <= {r6:.3f} (sampling error 1%)")
def test5():
    from check_harmonic import run
    bad = cnt = 0; idm = 0
    for n in (47, 52, 53, 57, 98, 99, 200, 474):
        B = {k: float(v) for k, v in run(n).items() if not isinstance(v, (int,)) and k not in ("r",)}; mx = {}
        for k, p in FAM:
            o = field(n, k, p)
            if o["a"] < 1e-6: continue
            cnt += 1; a = o["a"]; assert a <= B["astar"] and abs(o["mean"] - 1) < 1e-7; idm = max(idm, abs(o["split"] - 1) if n > 90 else 0)
            q = dict(d3=o["d"][3] / B["d3"], d5=o["d"][5] / B["d5"], d7=o["d"][7] / B["d7"], e3=o["en"][3] / a / B["e3"], e5=o["en"][5] / a / B["e5"], e7=o["en"][7] / a / B["e7"], U0=o["U0"] / a / B["U0"], ratio=o["b"] / a / B["ratio"], z=o["zmax"] / B["zp"], S=o["S"] / B["al"], b_star=o["bs"] / B["bp"], entropy=o["ent"] / a)
            bad += max(q.values()) > 1; mx = {x: max(mx.get(x, 0), v) for x, v in q.items()}
        print(f"5  n={n}: largest actual/bound", {x: float("%.3g" % v) for x, v in mx.items()}, flush=True)
    print(f"5  {cnt} bodies, {bad} violations; (preview)/(10.3): total field energy, two ways, relative difference <= {idm:.1e}")
def test6():
    r9 = 0; c9 = 0
    for n in (3, 4, 5, 7, 10, 20, 47):
        for k, p in FAM + [("cylinder", 30.), ("cone", 20.), ("lp", 1.05)]:
            o = field(n, k, p, 20)
            if o["a"] < 1e-5: continue
            for la in (0., .1, .2, .3, .4, .5, .6, .64):
                c = {j: .8 / (j * (1 - la) - 1.6 * la) for j in (3, 5, 7)}; ds = sum(c[j] * o["d"][j] for j in c); r = max(1, o["s1"]); F = r * r - ell(r) / ds
                if ds < 1 / 8: x = 2 / (1 + sqrt(1 - 8 * ds)); F = max(F, x * x - ell(x) / ds) if x <= r else F
                r9 = max(r9, (o["lZ"] + la * o["b"]) / (o["U0"] + max(F, 1) * sum(c[j] * o["en"][j] for j in c))); c9 += 1
    print(f"6a Proposition 9.2 at t=1, actual energies, {c9} tests: left/right <= {r9:.3f}")
    rh = rt = 0; ch = 0; x = (GX + 1) / 2; cuts = (0, .05, .2, .5, 1); xs = np.concatenate([a + (b - a) * x for a, b in zip(cuts, cuts[1:])]); ws = np.concatenate([GW / 2 * (b - a) for a, b in zip(cuts, cuts[1:])])
    for n in (5, 6, 8, 12, 20, 47):
        for k, p in (("cylinder", 1.), ("cone", 1.), ("lp", 1.5), ("lp", 3.), ("slab", .3), ("capcone", (1., 1.2))):
            ks, lr, t, c, lw, l, mu, lM, a, ent, _1, _2 = angular(n, k, p)
            if ent < 1e-5: continue
            w = np.exp(lw); h = etas(n, 26); P = orth(t, w, 24); z2 = {j: (h[j] * (mu * P[j]).sum()) ** 2 for j in range(2, 24, 2)}; lam = lambda j: j * (n + j - 2); N = lambda j: prod(1 + 2 * i / n for i in range(j)); A = {0: 1., 1: 1.}; f = lambda T, C: np.exp((n - 1) * lr(T, C) - lM)
            for i in range(2, 6): A[i] = factorial(i) / N(i) * max((mu * c ** (2 * m) * orth(t, w * c ** (2 * m), i - m)[i - m] ** 2).sum() for m in range(i + 1))
            for j in (4, 6):
                D = sum(comb(j - 1, i) * factorial(j - 1) / factorial(i) * A[i] * xs ** (i + 1 - j + (2 * i * (i - 1) - j * (j - 2)) / n) * ((1 - xs ** (1 + 4 * i / n)) / (1 + 4 * i / n)) ** (j - 1 - i) for i in range(j)); Cj = lam(j) ** 2 * h[j] ** 2 * n ** (j - 2) / factorial(j) * N(j)
                rh = max(rh, lam(j) ** 2 * z2[j] / (ent * 2 * Cj / (n ** (j - 2) * (1 + (j - 2) / n) ** 2 * (ws / D).sum()))); ch += 1
            S, CS, LS = panels([], n, n - 2); T, CT, LT = panels([], n - 1, n - 3)
            for kk in (4, 6, 8):
                row = 0
                for be in np.linspace(0, pi / 2, 9):
                    th = [np.minimum(np.abs(S[:, None] * cos(be) + sg * CS[:, None] * sin(be) * T[None]), 1) for sg in (1, -1)]; row = max(row, sum(.5 * (np.exp(LS)[:, None] * np.exp(LT)[None] * f(y, np.sqrt(np.maximum(1 - y * y, 0))) * (S**kk / CS**3)[:, None]).sum() for y in th))
                Dk = (n - 4) * kk * comb(kk, kk // 2) / 2**kk; tail = sum(n * (1 + lam(j)) * z2[j] for j in range(kk, 24, 2))
                for TT in (1., 8., 150., exp(15)): mm = (1 + TT) * log(1 + TT) - TT; u = mm / TT**2; pp = 2 * mm / TT**3 - log(1 + TT) / TT**2; rt = max(rt, tail / (ent * (pp * n * Dk * row + (u - (1 + TT) * pp) * n * (1 + lam(kk)) * h[kk] ** 2) / u**2))
    print(f"6b Lemma 10.1 with actual moments, {ch} tests: W_j/(Ent R_j) <= {rh:.3f};  6c Lemma 10.2 with actual row integrals: left/right <= {rt:.3f}")
def test7():
    for n in (475, 1000, 4000):
        r = [field(n, k, p) for k, p in FAM]; r = [o for o in r if o["a"] > 1e-6]; s = n / 475
        print(f"7a revolution, n={n}: b/a <= {max(o['b'] / o['a'] for o in r):.2e} (bound {.7 / s:.4f}); z <= {max(o['zmax'] for o in r):.3f} (2.37); d_3 <= {max(o['d'][3] for o in r):.1e} ({.0103 * s ** (-5 / 3):.1e}); d_5+ <= {max(o['d'][5] + o['d'][7] for o in r):.1e} ({.0455 * s ** -1.5:.1e})")
    rng = np.random.default_rng(7); lk = lambda n: n / 2 * log(pi) - gammaln(n / 2 + 1)
    for n in (47, 98, 475, 1000):
        for k in ("cube", "cross-polytope"):
            u = rng.normal(size=(1000 if n < 100 else 300, n)); u /= np.linalg.norm(u, axis=1)[:, None]; T = np.linspace(0, 24, 193) if k == "cube" else np.linspace(0, 8, 161); w = np.ones(len(T)); w[1:-1:2] = 4; w[2:-1:2] = 2
            z = sum(wi * (np.prod(np.sinc(u * t / 2 / pi), axis=1) if k == "cube" else np.exp(-np.log1p((u * t) ** 2).sum(1))) for wi, t in zip(w, T)); lz = np.log(z / z.mean()); L = lambda q: log(np.mean(np.exp(q * lz))); b = n / 2 * (L(n + 2) - L(n)) - L(n)
            a = lk(n) - n / 2 * log(12 / (n + 2)) if k == "cube" else -n / 2 * log((n + 1) / 2) - (n * log(2) - gammaln(n + 1) - lk(n)); print(f"7b {k}, n={n}: a={a:.2f}, b/a={b / a:.1e}" + (f" (bound {.7 * 475 / n:.3f})" if n >= 475 else ""), flush=True)
if __name__ == "__main__":
    for i in [int(x) for x in sys.argv[1:]] or range(1, 8): globals()[f"test{i}"]()
