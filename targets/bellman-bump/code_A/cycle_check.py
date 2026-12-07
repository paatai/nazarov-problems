"""Theorem B (threshold K): self-similar cycle of points; exact checks and the constant rho(K).

Points (u normalised to 1 at X; g_mu(u,v,L,A) = (mu u, v/mu, L, A)):
  X    = (1, s, K s, 1)
  J_L  = g_lam X
  Y_i  = (2^i (2-lam), 2^i (2-1/lam) s, 2^i (K-2a) s, 2^i (1-2a)),  i = 0..d   (Y_0 = J_R, Y_d = E)
  Z_i  = (0, 0, 0, 0)  (empty child of Y_i; with beta = 2 the v-coordinate of the empty child is 0)
  E_L  = g_kappa X,  kappa = 2^(d+1) (2-lam);   E_R = (0, 2 v_E - s/kappa, 0, 0)
Relations: X = (J_L + Y_0)/2 + a e(X);  Y_i = (Y_{i+1} + Z_i)/2;  E = (E_L + E_R)/2 + a_E e(E),
with e(x) = (0,0,uv,1).  Per-cycle gain per unit u-mass:
  G/s = a (cK - d1 (K - a/2)) - ((2-lam)/2) d1 a_E ((2^d (K-1) + alpha)/2 + K/4).
"""
from fractions import Fraction as Fr
import itertools, math


def params(K, d, lam):
    q = (2 - lam) * (2 - 1 / lam)
    aE = (K - 1) * (2 ** d - Fr(1, 2)) / (4 ** d * q - 1)
    alpha = Fr(1, 2) + aE
    a = (1 - alpha / 2 ** d) / 2
    return q, aE, alpha, a


def check_exact(K, d, lam, s=Fr(1, 10 ** 6)):
    q, aE, alpha, a = params(K, d, lam)
    assert 0 <= aE <= Fr(1, 2) and 0 < a < 1, (aE, a)
    e = lambda x: (0, 0, x[0] * x[1], 1)
    g = lambda mu, x: (mu * x[0], x[1] / mu, x[2], x[3])
    add = lambda x, y: tuple(p + r for p, r in zip(x, y))
    half = lambda x: tuple(p / 2 for p in x)
    scal = lambda c, x: tuple(c * p for p in x)
    X = (Fr(1), s, K * s, Fr(1))
    JL = g(lam, X)
    Y = [(2 ** i * (2 - lam), 2 ** i * (2 - 1 / lam) * s, 2 ** i * (K - 2 * a) * s, 2 ** i * (1 - 2 * a))
         for i in range(d + 1)]
    Z = (Fr(0), Fr(0), Fr(0), Fr(0))
    E = Y[d]
    kappa = 2 ** (d + 1) * (2 - lam)
    EL = g(kappa, X)
    ER = (Fr(0), 2 * E[1] - s / kappa, Fr(0), Fr(0))
    ok = True
    ok &= X == add(half(add(JL, Y[0])), scal(a, e(X)))
    for i in range(d):
        ok &= Y[i] == half(add(Y[i + 1], Z))
    ok &= E == add(half(add(EL, ER)), scal(aE, e(E)))
    ok &= ER[1] >= 0 and all(0 <= p[3] <= 1 for p in [X, JL, EL, ER, Z] + Y)
    # products (and the factor-2 bound for segments) relative to s
    prods = [p[0] * p[1] / s for p in [X, JL, EL, ER] + Y]
    sE = E[0] * E[1]
    ok &= aE * sE == (2 ** d * (K - 1) + alpha - K / 2) * s
    return ok, float(max(prods)), (q, aE, alpha, a)


def rho(K, d, lam):
    q, aE, alpha, a = params(K, d, lam)
    if not (0 <= aE <= 0.5):
        return None
    pen = (2 - lam) / 2 * aE * ((2 ** d * (K - 1) + alpha) / 2 + K / 4)
    return a * K / (a * (K - a / 2) + pen)


if __name__ == '__main__':
    for K, d, lam in [(Fr(3, 2), 3, Fr(1)), (Fr(2), 5, Fr(3, 2)), (Fr(3), 6, Fr(7, 4)), (Fr(1), 2, Fr(1))]:
        ok, mp, (q, aE, alpha, a) = check_exact(K, d, lam)
        print(f'K={K} d={d} lam={lam}: relations exact={ok}; max product/s={mp:.3f}; a={float(a):.4f} a_E={float(aE):.4f}'
              f' rho={float(rho(K, d, lam)):.4f}')
    print('\nbest rho over d<=30, lam in (1/2,2) grid, versus 2K/(K^2+1/2) (lam=1, d->inf) and 3K/(K+1/2)^2 (lam->2):')
    for K in [1, 1.25, 1.5, 1.707, 1.866, 2, 2.5, 3, 4, 6, 10, 20]:
        best = (0, None)
        for d in range(1, 31):
            for lam in [0.5 + 1.5 * j / 600 for j in range(1, 600)]:
                r = rho(K, d, lam)
                if r is not None and r > best[0]:
                    best = (r, (d, round(lam, 4)))
        print(f'K={K:6.3f}  best rho={best[0]:.4f} at (d,lam)={best[1]}   2K/(K^2+.5)={2*K/(K*K+.5):.4f}'
              f'   3K/(K+.5)^2={3*K/(K+.5)**2:.4f}')
