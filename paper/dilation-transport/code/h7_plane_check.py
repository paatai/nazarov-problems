"""Numerical illustration of Section 9 of main.tex (dimension at least two).  Evidence only: no proof uses it.

Part 1  Lemma 9.1: the integral of g over one period (1/192) and the inequality (a), written as int g <= 9*tau.
Part 2  Section 9.3: the Knothe map for eta = 1/N; distance to the model map (claimed: at most 5*eta for T itself);
        hypothesis (a) of Proposition 8.10 (sign of the Jacobian).
Part 3  Section 9.4: the potential Phi on the disc and on the square: gradient, determinant, jumps (monotonicity of
        the gradient), image, and the distance to the model map (claimed: at most 6*eta before the factor 1-varsigma).
Part 4  Condition (9.1) for an explicit striped set B_0 (Lemma 9.2) and the actual Knothe and Brenier maps.
Run: python3 h7_plane_check.py   (numpy; one core, a few minutes)."""
import numpy as np

rng = np.random.default_rng(1)

def V(X):
    r = np.mod(X + .25, 1.0)
    return np.where(r < .5, 1 + (r - .25) / 2, 1.25 - (r - .25) / 2)

def IV(X):
    """int_0^X (1-V)"""
    x = np.mod(X + .25, 1.0) - .25
    return np.where(x < .25, -x**2 / 4, x**2 / 4 - x / 4 + 1 / 32)

def a(X):
    return np.clip(.25 - np.abs(np.mod(X, 1.0) - .5), 0, None)

def lam(xi, z):
    """the solution l of z = (1-l) V(xi-l), 0 <= l <= 1 (bisection)"""
    lo, hi = np.zeros_like(xi), np.ones_like(xi)
    for _ in range(48):
        m = (lo + hi) / 2
        up = (1 - m) * V(xi - m) > z
        lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return (lo + hi) / 2

def g(xi, z):
    l = lam(xi, z)
    return a(xi - l) * (2 * l - 1)

def T0(x):
    return np.stack((x[:, 0] + 1, x[:, 1] - np.sign(x[:, 1]) * V(x[:, 0])), 1)

print("Part 1.")
n = 800
u = (np.arange(n) + .5) / n
XI, TT = np.meshgrid(u, u, indexing='ij')
print("  |int_0^X (1-V)| <= %.6f (claimed 1/32 = %.6f)" % (np.abs(IV(np.linspace(-1, 1, 20001))).max(), 1 / 32))
print("  int of g over one period: %.7f (claimed 1/192 = %.7f)" % ((g(XI, TT * V(XI)) * V(XI)).mean(), 1 / 192))
m = 3000
t = (np.arange(m) + .5) / m
worst = -9.
for _ in range(1500):
    X, s = rng.random(), rng.choice([0, 1e-6, 1e-3, .05, .3, 1, 2]) * rng.random()
    z = V(X) + s - t * V(X)
    H = z < V(X + t)
    I = np.cumsum(np.where(H, g(X + t, np.minimum(z, V(X + t))), 0)) / m
    worst = max(worst, (I - 9 * np.cumsum(~H) / m).max())
print("  max of int_0^t 1_H g(p_x) - 9 tau(t): %.1e (claimed <= 0; discretization error about 1e-05)" % worst)

print("Part 2.")
def knothe(N):
    eta = 1 / N
    w = 1 / (N**3 + 4 * (1 - eta) / eta)
    b = 2 * (1 - eta) / eta * w
    def h(v):
        return np.where(v <= b, eta * v / b, np.where(v <= 1 - b, eta * V((v - b) / w), eta * (v - 1 + 2 * b) / b))
    def D(v):
        left = eta * (v - v**2 / (2 * b))
        mid = eta * b / 2 + eta * w * IV((v - b) / w)
        q = v - 1 + b
        right = eta * b / 2 - eta * q**2 / (2 * b)
        return np.where(v <= b, left, np.where(v <= 1 - b, mid, right)) / (1 - eta)
    return eta, w, b, h, D
