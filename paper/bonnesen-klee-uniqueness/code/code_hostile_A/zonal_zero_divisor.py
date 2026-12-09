"""Hostile audit, Prop. 6.4(b): do zonal zero divisors of finite smoothness exist?

For zonal odd a = g_a(<.,e>), b = g_b(<.,e>) with alpha = g_a', beta = g_b' (even functions on [-1,1]),
    B(a,b)(u) = 2 pi s^2 Cov(alpha(rho X), beta(rho X)),  s = <u,e>, rho = sqrt(1-s^2), X = cos(Theta) (arcsine law).
So B(a,b) == 0 iff Cov(alpha(rho X), beta(rho X)) = 0 for all rho in (0,1).

Ansatz: beta an even polynomial; alpha = const + alpha_t with alpha_t supported in rho0 <= |y| <= 1,
alpha_t(y) = (y - rho0)_+^gamma p(y), p a polynomial.  For rho > rho0 the condition is the Volterra-type equation
    int_{rho0}^{rho} alpha_t(y) (beta(y) - m_beta(rho)) (rho^2 - y^2)^{-1/2} dy = 0,   m_beta(rho) = E beta(rho X).
Local analysis at rho0 (D = beta - m_beta, D(rho0) = 0, s1 = beta'(rho0), s2 = m_beta'(rho0)):
    s2/s1 = (gamma+1)/(gamma+3/2),   so gamma > 0 iff s2/s1 in (2/3, 1).
If a solution exists, a is C^{1+floor(gamma)} but not smoother at |<theta,e>| = rho0, b is a zonal spherical polynomial,
and phi = (a+b)/2, psi = (b-a)/2 are analytic near the equator (alpha is constant for |y| < rho0) with V_phi = V_psi.

The script: picks beta (3 even monomials) with a simple zero of D at rho0 and prescribed ratio s2/s1; solves for p by
least squares (Gauss-Jacobi quadrature, exact singular weights); reports the smallest singular value vs. the polynomial
degree N (spectral decay = evidence of an exact solution), a control run with a wrong exponent, and the maximal
correlation |corr(alpha(rho X), beta(rho X))| over rho, computed by an independent adaptive quadrature.
Run: nice -n 10 python3 zonal_zero_divisor.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.special import roots_jacobi, comb, eval_chebyt
from scipy.integrate import quad

c = np.array([comb(2 * n, n, exact=True) / 4.0**n for n in range(40)])   # E X^{2n}, arcsine law


def make_beta(rho0, r, J=3):
    """even polynomial beta = sum_{j=1}^J b_j y^{2j} with D(rho0) = 0 and m_beta'(rho0) = r beta'(rho0)."""
    js = np.arange(1, J + 1)
    row1 = (1 - c[js]) * rho0**(2 * js)                       # D(rho0)
    row2 = 2 * js * rho0**(2 * js - 1) * (c[js] - r)           # s2 - r s1
    A = np.vstack([row1, row2])
    _, _, Vt = np.linalg.svd(A)
    b = Vt[-1]
    b = b / np.max(np.abs(b))
    return js, b


def beta_f(js, b, y):
    return np.sum(b[None, :] * np.asarray(y)[..., None]**(2 * js[None, :]), -1)


def mbeta_f(js, b, rho):
    return np.sum(b[None, :] * c[js][None, :] * np.asarray(rho)[..., None]**(2 * js[None, :]), -1)


def system(js, b, rho0, gamma, N, M=None, nq=80):
    """rows: collocation rho_i in (rho0, 1]; columns: basis functions (y-rho0)^gamma T_n(t(y)), n = 0..N.
    Entry = int_0^1 w^gamma (1-w)^{-1/2} T_n(t(y)) (beta(y) - m_beta(rho)) (rho+y)^{-1/2} dw, y = rho0 + (rho-rho0) w
    (the common factor (rho - rho0)^{gamma+1/2} is dropped)."""
    M = M or 3 * (N + 1)
    k = np.arange(M)
    rhos = rho0 + (1 - rho0) * (1 - np.cos(np.pi * (k + 0.5) / M)) / 2
    x, wq = roots_jacobi(nq, -0.5, gamma)
    w = (1 + x) / 2
    wq = wq * 2.0**(-gamma - 0.5)
    S = np.zeros((M, N + 1))
    for i, rho in enumerate(rhos):
        y = rho0 + (rho - rho0) * w
        t = 2 * (y - rho0) / (1 - rho0) - 1
        common = wq * (beta_f(js, b, y) - mbeta_f(js, b, rho)) / np.sqrt(rho + y)
        for n in range(N + 1):
            S[i, n] = np.sum(common * eval_chebyt(n, t))
    return rhos, S


def solve(js, b, rho0, gamma, N):
    rhos, S = system(js, b, rho0, gamma, N)
    colnorm = np.linalg.norm(S, axis=0)
    U, sv, Vt = np.linalg.svd(S, full_matrices=False)
    return sv[-1] / sv[0], Vt[-1]


def alpha_t(y, p, rho0, gamma):
    y = np.asarray(y, float)
    out = np.zeros_like(y)
    m = y > rho0
    t = 2 * (y[m] - rho0) / (1 - rho0) - 1
    out[m] = (y[m] - rho0)**gamma * sum(p[n] * eval_chebyt(n, t) for n in range(len(p)))
    return out


def corr_check(js, b, p, rho0, gamma, rhos):
    """independent check: E over Theta uniform of alpha(rho cos Theta) etc. by adaptive quadrature in Theta."""
    res = []
    for rho in rhos:
        fa = lambda th: alpha_t(np.array([abs(rho * np.cos(th))]), p, rho0, gamma)[0]
        fb = lambda th: beta_f(js, b, np.array([rho * np.cos(th)]))[0]
        pts = [np.arccos(min(1.0, rho0 / rho))] if rho > rho0 else None
        Ea = quad(fa, 0, np.pi / 2, points=pts, limit=200, epsabs=1e-14, epsrel=1e-13)[0] * 2 / np.pi
        Eb = quad(fb, 0, np.pi / 2, limit=200, epsabs=1e-14, epsrel=1e-13)[0] * 2 / np.pi
        Eab = quad(lambda th: fa(th) * fb(th), 0, np.pi / 2, points=pts, limit=200, epsabs=1e-15, epsrel=1e-13)[0] * 2 / np.pi
        Eaa = quad(lambda th: fa(th)**2, 0, np.pi / 2, points=pts, limit=200, epsabs=1e-15, epsrel=1e-13)[0] * 2 / np.pi
        Ebb = quad(lambda th: fb(th)**2, 0, np.pi / 2, limit=200, epsabs=1e-15, epsrel=1e-13)[0] * 2 / np.pi
        cov = Eab - Ea * Eb
        va, vb = Eaa - Ea**2, Ebb - Eb**2
        res.append((rho, cov, cov / np.sqrt(max(va, 1e-300) * max(vb, 1e-300)) if va > 0 else 0.0))
    return res


def run(rho0, r, Ns=(4, 8, 12, 16, 20, 24, 28)):
    gamma = (1.5 * r - 1) / (1 - r)
    js, b = make_beta(rho0, r)
    rr = np.linspace(1e-3, 1, 4001)
    D = beta_f(js, b, rr) - mbeta_f(js, b, rr)
    zeros = rr[1:][np.sign(D[1:]) != np.sign(D[:-1])]
    print(f"rho0 = {rho0}, s2/s1 = {r}, gamma = {gamma:.4f}; beta coefficients (y^2, y^4, y^6) = {np.round(b, 6)}; "
          f"sign changes of D = beta - m_beta in (0,1]: {np.round(zeros, 4)}")
    for g, label in ((gamma, "correct gamma"), (gamma + 0.37, "control gamma+0.37")):
        out = []
        for N in Ns:
            s, p = solve(js, b, rho0, g, N)
            out.append(f"N={N}: {s:.2e}")
        print(f"   {label}: smallest/largest singular value: " + ", ".join(out))
    s, p = solve(js, b, rho0, gamma, Ns[-1])
    yy = np.linspace(rho0, 1, 2001)
    at = alpha_t(yy, p, rho0, gamma)
    p = p / np.max(np.abs(at))
    at = at / np.max(np.abs(at))
    sgn = np.sign(at[np.argmax(np.abs(at))])
    print(f"   alpha_t on [rho0,1]: max |alpha_t| = 1, number of sign changes = {int(np.sum(np.diff(np.sign(at[1:])) != 0))}, "
          f"alpha_t(1) = {at[-1]:+.4f}")
    rhos = np.concatenate([np.linspace(rho0 + 0.01, 1.0, 12)])
    cc = corr_check(js, b, p, rho0, gamma, rhos)
    print("   independent quadrature, (rho, Cov, corr): " + "; ".join(f"({x:.3f}, {y:+.1e}, {z:+.1e})" for x, y, z in cc))
    return js, b, p, gamma


if __name__ == "__main__":
    np.set_printoptions(linewidth=200)
    results = {}
    for rho0, r in ((0.6, 0.85), (0.5, 0.9), (0.7, 0.95)):
        results[(rho0, r)] = run(rho0, r)
        print(flush=True)
    np.save("/tmp/zonal_solutions.npy", np.array([[k[0], k[1], *v[1], v[3], *v[2]] for k, v in results.items()], dtype=object),
            allow_pickle=True)
