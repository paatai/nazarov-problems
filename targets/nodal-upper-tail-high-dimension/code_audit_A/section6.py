# Curated by Paata Ivanisvili
# Hostile audit A: tests of Section 6 (very low peaks on compact manifolds) and of Lemma 3.3.
# (1) formula (6.4) for det DG on the sphere (m = 2, 3) and on the torus (m = 2);
# (2) exact Lagrange functions L_x on the zeros of G, for a random polynomial f and all solutions found;
# (3) Kostlan case: values and gradients of the test functions Q_0, Q_nu, homogeneity, and their norm;
# (4) Lemma 3.3 for an entire function that is not a polynomial, on R^2 and R^3.
import itertools
import math
import numpy as np

rng = np.random.default_rng(6)
gl, gw = np.polynomial.legendre.leggauss(40)
gl, gw = 0.5 * (gl + 1), 0.5 * gw


class Poly:
    """real polynomial in M variables as dict exponent -> coefficient"""

    def __init__(self, d):
        self.d = {k: v for k, v in d.items() if v != 0}

    def __call__(self, x):
        return sum(c * np.prod([xi ** e for xi, e in zip(x, k)], axis=0) for k, c in self.d.items())

    def diff(self, i):
        r = {}
        for k, c in self.d.items():
            if k[i]:
                kk = list(k); kk[i] -= 1
                r[tuple(kk)] = r.get(tuple(kk), 0) + c * k[i]
        return Poly(r)

    def __mul__(self, o):
        r = {}
        for a, c in self.d.items():
            for b, e in o.d.items():
                k = tuple(i + j for i, j in zip(a, b))
                r[k] = r.get(k, 0) + c * e
        return Poly(r)

    def __add__(self, o):
        r = dict(self.d)
        for k, c in o.d.items():
            r[k] = r.get(k, 0) + c
        return Poly(r)

    def scale(self, s):
        return Poly({k: s * c for k, c in self.d.items()})

    def deg(self):
        return max(sum(k) for k in self.d)


def mono(M, i, c=1.0):
    k = [0] * M
    if i is not None:
        k[i] = 1
    return Poly({tuple(k): c})


def random_poly(M, n, homogeneous):
    d = {}
    for k in itertools.product(range(n + 1), repeat=M):
        s = sum(k)
        if s == n or (not homogeneous and s < n):
            w = math.factorial(s) / np.prod([math.factorial(j) for j in k])
            d[k] = rng.normal() * math.sqrt(w)
    return Poly(d)


def jac(polys, x):
    M = len(x)
    return np.array([[p.diff(i)(x) for i in range(M)] for p in polys], float)


def system_sphere(P, ell, rho1, xi, m):
    M = m + 1
    v2 = Poly({}); one = mono(M, None)
    for a in range(1, M):
        v2 = v2 + mono(M, a) * mono(M, a)
    W = (one.scale(4 * rho1 ** 2) + v2.scale(-1)) * (P + one.scale(-ell))
    g = []
    for a in range(1, M):
        g.append(mono(M, 0) * W.diff(a) + (mono(M, a) * W.diff(0)).scale(-1) + mono(M, 0).scale(-xi[a - 1]))
    E = v2 + mono(M, 0) * mono(M, 0) + one.scale(-1)
    return g + [E]


def system_torus(P, ell, rho1, xi, m):
    """variables (x_1..x_m, y_1..y_m)"""
    M = 2 * m
    y2 = Poly({}); one = mono(M, None)
    for a in range(m):
        y2 = y2 + mono(M, m + a) * mono(M, m + a)
    W = (one.scale(4 * rho1 ** 2) + y2.scale(-1)) * (P + one.scale(-ell))
    g = []
    for a in range(m):
        g.append(mono(M, a) * W.diff(m + a) + (mono(M, m + a) * W.diff(a)).scale(-1) + mono(M, a).scale(-xi[a]))
    E = [mono(M, a) * mono(M, a) + mono(M, m + a) * mono(M, m + a) + one.scale(-1) for a in range(m)]
    return g + E


def chart(v, kind):
    v = np.asarray(v)
    if kind == "sphere":
        return np.concatenate([[np.sqrt(1 - (v ** 2).sum())], v])
    return np.concatenate([np.sqrt(1 - v ** 2), v])