for N in (8, 40):
    eta, w, b, h, D = knothe(N)
    v = np.concatenate((rng.random(300000), b * rng.random(20000), 1 - b * rng.random(20000)))
    fine = np.linspace(0, 1, 4000001)
    err = np.abs(np.interp(v, fine, np.concatenate(([0], np.cumsum((eta - h((fine[1:] + fine[:-1]) / 2)) / 4000000)))) / (1 - eta) - D(v)).max()
    x1 = b + (1 - 2 * b) * rng.random(200000)
    X = (x1 - b) / w
    Z = V(X) + 2 * rng.random(200000) * rng.choice([0, 1e-3, 1], 200000)
    TX = np.stack((X + D(x1) / w, (Z - V(X)) / (1 - eta * V(X))), 1)
    dist = np.hypot(*(TX - T0(np.stack((X, Z), 1))).T).max()
    th, l = rng.random(400000), rng.random(400000)
    e = w * 1e-4
    dh, dD = (h(th + e) - h(th - e)) / (2 * e), (eta - h(th)) / (1 - eta)
    rho = (1 + l * dD) * h(th) + (1 - l) * dh * D(th)
    print("  N=%d: formula for D against quadrature %.1e; 0 <= D/w <= %.4f; |A(T)-T_0(A)|/eta <= %.2f (claimed 5); min Jacobian/h = %.3f > 0"
          % (N, err, (D(v) / w).max(), dist / eta, (rho / h(th)).min()))

print("Part 3.")
class Potential:
    def __init__(self, N, P):
        eta = 1 / N
        w, s = eta**3, 1 / (1 + eta)
        b = 2 * (1 + eta) / (3 * eta) * w
        ell = 1 / (2 * P)
        kinks = 2 * b + w * (np.arange(int(2 / w) + 4) / 2 + .25)
        E = np.concatenate(([b, 2 * b], kinks))
        E = E[E < 1]
        self.L = lambda v: np.where(np.abs(v) <= b, 1., np.where(np.abs(v) <= 2 * b, 1 + eta * (np.abs(v) - b) / b,
                                                                 1 + eta * V((np.abs(v) - 2 * b) / w)))
        x = np.concatenate(([0.], E, [1.]))
        Lx = self.L(x)
        dx = np.diff(x)
        sl = np.diff(Lx) / dx
        self.x, self.Lx, self.sl = x, Lx, sl
        self.Gamma = (np.abs(sl) / np.minimum(Lx[1:], Lx[:-1])**2).max()
        jump = self.Gamma * ell**2
        q = s * np.concatenate(([0.], np.cumsum(dx * (Lx[1:] + Lx[:-1]) / 2)))[:-1] + jump * np.arange(len(dx))
        Q = np.concatenate(([0.], np.cumsum(q * dx + s * (Lx[:-1] * dx**2 / 2 + sl * dx**3 / 6))))
        self.q, self.Q = q, Q
        self.eta, self.w, self.s, self.b, self.ell, self.nE = eta, w, s, b, ell, len(E)
    def cell(self, v):
        return np.clip(np.searchsorted(self.x, v, side='right') - 1, 0, len(self.sl) - 1)
    def Phi(self, y):
        v = np.abs(y[:, 0])
        j = self.cell(v)
        d = v - self.x[j]
        Q = self.Q[j] + self.q[j] * d + self.s * (self.Lx[j] * d**2 / 2 + self.sl[j] * d**3 / 6)
        mm = (2 * np.floor(y[:, 1] / (2 * self.ell)) + 1) * self.ell
        return Q + y[:, 1]**2 / 2 - (1 - 1 / self.L(v)) * (y[:, 1] - mm)**2 / 2
    def S(self, y):
        v, sg = np.abs(y[:, 0]), np.sign(y[:, 0])
        j = self.cell(v)
        d, L = v - self.x[j], self.L(v)
        Q1 = self.q[j] + self.s * (self.Lx[j] * d + self.sl[j] * d**2 / 2)
        mm = (2 * np.floor(y[:, 1] / (2 * self.ell)) + 1) * self.ell
        return np.stack((sg * (Q1 - self.sl[j] / (2 * L**2) * (y[:, 1] - mm)**2), mm + (y[:, 1] - mm) / L), 1)
