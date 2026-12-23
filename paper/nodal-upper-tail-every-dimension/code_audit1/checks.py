# Curated by Paata Ivanisvili
"""Numerical checks for the paper audit 1 of nodal-upper-tail-every-dimension.

Evidence only.  The checks concern the places where the paper differs from the
report (N1, N3, N5) and the two basic lemmas.

1. Lemma 2.1 and Lemma 2.3 (m = 1, 2), clustered nodes, 60 digits.
2. Estimate (4.5), case (B): sup of |psi(z)| B_D(z/4rho) exp(v^2/2).
3. Case (A) of Proposition 4.2: the norm identity and (W2), one variable.
4. Section 7: windows in the rational charts, m = 2 (values, degrees, norms).
5. Section 7: Lagrange functions for (K) at a level l != 0.
6. Section 9: the function g in the lower bound, cases (A) and (B).
"""
import itertools
import math
import random

import mpmath as mp
import numpy as np

random.seed(12345)
rng = np.random.default_rng(12345)


# ---------------------------------------------------------------- 1
def singular_values(rows):
    """singular values of a small matrix given as a list of rows (mpmath)"""
    a = mp.matrix(rows)
    g = a * a.H if a.rows <= a.cols else a.H * a
    ev = mp.eighe(g, eigvals_only=True)
    return sorted((mp.sqrt(max(e, 0)) for e in ev), reverse=True)


def trig_matrix(nodes, t, m):
    f = list(itertools.product(range(-t, t + 1), repeat=m))
    return [[mp.expjpi(2 * sum(b * x for b, x in zip(beta, y))) for beta in f] for y in nodes]


def alg_matrix(nodes, t, m):
    def basis(b, x):
        return (1 if b == 0 else mp.sqrt(2)) * mp.cos(b * mp.acos(x))
    f = list(itertools.product(range(t + 1), repeat=m))
    return [[mp.fprod(basis(b, x) for b, x in zip(beta, y)) for beta in f] for y in nodes]


