# independent checks of the numerical statements that audit 1 adds
from math import pi, gamma, sqrt
import numpy as np
from scipy.special import jv, eval_legendre
from scipy.optimize import brentq
from numpy.polynomial import legendre as L


def jz(nu):                                                   # first positive zero of J_nu
    x = np.linspace(nu + 1e-9 if nu > 0 else 1e-9, nu + 3 * nu ** (1 / 3) + 3, 4001); y = jv(nu, x)
    k = np.nonzero(y[:-1] * y[1:] < 0)[0][0]
    return brentq(lambda z: jv(nu, z), x[k], x[k + 1])


# (a) leading constants on S^d: components j^-(d-1), domains |S^d|/(omega_d j^d); quotient = j omega_d/|S^d|
om = lambda d: pi ** (d / 2) / gamma(d / 2 + 1)
S = lambda d: 2 * pi ** ((d + 1) / 2) / gamma((d + 1) / 2)
q = {d: jz(d / 2 - 1) * om(d) / S(d) for d in range(2, 121)}
print('quotient components/domains:', {d: round(q[d], 4) for d in (2, 3, 6, 11, 12, 13, 14, 30, 120)})
print('smaller than 1 exactly for d in', [d for d in q if q[d] < 1], '; increasing:', all(q[d] < q[d + 1] for d in range(2, 120)))
# for d >= 3: j_{nu,1} > nu and omega_d/|S^d| = Gamma((d+1)/2)/(2 sqrt(pi) Gamma(d/2+1)) >= 1/(2 sqrt(pi) sqrt(d/2+1/2)) (log-convexity), so q -> infinity
print('lower bound for q at d = 30, 100, 1000:', [round((d / 2 - 1) / (2 * sqrt(pi) * sqrt(d / 2 + .5)), 3) for d in (30, 100, 1000)])
# (b) Theorem 1 against (n-1)(n-3)+3
bad = []
for n in range(2, 401):
    x = L.leggauss(n)[0].max(); s = sqrt(1 - x * x)
    b = n / s if n % 2 == 0 else 1 + (n - 1) / s
    b = int(b); b -= (b - n) % 2                              # N = n mod 2 for the nonsingular maximiser
    raw = n / s if n % 2 == 0 else 1 + (n - 1) / s
    ley = (n - 1) * (n - 3) + 3
    if n <= 9: print(n, 'Theorem 1: %.3f, with parity %d; stated in the thesis: %d; n(n+1)/2 = %g; M_n = %d' % (raw, b, ley, n * (n + 1) / 2, n * (n + 2) // 2 if n % 2 == 0 else (n + 1) ** 2 // 2))
    if n >= 5 and not raw < ley: bad.append(n)
print('n in [5,400] for which Theorem 1 is not better:', bad)
# (c) thesis bound for D against M_n
M = lambda n: n * (n + 2) // 2 if n % 2 == 0 else (n + 1) ** 2 // 2
print('(n-1)(n-3)+4 < M_n for n in', [n for n in range(2, 60) if (n - 1) * (n - 3) + 4 < M(n)])
H = lambda n: n * n - 3 * n + (4 if n % 2 == 0 else 3) + 1
print('Harnack + 1 < M_n for n in', [n for n in range(2, 60) if H(n) < M(n)])
# (d) the counting step in the thesis: N = 2 l q - 2 arcs of length 2 pi q/N > pi/l, every point covered at most q times, N > 2(l-1)q if q >= 2
from fractions import Fraction as F
for l in range(4, 12):
    for q_ in range(1, 5):
        N = 2 * l * q_ - 2; len_ = F(2 * q_, N)
        assert len_ > F(1, l) and (N > 2 * (l - 1) * q_) == (q_ >= 2)
        pts = [F(2 * i, N) + e for i in range(N) for e in (F(0), F(1, 10 ** 9))]   # half-open arcs [2i/N, 2i/N + len)
        assert max(sum(1 for i in range(N) if (p - F(2 * i, N)) % 2 < len_) for p in pts) == q_
print('arcs: 2lq-2 arcs longer than pi/l with covering number q exist for l = 4..11, q = 1..4; more than 2(l-1)q for q >= 2')
print('largest q in the thesis: even l: (l-2)/2 ->', {l: (l - 2) // 2 for l in (4, 6, 8)}, '; odd l: (l-3)/2 ->', {l: (l - 3) // 2 for l in (5, 7, 9)})
