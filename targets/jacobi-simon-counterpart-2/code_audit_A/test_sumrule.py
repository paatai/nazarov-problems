"""(a) the half-line sum rule (N2) with the constants used by the constructor; (b) Lemma 2, formula (4.3)."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy import integrate, optimize
from jacobi_lib import *

rng = np.random.default_rng(5)


def F_A(A, t):
    if abs(t) <= 2:
        return 0.0
    s = 1 if t > 2 else -1
    f = lambda y: P.polyval(s * (2 + y * y), A) * np.sqrt(4 + y * y) * y * 2 * y   # |s| = 2+y^2
    return integrate.quad(f, 0, np.sqrt(abs(t) - 2), epsabs=1e-13, epsrel=1e-13)[0]


def spectral_half_line(A, p, q):
    """Lambda_A(J(n)): p = (p_1..p_{n-1}), q = (q_0..q_{n-1}), free afterwards."""
    n = len(q)
    pp = np.concatenate([p, [1.0]])            # p_1..p_n, p_n = 1

    def jost(z, zeta):                         # Delta_n = (p_n P_n - zeta P_{n-1}) zeta^n
        Pm, Pc = 0.0, 1.0
        for k in range(n):
            pk = pp[k - 1] if k >= 1 else 0.0
            Pn = ((z - q[k]) * Pc - pk * Pm) / pp[k]
            Pm, Pc = Pc, Pn
        return (Pc - zeta * Pm) * zeta ** n
    f = lambda th: 2 * np.log(abs(jost(2 * np.cos(th), np.exp(1j * th)))) * P.polyval(2 * np.cos(th), A) * 4 * np.sin(th) ** 2
    val = integrate.quad(f, 0, np.pi, limit=400, epsabs=1e-12, epsrel=1e-12)[0] / (2 * np.pi)
    # eigenvalues outside [-2,2] of a large section
    L = 1500
    d = np.concatenate([q, np.zeros(L)])
    e = np.concatenate([pp, np.ones(L - 1)])
    from scipy.linalg import eigh_tridiagonal
    ev = eigh_tridiagonal(d, e, eigvals_only=True)
    out = [x for x in ev if abs(x) > 2 + 1e-9]
    return val + sum(F_A(A, x) for x in out), len(out)


def coefficient_half_line(A, p, q):
    Phi, a0 = Phi_and_a0(A)
    K = len(Phi) + 2
    n = len(q)
    pp = np.concatenate([[1.0], p, np.ones(2 * K + 1)])   # pp[0] unused
    qq = np.concatenate([q, np.zeros(2 * K + 1)])
    pp = pp[:len(qq)]
    d = diag_poly(Phi, pp, qq) - diag_poly(Phi, np.ones_like(pp), np.zeros_like(qq))
    return -a0 * np.sum(np.log(p)) + np.sum(d[:n + K])


weights = {
    '1': np.array([1.0]), 'x^2': weight([(0, 2)]), 'x^4': weight([(0, 4)]),
    '(4-x^2)^2': weight([(2, 2), (-2, 2)]), 'x^4(4-x^2)^2': weight([(0, 4), (2, 2), (-2, 2)]),
    '(2-x)^4(x+1)^2': weight([(2, 4), (-1, 2)]), '(x-1)^4(x^2+1)': P.polymul(weight([(1, 4)]), [1, 0, 1]),
    '(x-3)^2(x-0.3)^2': weight([(3, 2), (0.3, 2)])}

print('(a) half-line sum rule: spectral side, coefficient side, number of eigenvalues outside')
for name, A in weights.items():
    n = 5
    p = 1 + 0.45 * rng.uniform(-1, 1, n - 1)
    q = 0.9 * rng.uniform(-1, 1, n)
    s, k = spectral_half_line(A, p, q)
    print(f'{name:18s} {s:.9f} {coefficient_half_line(A, p, q):.9f} {k}')


def spectral_period(A, p, q):
    """N ( int F_A d omega + int gamma d rho ) computed from the discriminant"""
    N = len(q)
    D = discriminant(p, q)
    edges = np.sort(np.concatenate([P.polyroots(P.polysub(D, [2.0])), P.polyroots(P.polyadd(D, [2.0]))]).real)
    dD = P.polyder(D)
    tot = 0.0
    # density of states part: bands [edges[2i], edges[2i+1]]
    for i in range(N):
        lo, hi = edges[2 * i], edges[2 * i + 1]
        g = lambda k: F_A(A, optimize.brentq(lambda x: P.polyval(x, D) - 2 * np.cos(k), lo, hi, xtol=1e-14)) if True else 0
        if lo < -2 - 1e-12 or hi > 2 + 1e-12:
            pts = np.linspace(0, np.pi, 41)
            for a, b in zip(pts[:-1], pts[1:]):
                x, w = np.polynomial.legendre.leggauss(12)
                kk = (a + b) / 2 + (b - a) / 2 * x
                tot += (b - a) / 2 * np.dot(w, [g(k) for k in kk]) / np.pi
    # Lyapunov part on [-2,2] minus the bands
    gam = lambda t: np.arccosh(max(abs(P.polyval(t, D)) / 2, 1.0))
    f = lambda t: gam(t) * P.polyval(t, A) * np.sqrt(max(4 - t * t, 0)) / np.pi
    gaps = [(-2.0, edges[0])] + [(edges[2 * i + 1], edges[2 * i + 2]) for i in range(N - 1)] + [(edges[-1], 2.0)]
    for a, b in gaps:
        a, b = max(a, -2), min(b, 2)
        if b > a:
            h = lambda y, a=a, b=b: f(a + (b - a) * np.sin(y) ** 2) * (b - a) * np.sin(2 * y)
            tot += integrate.quad(h, 0, np.pi / 2, limit=400, epsabs=1e-13, epsrel=1e-12)[0]
    return tot


print('(b) Lemma 2: coefficient side F_N(Y), spectral side')
worst = 0
for name, A in weights.items():
    for N in (1, 2, 3, 4, 5):
        p = 1 + 0.35 * rng.uniform(-1, 1, N)
        q = 0.6 * rng.uniform(-1, 1, N)
        c, s = F_period(A, p, q), spectral_period(A, p, q)
        worst = max(worst, abs(c - s) / max(1e-3, abs(c)))
        print(f'{name:18s} N={N} {c:.9f} {s:.9f}')
print('largest relative difference', worst)
