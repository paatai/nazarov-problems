# Curated by Paata Ivanisvili
# Evidence only; no proof depends on this file.
# beta(t,c) = B^(sigma)_0(y,z) (|y||z|)^sigma, t = log(|y|/|z|), c = cosine of the angle at 0 (formulas without cancellation for t < 1 and t >= 1);  h(c) = (1-c^2)^(-a/2), a = s-sigma.
# (1) The multipliers hat beta_l(tau) = 2 pi b_l^(sigma)(tau) by quadrature: sign for sigma <= 3 (import (I3)), and the multipliers of beta*h, which should be >= those of beta.
# (2) Proposition 4: int int beta h psi = 2(sigma-1) int int g psi with g = c h, psi from Phi = S_a (no positivity needed): the permutation invariance used in the proof.
import numpy as np
from math import gamma, pi
from scipy.special import eval_gegenbauer, eval_chebyt
print('Curated by Paata Ivanisvili')
gx, gw = np.polynomial.legendre.leggauss(24)
def graded(L, K=34, q=.5):                       # nodes on (0,L), graded towards 0
    P, W = [], []
    for k in range(K):
        a, b = L * q ** (k + 1), L * q ** k; P.append((a + b) / 2 + (b - a) / 2 * gx); W.append((b - a) / 2 * gw)
    return np.concatenate(P), np.concatenate(W)
th1, wt1 = graded(pi / 2); TH = np.concatenate([th1, pi - th1]); WT = np.concatenate([wt1, wt1]); H1 = np.concatenate([2 * np.sin(th1 / 2) ** 2, 2 * np.cos(th1 / 2) ** 2]); C = np.concatenate([np.cos(th1), -np.cos(th1)]); SN = np.concatenate([np.sin(th1), np.sin(th1)])
t1, w1 = graded(1.0); tb = np.concatenate([(k + (gx + 1) / 2) for k in range(1, 34)]); wb = np.tile(gw / 2, 33); T = np.concatenate([t1, tb]); WW = np.concatenate([w1, wb])
def beta(sg):
    # p = 1, q = rho = e^(-t), r^2 = (1-rho)^2 + 2 rho (1-c).  beta = rho^sg [ (r^(1-sg)-rho^(1-sg)) + rho^(-sg-1)(r^(1-sg)-1) ] + (sg-1) r^(-sg-1) [ rho^sg (1-rho c) + rho - c ]
    rho = np.exp(-T)[:, None]; m = -np.expm1(-T)[:, None]; h1 = H1[None, :]; r2 = m ** 2 + 2 * rho * h1; r = np.sqrt(r2)
    near = r ** (1 - sg) * (rho ** sg + 1 / rho) - rho - 1 / rho + (sg - 1) * r ** (-sg - 1) * (np.expm1(-sg * T)[:, None] * m + (1 + rho ** (sg + 1)) * h1)
    c = 1 - h1
    far = rho ** sg * r ** (1 - sg) - rho + np.expm1((1 - sg) / 2 * np.log1p(np.maximum(rho ** 2 - 2 * rho * c, -.999))) / rho + (sg - 1) * r ** (-sg - 1) * (rho ** sg * (1 - rho * c) + rho - c)
    return np.where(T[:, None] < 1, near, far)
def P(l, d): return eval_chebyt(l, C) if d == 2 else eval_gegenbauer(l, d / 2 - 1, C) / eval_gegenbauer(l, d / 2 - 1, 1.0)
A = lambda n: 2 * pi ** (n / 2) / gamma(n / 2)     # area of the unit sphere of R^n
def hat(F, l, tau, d): return 2 * A(d - 1) * np.einsum('i,j,ij', WW * np.cos(tau * T), WT * SN ** (d - 2) * P(l, d), F)
print('(1) hat beta_l(tau) for beta, and for beta*h;   tau = 0, 0.3, 1, 3, 8')
for d, sg, s in [(4, 2.0, 3.5), (6, 3.0, 5.4), (9, 3.0, 7.5), (9, 1.4, 6.2)]:
    be = beta(sg); h = SN ** -(s - sg)
    for l in range(0, 6):
        v = [hat(be, l, t, d) for t in (0, .3, 1, 3, 8)]; w = [hat(be * h, l, t, d) for t in (0, .3, 1, 3, 8)]
        print('   d=%d sigma=%.1f s=%.1f l=%d  ' % (d, sg, s, l) + ' '.join('%9.2e' % x for x in v) + '  |  ' + ' '.join('%9.2e' % x for x in w) + '   %s' % (min(np.array(w) - np.array(v)) >= -1e-6))
print('(2) int int beta h psi,  2(sigma-1) int int g psi,  int int |beta| h |psi|')
def psi(ab, dd):
    r2 = 4 * np.sinh(T / 2)[:, None] ** 2 + 2 * H1[None, :]; e = np.exp(T)[:, None]; out = 0      # P = e^t, Q = e^(-t), R = 2cosh t - 2c
    from itertools import permutations
    for x in set(permutations(ab)): out = out + e ** (-x[0] + x[1]) * r2 ** -x[2]
    return out
for d, s, sg, ab in [(4, 3.5, 2.0, (.1, .2, .2)), (6, 4.4, 3.0, (.7, .5, .4)), (6, 3.8, 1.5, (1.0, .9, .3)), (9, 7.5, 3.0, (.7, .7, .1)), (5, 2.7, 2.7, (1.1, 1.1, .1))]:
    be = beta(sg); a = s - sg; h = SN ** -a; ps = psi(ab, d); w = WT * SN ** (d - 2)
    I = lambda F: 2 * A(d - 1) * np.einsum('i,j,ij', WW, w, F)      # even in t after symmetrization over a
    print('   d=%d s=%.1f sigma=%.1f a=%s   %.8f   %.8f   %.4f' % (d, s, sg, ab, I(be * h * ps), 2 * (sg - 1) * I(C * h * ps), I(abs(be) * h * ps)))
