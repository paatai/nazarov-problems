"""Slab + atom candidates for the 1D problem (kernel k(t)=sign(t)|t|^-beta).

Period 1.  nu = rho(t) dt on [-l,l] + b*delta_{1/2}, periodised.  rho even, rho(t)=sum_j c_j (1-u^2)^{beta/2} u^{2j},
u=t/l ("regular" endpoint behaviour, so (H1) holds).  By symmetry the periodic field
F(t)=int Phi(t-tau) rho(tau) dtau + b Phi(t-1/2) is odd, vanishes at the atoms, and nu is reflectionless iff F=0 on (-l,l)
(Lemma 2.2).  Phi(x)=zeta(beta,x)-zeta(beta,1-x) on (0,1) is the symmetric periodic sum of k.
We solve F(l x_i)=0 by least squares, then check residuals at other points and the sign of rho.
"""
import sys
import numpy as np
import mpmath as mp
from scipy.integrate import quad

mp.mp.dps = 20


def phi_reg(x, beta):
    # sum_{m!=0} k(x+m) (symmetric) for |x|<1, = zeta(beta,1+x)-zeta(beta,1-x)
    return float(mp.zeta(beta, 1 + x) - mp.zeta(beta, 1 - x))


def phi_full(x, beta):
    x = x - np.floor(x)
    if x == 0.0:
        return 0.0
    return float(mp.zeta(beta, x) - mp.zeta(beta, 1 - x))


def self_field(x, j, beta):
    """int_{-1}^{1} k(x-v)(1-v^2)^{beta/2} v^{2j} dv for x in (-1,1)."""
    a, _ = quad(lambda v: (1 - v) ** (beta / 2) * v ** (2 * j), -1, x, weight='alg', wvar=(beta / 2, -beta),
                epsabs=1e-13, epsrel=1e-12, limit=200)
    b, _ = quad(lambda v: (1 + v) ** (beta / 2) * v ** (2 * j), x, 1, weight='alg', wvar=(-beta, beta / 2),
                epsabs=1e-13, epsrel=1e-12, limit=200)
    return a - b


def reg_field(t, l, j, beta):
    """int_{-l}^{l} Phi_reg(t-tau) (1-u^2)^{beta/2} u^{2j} dtau, u=tau/l."""
    f = lambda u: phi_reg(t - l * u, beta) * u ** (2 * j)
    val, _ = quad(f, -1, 1, weight='alg', wvar=(beta / 2, beta / 2), epsabs=1e-12, epsrel=1e-10, limit=200)
    return l * val


def columns(t, l, n, beta):
    x = t / l
    return np.array([l ** (1 - beta) * self_field(x, j, beta) + reg_field(t, l, j, beta) for j in range(n + 1)])


def solve(beta, l, n, b=1.0, verbose=True):
    m = 2 * n + 2
    xs = np.cos(np.pi * (np.arange(m) + 0.5) / (2 * m))  # in (0,1), clustered at 1
    A = np.array([columns(l * x, l, n, beta) for x in xs])
    rhs = -b * np.array([phi_full(l * x - 0.5, beta) for x in xs])
    c, *_ = np.linalg.lstsq(A, rhs, rcond=None)
    # validation at other points
    xv = np.linspace(0.03, 0.99, 13)
    Av = np.array([columns(l * x, l, n, beta) for x in xv])
    res = Av @ c + b * np.array([phi_full(l * x - 0.5, beta) for x in xv])
    scale = np.max(np.abs(b * np.array([phi_full(l * x - 0.5, beta) for x in xv])))
    u = np.linspace(0, 1, 401)[:-1]
    poly = sum(c[j] * u ** (2 * j) for j in range(n + 1))  # rho/(1-u^2)^{beta/2}
    mass = l * sum(c[j] * float(mp.beta(j + 0.5, beta / 2 + 1)) for j in range(n + 1))
    if verbose:
        print(f"beta={beta} l={l} n={n}: coeffs={np.array2string(c, precision=6)}")
        print(f"   max|residual|/max|rhs| = {np.max(np.abs(res)) / scale:.2e};  min of rho/(1-u^2)^(b/2) on [0,1) = "
              f"{poly.min():.6f} (at u={u[np.argmin(poly)]:.3f}); slab mass = {mass:.6f}, atom weight b = {b}")
    return c, np.max(np.abs(res)) / scale, poly.min(), mass


if __name__ == "__main__":
    # linearity check of the free field of (1-v^2)^{beta/2}
    for beta in (0.3, 0.5, 0.8):
        vals = [self_field(x, 0, beta) / x for x in (0.1, 0.4, 0.7, 0.95)]
        print(f"beta={beta}: field of (1-v^2)^(beta/2) divided by x:", np.array2string(np.array(vals), precision=10))
    for beta in (0.3, 0.5, 0.8):
        for l in (0.05, 0.2, 0.35, 0.45):
            for n in (3, 6):
                solve(beta, l, n)