def points(body, k):
    y = rng.uniform(-1, 1, (k, 2))
    if body == 'disc':
        y = y[np.hypot(*y.T) <= 1]
        th = np.concatenate((rng.uniform(0, 2 * np.pi, k // 4), np.pi / 2 + 10.0**rng.uniform(-8, 0, k // 4) * rng.choice([-1, 1], k // 4)))
        return np.concatenate((y, np.stack((np.cos(th), np.sin(th) * rng.choice([-1, 1], len(th))), 1)))
    z = rng.uniform(-1, 1, (k // 2, 2))
    z[np.arange(k // 2), rng.integers(0, 2, k // 2)] = rng.choice([-1., 1.], k // 2)
    return np.concatenate((y, z))
for N in (8,):
    P = int(np.ceil(100 * N**6))
    F = Potential(N, P)
    for body in ('disc', 'square'):
        y = points(body, 300000)
        y[:, 1] = np.clip(y[:, 1], -1, np.nextafter(1, 0))
        S = F.S(y)
        out = (np.hypot(*S.T) if body == 'disc' else np.abs(S).max(1)).max() - 1
        z = y[:20000] * .97
        e = min(F.ell, F.w) * 1e-3
        E1, E2 = np.array([e, 0]), np.array([0, e])
        grad = np.stack((F.Phi(z + E1) - F.Phi(z - E1), F.Phi(z + E2) - F.Phi(z - E2)), 1) / (2 * e)
        J1, J2 = (F.S(z + E1) - F.S(z - E1)) / (2 * e), (F.S(z + E2) - F.S(z - E2)) / (2 * e)
        det = J1[:, 0] * J2[:, 1] - J1[:, 1] * J2[:, 0]
        q = y + rng.normal(size=y.shape) * 10.0**rng.uniform(np.log10(F.ell) - 1, -1, (len(y), 1))
        ok = (np.hypot(*q.T) <= 1) if body == 'disc' else (np.abs(q) < 1).all(1)
        dy = q[ok] - y[ok]
        mono = ((F.S(q[ok]) - S[ok]) * dy).sum(1) / (dy**2).sum(1)
        # distance to the model, for y_1 >= 2b and |zeta| <= 2
        Y = rng.random(200000) * (1 - 2 * F.b) / F.w * .7
        zeta = rng.uniform(-2, 2, 200000) * rng.choice([1e-3, 1], 200000)
        k = rng.integers(-P // 2, P // 2, 200000)
        yy = np.stack((2 * F.b + F.w * Y, 2 * k * F.ell + F.eta * F.ell * zeta), 1)
        SS = F.S(yy)
        zz = np.round((SS[:, 1] - 2 * k * F.ell) / (F.eta * F.ell), 6)
        x0 = np.stack((Y - 1, np.sign(zeta) * (V(Y) + np.abs(zeta))), 1)
        dd = np.hypot((SS[:, 0] - 2 * F.b) / F.w - x0[:, 0], zz - x0[:, 1]).max()
        print("  N=%d, %s: max of |S|-1 (sup norm for the square) = %.1e; median error of S=grad Phi %.0e, of det/s %.0e; "
              "min <S(q)-S(y),q-y>/|q-y|^2 = %.3f > 0; distance to the model / eta <= %.2f (claimed 6)"
              % (N, body, out, np.median(np.abs(grad - F.S(z)).max(1)), np.median(np.abs(det / F.s - 1)), mono.min(), dd / F.eta))

print("Part 4.  (omega = 0.05, M = 4000 stripes per period)")
om, M = .05, 4000
def f(X, Z, delta):
    Z = np.abs(Z)
    out = np.zeros_like(X)
    u = Z < V(X)
    if u.any():
        l = lam(X[u], Z[u])
        out[u] = (1 - 2 * om) * np.clip(l / om - 1, 0, 1) * (delta + min(delta, 1 - delta) / 9 * a(X[u] - l) * (2 * l - 1))
    return out
def excess(x, y, delta):
    """max over t of |{t' <= t: x+t'(y-x) in B_0}| - delta t, over the ends of the stripes"""
    d = y - x
    j = np.arange(np.ceil(M * x[0]), np.floor(M * y[0]) + 1)
    s0 = (j / M - x[0]) / d[0]
    v = f(x[0] + s0 * d[0], x[1] + s0 * d[1], delta)
    for _ in range(3):
        s1 = s0 + v / (M * d[0])
        v = f(x[0] + s1 * d[0], x[1] + s1 * d[1], delta)
    end = np.minimum(s0 + v / (M * d[0]), 1)
    c = np.cumsum(end - s0) - delta * end
    return c[v > 0].max() if (v > 0).any() else -1.
for delta in (.1, .5, .9):
    res = []
    for kind in ('Knothe', 'Brenier'):
        eta, W = 1 / 2000, -9.
        for _ in range(150):
            X, s = 5 + rng.random(), rng.choice([0, 1e-6, 1e-3, .05, .4, .9]) * rng.random()
            if kind == 'Knothe':
                x = np.array([X, V(X) + s])
                y = np.array([X + 1 + eta / (1 - eta) * IV(X), s / (1 - eta * V(X))])
            else:
                y = np.array([X + 1, s])
                x = np.array([X - eta / (1 + eta) * IV(X), (V(X) + s) / (1 + eta * V(X))]) + 1e-4 * rng.uniform(-1, 1, 2)
            W = max(W, excess(x, y, delta))
        res.append(W)
    print("  delta=%.1f: max over 150 segments of |{t' <= t: point in B_0}| - delta t:  Knothe %.1e, Brenier %.1e (claimed <= 0)" % (delta, *res))