def check_lemma21():
    mp.mp.dps = 60
    worst1 = worst3 = 0
    for m, t, size, spread in [(1, 8, 9, 1e-3), (1, 12, 14, 1e-2), (2, 4, 14, 1e-2), (2, 4, 18, 1e-1), (2, 2, 10, 1e-3)]:
        for _ in range(2):
            c = [[mp.mpf(random.uniform(-0.4, 0.4)) for _ in range(m)] for _ in range(2)]
            nodes = [[c[j % 2][i] + spread * mp.mpf(random.uniform(-1, 1)) for i in range(m)] for j in range(size)]
            s_t = singular_values(trig_matrix(nodes, t, m))
            s_T = singular_values(trig_matrix(nodes, 3 * t // 2, m))
            bound = 4 * (3 + 2 * mp.log(t)) ** m
            for s in s_t:
                for sig in (s * mp.mpf('0.999999'), s * mp.mpf('1.000001')):
                    k = sum(1 for x in s_t if x >= sig)
                    k1 = sum(1 for x in s_T if x >= mp.sqrt(2) * mp.mpf(t + 1) ** (mp.mpf(m) / 2) * sig ** 2)
                    assert k1 <= bound * k, (m, t, k, k1)
                    if k:
                        worst1 = max(worst1, k1 / (bound * k))
            # algebraic version
            s_t = singular_values(alg_matrix(nodes, t, m))
            s_T = singular_values(alg_matrix(nodes, 3 * t // 2, m))
            bound = 2 ** (m + 2) * (3 + 2 * mp.log(t)) ** m
            for s in s_t:
                for sig in (s * mp.mpf('0.999999'), s * mp.mpf('1.000001')):
                    k = sum(1 for x in s_t if x >= sig)
                    k1 = sum(1 for x in s_T if x >= 2 ** (2 * m + 1) * mp.mpf(t) ** (mp.mpf(5 * m) / 2) * sig ** 2)
                    assert k1 <= bound * k
                    if k:
                        worst3 = max(worst3, k1 / (bound * k))
    print("1. Lemma 2.1: no violation, largest quotient (left side)/(right side) %.3f; Lemma 2.3: %.3f"
          % (float(worst1), float(worst3)))


# ---------------------------------------------------------------- 2
def check_psi():
    mp.mp.dps = 30
    b, m = 2.0, 2
    b0 = 1 / math.sqrt(m)
    delta1 = b0 / 24
    worst = 0
    for h in (10, 20, 40, 80):
        rho = h
        D = int(delta1 * h * h / b0)
        for y in np.linspace(0, b, 5):
            for x in np.concatenate([np.linspace(0, 3 * rho, 25), np.linspace(3 * rho * 1.0001, 12 * rho, 40)]):
                z = mp.mpc(x, y)
                psi = (mp.erfc(z - 2.5 * rho) - mp.erfc(z + 2.5 * rho)) / 2
                if x <= 3 * rho:
                    BD = mp.exp(2 * D * y / (4 * rho))
                else:
                    BD = (1 + 2 * abs(z) / (4 * rho)) ** D
                v = max(x - 2.5 * rho, 0)
                q = abs(psi) * BD * mp.exp(mp.mpf(v) ** 2 / 2) / mp.exp(delta1 * h * b / b0)
                worst = max(worst, q)
    print("2. (4.5): largest quotient %.3f, bound exp(b^2) = %.3f" % (float(worst), math.exp(b * b)))


# ---------------------------------------------------------------- 3
def check_case_A():
    """p = exp(-alpha xi^2), one variable: |g|_H^2 = int |ghat|^2 / p.
    For g = exp(-z^2/4alpha) sum Q_k z^k the paper has |g|_H^2 = C sum |Q_k|^2 (2 alpha)^k k!."""
    mp.mp.dps = 45
    alpha = mp.mpf('0.7')
    ratios = []
    st = mp.mpf(1) / 5            # trapezoidal sums, exponentially accurate for these functions
    xs = [st * i for i in range(-90, 91)]
    xis = [st * i for i in range(-40, 41)]
    gauss = [mp.exp(-x * x / (4 * alpha)) for x in xs]
    co = [[mp.cos(xi * x) for x in xs] for xi in xis]
    si = [[mp.sin(xi * x) for x in xs] for xi in xis]
    for k in range(7):
        n2 = 0
        for xi, c, s in zip(xis, co, si):
            tr = c if k % 2 == 0 else s
            gh = st * mp.fsum(x ** k * w * t for x, w, t in zip(xs, gauss, tr)) / (2 * mp.pi)
            n2 += st * gh ** 2 * mp.exp(alpha * xi ** 2)
        ratios.append(n2 / ((2 * alpha) ** k * mp.factorial(k)))
    dev = max(abs(r / ratios[0] - 1) for r in ratios)
    print("3. case (A): |z^k e^{-z^2/4a}|_H^2 / ((2a)^k k!) is constant for k <= 6, relative deviation %.1e" % float(dev))


# ---------------------------------------------------------------- 4
def check_rational_windows():
    m = 2
    D = 3
    g = m * D
    coeff = rng.normal(size=(D + 1, D + 1)) + 1j * rng.normal(size=(D + 1, D + 1))

    def Q(x):
        return sum(coeff[a, b] * x[0] ** a * x[1] ** b for a in range(D + 1) for b in range(D + 1))

    o = np.array([0.0, 0.0, 1.0])
    O = np.array([[1.0, 0.0], [0.0, 1.0], [0.0, 0.0]])      # R^2 -> o^perp
    osh = np.array([1.0, 0.0, 0.0])
    err = 0
    n = 20
    j0 = 15

    def WK(y):
        return (o @ y) ** n * Q(O.T @ y / (o @ y))

    def WS(y):
        return (o @ y + 1j * osh @ y) ** j0 * ((1 + o @ y) / 2) ** g * Q(O.T @ y / (1 + o @ y))

    for _ in range(200):
        x = rng.uniform(-0.3, 0.3, size=2)
        r2 = x @ x
        yK = (o + O @ x) / math.sqrt(1 + r2)
        err = max(err, abs(WK(yK) - (1 + r2) ** (-n / 2) * Q(x)))
        yS = ((1 - r2) * o + 2 * O @ x) / (1 + r2)
        w = ((1 - r2 + 2j * (O.T @ osh) @ x) / (1 + r2)) ** j0 * (1 + r2) ** (-g)
        err = max(err, abs(WS(yS) - w * Q(x)))
    # torus: cos^{2g} tan^gamma, frequencies at most g
    N = 64
    th = 2 * np.pi * np.arange(N) / N + 1e-3
    for gam in range(D + 1):
        val = np.cos(th / 2) ** (2 * g - gam) * np.sin(th / 2) ** gam
        c = np.fft.fft(val) / N
        fr = np.fft.fftfreq(N, 1 / N)
        err = max(err, np.abs(c[np.abs(fr) > g]).max())
    # sphere: degrees of the components of WS, by projection on spherical harmonics
    # (associated Legendre functions, Gauss quadrature)
    L = j0 + g + 6
    xg, wg = np.polynomial.legendre.leggauss(2 * L + 4)
    nphi = 4 * L + 8
    phi = 2 * np.pi * np.arange(nphi) / nphi
    F = np.zeros((len(xg), nphi), complex)
    for i, c in enumerate(xg):
        s = math.sqrt(1 - c * c)
        for k, p in enumerate(phi):
            F[i, k] = WS(np.array([s * math.cos(p), s * math.sin(p), c]))
    Fm = np.fft.fft(F, axis=1) / nphi
    energy = np.zeros(L + 1)
    for mm in range(-L, L + 1):
        a = abs(mm)
        # normalized associated Legendre functions by recursion
        P = np.zeros((L + 1, len(xg)))
        pmm = np.ones(len(xg)) * math.sqrt(0.5)
        for q in range(1, a + 1):
            pmm = pmm * np.sqrt((2 * q + 1) / (2 * q)) * np.sqrt(1 - xg ** 2)
        P[a] = pmm
        if a + 1 <= L:
            P[a + 1] = math.sqrt(2 * a + 3) * xg * pmm
        for l in range(a + 2, L + 1):
            A = math.sqrt((4 * l * l - 1) / (l * l - a * a))
            B = math.sqrt(((l - 1) ** 2 - a * a) / (4 * (l - 1) ** 2 - 1))
            P[l] = A * (xg * P[l - 1] - B * P[l - 2])
        for l in range(a, L + 1):
            energy[l] += abs(np.sum(wg * P[l] * Fm[:, mm % nphi])) ** 2
    tot = energy.sum()
    out = energy[:j0 - g].sum() + energy[j0 + g + 1:].sum()
    # (K): norm in the orthonormal basis against sum |Q_gamma|^2
    norm2 = sum(abs(coeff[a, b]) ** 2 * math.factorial(n - a - b) * math.factorial(a) * math.factorial(b) / math.factorial(n)
                for a in range(D + 1) for b in range(D + 1))
    assert norm2 <= (np.abs(coeff) ** 2).sum()
    print("4. rational charts: W[Q] o psi_o = wQ and frequencies on the torus, error %.1e; "
          "energy of W[Q] outside the degrees [j0-g, j0+g] = [%d,%d]: %.1e of the total" % (err, j0 - g, j0 + g, out / tot))


# ---------------------------------------------------------------- 5
def check_lagrange_K():
    """u = F(o+x)^2 - l^2 (1+|x|^2)^n, phi = b u; critical points of phi - xi.x"""
    n, l, rho1 = 6, 0.4, 0.5
    mon = [(a, b) for a in range(n + 1) for b in range(n + 1 - a)]
    c = {(a, b): rng.normal() * math.sqrt(math.factorial(n) / (math.factorial(n - a - b) * math.factorial(a) * math.factorial(b)))
         for a, b in mon}
    X = np.polynomial.polynomial
    A = np.zeros((n + 1, n + 1))
    for (a, b), v in c.items():
        A[a, b] = v

    def pmul(p, q):
        r = np.zeros((p.shape[0] + q.shape[0] - 1, p.shape[1] + q.shape[1] - 1))
        for i in range(p.shape[0]):
            for j in range(p.shape[1]):
                if p[i, j] != 0:
                    r[i:i + q.shape[0], j:j + q.shape[1]] += p[i, j] * q
        return r
    D1 = np.zeros((3, 3)); D1[0, 0] = 1; D1[2, 0] = 1; D1[0, 2] = 1
    Dn = np.ones((1, 1))
    for _ in range(n):
        Dn = pmul(Dn, D1)
    u = pmul(A, A) - l * l * Dn
    B = np.zeros((3, 3)); B[0, 0] = 4 * rho1 ** 2; B[2, 0] = -1; B[0, 2] = -1
    ph = pmul(B, u)
    dx = X.polyder(ph, axis=0); dy = X.polyder(ph, axis=1)
    H = [[X.polyder(dx, axis=0), X.polyder(dx, axis=1)], [X.polyder(dy, axis=0), X.polyder(dy, axis=1)]]
    ev = lambda p, z: X.polyval2d(z[0], z[1], p)
    xi = 1e-3 * rng.normal(size=2)
    sols = []
    for _ in range(4000):
        z = rng.uniform(-1, 1, size=2)
        for _ in range(60):
            G = np.array([ev(dx, z), ev(dy, z)]) - xi
            J = np.array([[ev(H[i][j], z) for j in range(2)] for i in range(2)])
            try:
                st = np.linalg.solve(J, G)
            except np.linalg.LinAlgError:
                break
            z = z - st
            if np.abs(z).max() > 3:
                break
            if np.abs(st).max() < 1e-14:
                break
        if np.abs(z).max() < 1 and np.abs(np.array([ev(dx, z), ev(dy, z)]) - xi).max() < 1e-10 * np.abs(ph).max():
            if all(np.abs(z - s).max() > 1e-6 for s in sols):
                sols.append(z)
    t, w = np.polynomial.legendre.leggauss(40)
    t = (t + 1) / 2; w = w / 2

    def Lx(x, z):
        M = np.array([[np.sum(w * ev(H[i][j], [x[0] + t * (z[0] - x[0]), x[1] + t * (z[1] - x[1])])) for j in range(2)] for i in range(2)])
        return np.linalg.det(M)
    err = 0
    for x in sols:
        d = np.linalg.det(np.array([[ev(H[i][j], x) for j in range(2)] for i in range(2)]))
        scale = max(abs(Lx(x, z) / d) for z in rng.uniform(-1, 1, size=(50, 2)))
        for y in sols:
            err = max(err, abs(Lx(x, y) / d - (1.0 if y is x else 0.0)) / max(scale, 1))
    print("5. (K), l = %.1f, n = %d: %d points with the same gradient, |L_x(x') - delta| <= %.1e (relative to sup |L_x|)"
          % (l, n, len(sols), err))


# ---------------------------------------------------------------- 6
def check_lower_bound():
    mp.mp.dps = 120
    m = 2
    r0 = mp.mpf(1) / 2
    l = mp.mpf('0.5')
    C13 = 200
    out = []
    # case (A), alpha = 1/2 (Bargmann--Fock): norm |e^{-z.z/4a} Q|^2 = sum |Q_g|^2 (2a)^{|g|} g!  (up to a constant)
    alpha = mp.mpf(1) / 2
    for d in (8, 12, 16):
        sigma = mp.mpf(C13) ** (-d) / mp.sqrt(mp.factorial(d))
        t0, t1 = [mp.mpf(1)], [mp.mpf(0), mp.mpf(1)]        # coefficients of T_0, T_1, ...
        for _ in range(d - 1):
            t2 = [mp.mpf(0)] + [2 * v for v in t1]
            for q, v in enumerate(t0):
                t2[q] -= v
            t0, t1 = t1, t2
        T = t1
        P = {}
        for k in range(d + 1):
            v = T[k] * (mp.sqrt(m) / r0) ** k
            P[(k, 0)] = P.get((k, 0), 0) + v
            P[(0, k)] = P.get((0, k), 0) + v
        P[(0, 0)] = P.get((0, 0), 0) - (m - mp.mpf(1) / 2)
        S = {}
        for a in range(2 * d + 1):
            for b in range(2 * d + 1 - a):
                S[(2 * a, 2 * b)] = 1 / ((4 * alpha) ** (a + b) * mp.factorial(a) * mp.factorial(b))
        G = {k: l * v for k, v in S.items()}
        for (a, b), v in S.items():
            for (e, f), w in P.items():
                if w:
                    G[(a + e, b + f)] = G.get((a + e, b + f), 0) + sigma * v * w
        n2 = sum(v * v * (2 * alpha) ** (a + b) * mp.factorial(a) * mp.factorial(b) for (a, b), v in G.items())
        dev = 0
        for _ in range(20):
            ang = random.uniform(0, 2 * math.pi); r = r0 * mp.sqrt(random.random())
            x = (r * mp.cos(ang), r * mp.sin(ang))
            v = (x[0] ** 2 + x[1] ** 2) / (4 * alpha)
            gg = mp.exp(-v) * sum(v ** i / mp.factorial(i) for i in range(2 * d + 1))
            Px = sum(mp.polyval(T[::-1], mp.sqrt(m) * t / r0) for t in x) - (m - mp.mpf(1) / 2)
            dev = max(dev, abs(gg * (l + sigma * Px) - l - sigma * Px) / sigma)
        out.append((d, float(dev), float(n2 / d ** m)))
    print("6. case (A): (d, sup|g-l-sigma P|/sigma, |g|^2/d^m):", ["(%d, %.1e, %.3f)" % o for o in out])
    # case (B): alpha = 1/4, int |g(x+iy)| dx <= C d^{m/2}
    mp.mp.dps = 40
    out = []
    for d in (8, 16, 32, 64):
        # radial majorant of |g|: exp(2|y|^2) e^{-v} sum_{i<=2d} v^i/i!, v = |x|^2+|y|^2, |y| = 1
        f = lambda r: r * mp.exp(-(r * r + 1)) * mp.fsum((r * r + 1) ** i / mp.factorial(i) for i in range(2 * d + 1))
        I = 2 * mp.pi * mp.exp(2) * mp.quad(f, mp.linspace(0, 6 * math.sqrt(d) + 6, 9), maxdegree=5)
        out.append((d, float(I / d)))
    print("   case (B): (d, integral of the majorant / d^{m/2}), m = 2:", ["(%d, %.2f)" % o for o in out])


if __name__ == "__main__":
    check_lemma21()
    check_psi()
    check_case_A()
    check_rational_windows()
    check_lagrange_K()
    check_lower_bound()
