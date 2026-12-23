"""Curated by Paata Ivanisvili
Paper audit 2, check 1: Lemma 2.1(c),(d), Lemma 2.2, formula (2.5) and the identities of Section 8, for explicit functions.
Own code; automatic second derivatives by sympy, no finite differences except for the Jacobian of the Gauss map."""
import numpy as np, sympy as sp
rng = np.random.default_rng(11)

def odd_poly(X, deg, rng):
    """random odd polynomial, extended to a homogeneous function of degree 0"""
    r = sp.sqrt(sum(x * x for x in X)); Y = [x / r for x in X]; out = 0
    for _ in range(6):
        e = rng.integers(0, 3, size=len(X))
        if e.sum() % 2 == 0: e[0] += 1
        out += sp.Rational(int(rng.integers(-9, 10)), 100) * sp.prod([y ** int(k) for y, k in zip(Y, e)])
    return out

def tangent_basis(t):
    q, _ = np.linalg.qr(np.c_[t, rng.normal(size=(len(t), len(t) - 1))]); return q[:, 1:]

for d, p in [(3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 2), (5, 4)]:
    n = d - 1; X = sp.symbols('x0:%d' % d, real=True); phi = odd_poly(X, 3, rng)
    f = sp.log(1 + phi) / p; ft = sp.log(1 - phi) / p                           # rho_K^p = 1+phi, rho_L^p = 1-phi
    grad = [sp.lambdify(X, [sp.diff(g, x) for x in X]) for g in (f, ft)]
    hess = [sp.lambdify(X, [[sp.diff(g, x, y) for x in X] for y in X]) for g in (f, ft)]
    val = [sp.lambdify(X, g) for g in (f, ft)]
    err = np.zeros(4)
    for _ in range(20):
        t = rng.normal(size=d); t /= np.linalg.norm(t); E = tangent_basis(t)
        v = [E.T @ np.array(g(*t)) for g in grad]; H = [E.T @ np.array(h(*t)) @ E for h in hess]      # degree-0 extension: tangential part of the Hessian is the covariant one
        B = [np.eye(n) + np.outer(w, w) - h for w, h in zip(v, H)]
        a, b = np.exp(p * val[0](*t)), np.exp(p * val[1](*t)); kap = a / b; x = v[0] @ v[0]
        err[0] = max(err[0], abs(v[1] + kap * v[0]).max(), abs(a * B[0] / 2 + b * B[1] / 2 - np.eye(n) - (1 + p) * kap * np.outer(v[0], v[0])).max())
        # Gauss map and its Jacobian by central differences; s_K(N) = g/J
        def N(y): y = y / np.linalg.norm(y); w = np.array(grad[0](*y)); return (y - w) / np.sqrt(1 + w @ w)
        h = 1e-5; nu = N(t); F = tangent_basis(nu)
        J = abs(np.linalg.det(np.array([F.T @ (N(t + h * e) - N(t - h * e)) / (2 * h) for e in E.T]))); rho = np.exp(val[0](*t)); g = rho ** n * np.sqrt(1 + x)
        s = rho ** n * (1 + x) ** ((n + 2) / 2) / np.linalg.det(B[0])
        err[1] = max(err[1], abs(g / J - s) / s)
        # the normal is orthogonal to the surface, and h_K(N) = rho/sqrt(1+x)
        curve = [(np.exp(val[0](*(t + h * e))) * (t + h * e) / np.linalg.norm(t + h * e) - np.exp(val[0](*(t - h * e))) * (t - h * e) / np.linalg.norm(t - h * e)) / (2 * h) for e in E.T]
        err[2] = max(err[2], max(abs(c @ nu) for c in curve), abs(rho * t @ nu - rho / np.sqrt(1 + x)))
        # area element
        G = np.array(curve); err[3] = max(err[3], abs(np.sqrt(np.linalg.det(G @ G.T)) - g))
    print("d=%d p=%d  Lemma 2.2: %.1e   (2.7): %.1e   normal, h(N): %.1e   area element: %.1e" % (d, p, *err))

# Section 8: identity (8.1) and Bochner's formula, d = 3 and 4, for C^infinity functions that are odd, even or neither
def sphere_rule(d, m=40):
    x, w = np.polynomial.legendre.leggauss(m)
    if d == 3:
        ph = 2 * np.pi * np.arange(2 * m) / (2 * m); P = np.array([[np.sqrt(1 - z * z) * np.cos(q), np.sqrt(1 - z * z) * np.sin(q), z] for z in x for q in ph]); W = np.repeat(w, 2 * m) * np.pi / m; return P, W
    a = (x + 1) * np.pi / 2; P2, W2 = sphere_rule(3, m // 2); P = np.concatenate([np.c_[np.full(len(P2), np.cos(t)), np.sin(t) * P2] for t in a]); W = np.concatenate([np.pi / 2 * wi * np.sin(t) ** 2 * W2 for t, wi in zip(a, w)]); return P, W
for d in (3, 4):
    X = sp.symbols('x0:%d' % d, real=True); r = sp.sqrt(sum(x * x for x in X)); ph0 = odd_poly(X, 3, rng) + (X[0] ** 2 - X[1] * X[2]) / r ** 2 / 5
    g = sp.Matrix([sp.diff(ph0, x) for x in X]) * r; H = sp.hessian(ph0, X) * r ** 2                       # degree 0; on the sphere: gradient and Hessian of the extension
    LX = sum(sp.diff(ph0, x, 2) for x in X) * r ** 2                                                        # Laplacian of a degree-0 function = Laplace-Beltrami on the sphere
    dX = sp.Matrix([sp.diff(LX, x) for x in X]) * r
    fn = [sp.lambdify(X, e, 'numpy') for e in (list(g), LX, list(dX), [list(H.row(i)) for i in range(d)])]
    def Y(P):
        out = np.zeros(len(P)); tr = np.zeros(len(P))
        for i, t in enumerate(P):
            gg = np.array(fn[0](*t), float); lx = float(fn[1](*t)); dx = np.array(fn[2](*t), float); hh = np.array(fn[3](*t), float); Pt = np.eye(d) - np.outer(t, t); ht = Pt @ hh @ Pt
            tr[i] = gg @ gg; out[i] = 2 * gg @ dx + lx ** 2 + np.sum(ht ** 2) + (d - 1) * tr[i]
        return out, tr
    P, W = sphere_rule(d, 36 if d == 3 else 24); y, tr = Y(P); u = rng.normal(size=d); u /= np.linalg.norm(u)
    E = tangent_basis(u)
    if d == 3: q = 2 * np.pi * np.arange(400) / 400; C = np.c_[np.cos(q), np.sin(q)] @ E.T; WC = np.full(400, 2 * np.pi / 400)
    else: P2, WC = sphere_rule(3, 24); C = P2 @ E.T
    lhs = sum(wc * (np.array(fn[0](*t), float) @ u) ** 2 for t, wc in zip(C, WC)); rhs = .5 * np.sum(W * abs(P @ u) * y)
    print("d=%d  (8.1) with T = grad phi x grad phi: left %.6f  right %.6f (kink of |<u,.>| limits the quadrature);  mean of Y - mean of |grad phi|^2 = %.1e" % (d, lhs, rhs, np.sum(W * (y - tr)) / np.sum(W)))
