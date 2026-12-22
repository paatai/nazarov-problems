# Curated by Paata Ivanisvili
"""Independent check of the sum rules from the spectral side (numerical quadrature).

(1) Jacobi, A = x^4: for random finite-rank perturbations J of J_0 (with and without
    eigenvalues outside [-2,2]) compute
       Lambda = sum F_A(x_k) + (1/2pi) int_{-2}^{2} log( sqrt(4-x^2)/(2 pi sigma') ) x^4 sqrt(4-x^2) dx
    from the perturbation determinant and compare with
       tr{Phi(J)-Phi(J_0)} - 4 sum log p_n ,  Phi = x^6/6 - x^4/2 - x^2.
(2) Circle, W = (1-cos)^2(1+cos): for random complex alpha_0..alpha_{n-1} compute
       -8 int W log w dtheta/2pi
    with w = prod rho_j^2/|Phi_n^*|^2 and compare with the two-sided functional Q of the report;
    the difference must stay bounded (boundary terms) while Q itself grows.
(3) the inequality  int W log w^{[n]} >= int W log w - max W  on random examples.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

rng = np.random.default_rng(20261222)


# ---------------------------------------------------------------- (1)
def jost(p, q, zeta):
    """Delta_n(zeta) = (p_n P_n(z) - zeta P_{n-1}(z)) zeta^n with p_n = 1 at the end.
    p[1..n-1], q[0..n-1] given, p[0] unused."""
    n = len(q)
    z = zeta + 1 / zeta
    pm, pc = 0 * z, 0 * z + 1.0
    for k in range(n):
        pk = p[k] if k >= 1 else 0.0
        pk1 = p[k + 1] if k + 1 < n else 1.0
        pn = ((z - q[k]) * pc - pk * pm) / pk1
        pm, pc = pc, pn
    return (pc - zeta * pm) * zeta ** n


def spectral_lambda(p, q):
    N = 20000
    th = (np.arange(N) + 0.5) * np.pi / N
    x = 2 * np.cos(th)
    D = jost(p, q, np.exp(1j * th))
    integral = np.sum(np.log(np.abs(D) ** 2) * x ** 4 * 4 * np.sin(th) ** 2) * np.pi / N / (2 * np.pi)
    # eigenvalues: real zeros of Delta in 0<|zeta|<1
    eig = []
    for sgn in (1, -1):
        g = sgn * np.linspace(0.02, 1 - 1e-9, 40001)
        v = np.array(jost(p, q, g)).real
        for i in np.nonzero(v[:-1] * v[1:] < 0)[0]:
            r = brentq(lambda t: float(np.real(jost(p, q, np.array(t)))), g[i], g[i + 1], xtol=1e-15)
            eig.append(r + 1 / r)
    F = 0.0
    for e in eig:
        val, _ = quad(lambda t: t ** 4 * np.sqrt(max(t * t - 4, 0.0)), 2, abs(e))
        F += val
    return integral + F, eig


def trace_lambda(p, q):
    n = len(q)
    M = n + 8
    J = np.zeros((M, M))
    J0 = np.zeros((M, M))
    for k in range(M):
        J[k, k] = q[k] if k < n else 0.0
        if k + 1 < M:
            v = p[k + 1] if k + 1 < n else 1.0
            J[k, k + 1] = J[k + 1, k] = v
            J0[k, k + 1] = J0[k + 1, k] = 1.0

    def Phi(A):
        A2 = A @ A
        A4 = A2 @ A2
        return A4 @ A2 / 6 - A4 / 2 - A2

    d = np.diag(Phi(J) - Phi(J0))[: M - 4]
    return d.sum() - 4 * np.sum(np.log(p[1:n]))


def test_jacobi():
    print("(1) Jacobi sum rule, A = x^4: spectral side vs trace side")
    worst = 0
    for trial in range(8):
        n = int(rng.integers(4, 12))
        amp = [0.1, 0.3, 0.5, 0.8][trial % 4]
        p = np.concatenate([[0.0], 1 + amp * rng.uniform(-0.6, 0.9, n - 1)])
        q = amp * rng.uniform(-1, 1, n) * (1 if trial % 2 else 2)
        a, eig = spectral_lambda(p, q)
        b = trace_lambda(p, q)
        worst = max(worst, abs(a - b))
        print("   n=%2d  #eigenvalues outside=%d  spectral %.9f  trace %.9f  diff %.1e"
              % (n, len(eig), a, b, a - b))
    print("   largest difference %.1e" % worst)


# ---------------------------------------------------------------- (2)
def szego_star(alpha, z):
    Phi, Phis = np.ones_like(z), np.ones_like(z)
    for a in alpha:
        Phi, Phis = z * Phi - np.conj(a) * Phis, Phis - a * z * Phi
    return Phi, Phis


def W(th):
    return (1 - np.cos(th)) ** 2 * (1 + np.cos(th))


def circle_Q(alpha):
    al = np.concatenate([np.zeros(6, complex), alpha, np.zeros(6, complex)])
    rho = np.sqrt(1 - np.abs(al) ** 2)
    j = np.arange(3, len(al) - 3)
    k = lambda i: -2 * (np.conj(al[i]) * al[i - 1]).real
    l = lambda i: rho[i] * rho[i + 1] - 1
    m = lambda i: rho[i] * (al[i + 1] - al[i - 1])
    X, Y, Z = k(j) - l(j) - l(j - 2), l(j) - l(j - 2), m(j + 1) - m(j)
    g = 2 * (l(j) - l(j) ** 2 / 2 + l(j) ** 3 / 3 - np.log1p(l(j)))
    C = (-k(j) ** 3 / 3 - k(j) * (l(j) ** 2 + l(j - 2) ** 2) - 4 / 3 * l(j) ** 3
         - k(j) * (np.abs(m(j)) ** 2 + np.abs(m(j - 1)) ** 2)
         - 2 * (np.conj(m(j)) * m(j + 1)).real * l(j))
    return np.sum(X ** 2 + Y ** 2 + np.abs(Z) ** 2 + C + 2 * g)


def spectral_circle(alpha, N=2 ** 15):
    th = 2 * np.pi * np.arange(N) / N
    z = np.exp(1j * th)
    _, Ps = szego_star(alpha, z)
    logw = np.sum(np.log(1 - np.abs(alpha) ** 2)) - 2 * np.log(np.abs(Ps))
    return np.mean(W(th) * logw)


def test_circle():
    print("(2) circle sum rule: -8 int W log w vs two-sided functional Q (complex alpha)")
    for n in (5, 20, 80, 320):
        for amp in (0.3, 0.7):
            alpha = amp * rng.uniform(0, 1, n) * np.exp(2j * np.pi * rng.uniform(0, 1, n))
            a = -8 * spectral_circle(alpha)
            b = circle_Q(alpha)
            print("   n=%4d amp=%.1f  -8 int W log w = %12.6f   Q = %12.6f   difference %.4f"
                  % (n, amp, a, b, a - b))


def test_monotone():
    print("(3) int W log w^{[n]} >= int W log w - max W   (max W = 32/27)")
    mn = np.inf
    for trial in range(200):
        n = int(rng.integers(3, 40))
        alpha = rng.uniform(0, 0.95, n) * np.exp(2j * np.pi * rng.uniform(0, 1, n))
        full = spectral_circle(alpha, 2 ** 13)
        for r in range(0, n):
            mn = min(mn, spectral_circle(alpha[:r], 2 ** 12) - full)
    print("   min over 200 random sequences and all n of the difference: %.4f (bound -%.4f)"
          % (mn, 32 / 27))


if __name__ == "__main__":
    test_jacobi()
    test_circle()
    test_monotone()