def grad_hess(phi, v, h=1e-4):
    m = len(v)
    I = np.eye(m) * h
    g = np.array([(phi(v + I[i]) - phi(v - I[i])) / (2 * h) - (phi(v + 2 * I[i]) - 2 * phi(v + I[i]) + 2 * phi(v - I[i]) - phi(v - 2 * I[i])) / (12 * h) for i in range(m)])
    H = np.zeros((m, m))
    for i in range(m):
        for j in range(m):
            H[i, j] = (phi(v + I[i] + I[j]) - phi(v + I[i] - I[j]) - phi(v - I[i] + I[j]) + phi(v - I[i] - I[j])) / (4 * h * h)
    return g, H


def newton_all(system, kind, m, rho1, starts=400):
    """all solutions v, |v| < 2 rho1, of the polynomial system on the manifold"""
    M = len(system)
    D = [[p.diff(i) for i in range(M)] for p in system]
    sol = []
    for _ in range(starts):
        v = rng.uniform(-1, 1, m) * 2 * rho1
        if (v ** 2).sum() >= 4 * rho1 ** 2:
            continue
        x = chart(v, kind)
        for _ in range(40):
            F = np.array([p(x) for p in system], float)
            J = np.array([[D[a][b](x) for b in range(M)] for a in range(M)], float)
            try:
                s = np.linalg.solve(J, F)
            except np.linalg.LinAlgError:
                break
            nrm = np.linalg.norm(s)
            x = x - s * min(1, 0.1 / max(nrm, 1e-300))
            if nrm < 1e-14:
                break
        if nrm < 1e-10 and np.all(np.isfinite(x)):
            w = x[1:] if kind == "sphere" else x[m:]
            pos = x[0] > 0 if kind == "sphere" else np.all(x[:m] > 0)
            if pos and (w ** 2).sum() < 4 * rho1 ** 2 and all(np.linalg.norm(x - y) > 1e-7 for y in sol):
                sol.append(x)
    return sol, D


def lagrange(D, x, z):
    M = len(x)
    A = np.zeros((M, M))
    for t, w in zip(gl, gw):
        p = x + t * (z - x)
        A += w * np.array([[D[a][b](p) for b in range(M)] for a in range(M)], float)
    Jx = np.array([[D[a][b](x) for b in range(M)] for a in range(M)], float)
    return np.linalg.det(A) / np.linalg.det(Jx)


def part12(kind, m, n, homogeneous, rho1):
    M = m + 1 if kind == "sphere" else 2 * m
    P = random_poly(M, n, homogeneous)
    ell = 0.3
    xi = 1e-3 * rng.normal(size=m)
    sysm = system_sphere(P, ell, rho1, xi, m) if kind == "sphere" else system_torus(P, ell, rho1, xi, m)
    sol, D = newton_all(sysm, kind, m, rho1)
    phi = lambda v: (4 * rho1 ** 2 - (v ** 2).sum()) * (P(chart(v, kind)) - ell)
    e1 = e2 = 0
    for x in sol:
        v = x[1:] if kind == "sphere" else x[m:]
        g, H = grad_hess(phi, v)
        e2 = max(e2, np.abs(g - xi).max())
        Jx = np.array([[D[a][b](x) for b in range(M)] for a in range(M)], float)
        f = 2 * x[0] ** (m + 1) if kind == "sphere" else 2 ** m * np.prod(x[:m] ** 2)
        e1 = max(e1, abs(abs(np.linalg.det(Jx)) / (f * abs(np.linalg.det(H))) - 1))
    e3 = 0
    for x in sol:
        for z in sol:
            L = lagrange(D, x, z)
            e3 = max(e3, abs(L - (1 if z is x else 0)))
    print(f"{kind}, m = {m}, degree {n}, deg G <= {max(p.deg() for p in sysm)} (n + 2 = {n + 2}): {len(sol)} zeros;  (6.4) relative error {e1:.1e}; gradient {e2:.1e}; |L_x(x') - delta| <= {e3:.1e}", flush=True)


def part3(m, n, g):
    """Kostlan: lambda even polynomial of degree 2 g' <= g; points x, x' with lambda(x) = 1, lambda(x') = 0"""
    M = m + 1
    v0, v1 = 0.15 * rng.uniform(-1, 1, m), 0.15 * rng.uniform(-1, 1, m)
    x, x1 = chart(v0, "sphere"), chart(v1, "sphere")
    # an even polynomial vanishing at x1, equal to 1 at x: quadratic form plus constant, times another even factor
    a = rng.normal(size=(M, M)); a = a + a.T
    q = lambda z: z @ a @ z
    lam = lambda z: (q(z) - q(x1)) / (q(x) - q(x1)) * (1 + 0.5 * ((z @ x) ** 2 - 1))
    # homogenisation of lam^2 (degree 8) is done numerically through lam^2(z/|z|)|z|^8 on real points
    twog = 8
    nat = lambda z: lam(z / np.linalg.norm(z)) ** 2 * np.linalg.norm(z) ** twog
    up = lambda v: chart(v, "sphere")
    tau, _ = grad_hess(lambda v: lam(up(v)) ** 2, v0)
    y = lambda z, nu: z[1 + nu] - v0[nu] * (x @ z)
    Q0 = lambda z: (x @ z) ** (n - twog - 1) * nat(z) * (x @ z - sum(tau[k] * y(z, k) for k in range(m)))
    Q = [Q0] + [lambda z, nu=nu: (x @ z) ** (n - twog - 1) * nat(z) * y(z, nu) for nu in range(m)]
    err = 0
    for nu, q_ in enumerate(Q):
        for v, main in ((v0, True), (v1, False)):
            val = q_(up(v))
            gr, _ = grad_hess(lambda s: q_(up(s)), v)
            want_v = 1.0 if (main and nu == 0) else 0.0
            want_g = np.zeros(m)
            if main and nu >= 1:
                want_g[nu - 1] = 1
            err = max(err, abs(val - want_v), np.abs(gr - want_g).max())
        z = rng.normal(size=M)
        err = max(err, abs(q_(1.3 * z) / (1.3 ** n * q_(z)) - 1))
    print(f"Kostlan test functions, m = {m}, n = {n}: largest error of values, gradients and homogeneity {err:.1e}")


def part4(m, rho=1.0, waves=12):
    K = rng.normal(size=(waves, m)) * 2.2
    A, B = rng.normal(size=waves), rng.uniform(0, 2 * np.pi, waves)
    c = rng.normal(size=m) * 0.2
    def jet(x):
        """phi = chi u, u = (sum A cos(K x + B)) exp(c.x + 0.1 sin(x_1)): value, gradient, Hessian (exact)"""
        ph = K @ x + B
        s, g, H = (A * np.cos(ph)).sum(), -(A * np.sin(ph)) @ K, -(K.T * (A * np.cos(ph))) @ K
        e = np.exp(c @ x + 0.1 * np.sin(x[0]))
        ge = c.copy(); ge[0] += 0.1 * np.cos(x[0])
        He = np.outer(ge, ge); He[0, 0] -= 0.1 * np.sin(x[0])
        u, gu, Hu = s * e, e * (g + s * ge), e * (H + np.outer(g, ge) + np.outer(ge, g) + s * He)
        ch, gc, Hc = 4 * rho ** 2 - x @ x, -2 * x, -2 * np.eye(m)
        return ch * u, ch * gu + u * gc, ch * Hu + np.outer(gu, gc) + np.outer(gc, gu) + u * Hc
    xi = 1e-2 * rng.normal(size=m)
    sol = []
    for _ in range(600):
        x = rng.uniform(-2 * rho, 2 * rho, m)
        for _ in range(60):
            _, g, H = jet(x)
            s = np.linalg.solve(H, g - xi)
            nn = np.linalg.norm(s)
            x = x - s * min(1, 0.3 / max(nn, 1e-300))
            if nn < 1e-15:
                break
        if nn < 1e-12 and np.linalg.norm(x) < 2 * rho and all(np.linalg.norm(x - y) > 1e-6 for y in sol):
            sol.append(x)
    e = 0
    for x in sol:
        d = np.linalg.det(jet(x)[2])
        for z in sol:
            A_ = sum(w * jet(x + t * (z - x))[2] for t, w in zip(gl, gw))
            e = max(e, abs(np.linalg.det(A_) / d - (z is x)))
    print(f"Lemma 3.3, R^{m}, entire function that is not a polynomial: {len(sol)} solutions of grad phi = xi, |L_x(x') - delta| <= {e:.1e}", flush=True)


part12("sphere", 2, 7, False, 0.45)
part12("sphere", 2, 9, True, 0.45)
part12("sphere", 3, 4, False, 0.45)
part12("torus", 2, 5, False, 0.45)
part3(2, 24, 8)
part3(3, 17, 8)
part4(2)
part4(3)
