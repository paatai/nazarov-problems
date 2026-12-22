# Curated by Paata Ivanisvili
# Audit of constructor_A3.md: (1) (I) against the Santalo deficit D(K) = log(kappa_n^2/(|K||K^o|)) for smooth and non-smooth bodies of revolution in R^n; (2) the linearized family f h^(n+1) = c (h |K cap u^perp|)^q.
import numpy as np
from quadratic_form import Body, lam
print('(1) quotient of (I) and D(K)/(16 n), smooth bodies, amplitude 1e-3')
for n in (3, 4, 6, 10):
    out = []
    for coef in ({4: 1e-3}, {6: 1e-3}, {10: 5e-4}, {4: 3e-4, 6: -1e-3, 14: 1e-4}):
        B = Body(n, coef); b = np.arccos(B.x); D = -np.log(np.sum(B.W*np.exp(n*B.phi(B.x)))*np.sum(B.W*np.exp(-n*B.logh(b)))); out.append(16*n*B.diff()/D)
    print('n = %2d: %s' % (n, ' '.join('%.2f' % v for v in out)))
print('    non-smooth: unit ball without two caps of radius eps, and convex hull of the ball and two points +-1/cos(eps)')
from numpy.polynomial.legendre import leggauss
from scipy.special import roots_gegenbauer, roots_chebyt
def pieces(cuts, m=200):
    x, w = leggauss(m); X, V = [], []
    for a, b in zip(cuts[:-1], cuts[1:]): X.append(a + (b - a)*(x + 1)/2); V.append(w*(b - a)/2)
    return np.concatenate(X), np.concatenate(V)
for n in (3, 4, 6, 10):
    for eps in (.4, .2, .1):
        z, g = roots_chebyt(4000) if n == 3 else roots_gegenbauer(4000, (n - 3)/2); g = g/g.sum()
        for name in ('caps', 'hull'):
            ce = np.cos(eps); fold = lambda b: np.minimum(b, np.pi - b)
            if name == 'caps': lr = lambda b: np.where(fold(b) < eps, np.log(ce) - np.log(np.cos(np.minimum(fold(b), 1.5))), 0.); lh = lambda b: np.where(fold(b) < eps, np.log(np.cos(eps - np.minimum(fold(b), eps))), 0.)
            else: lh = lambda b: np.where(fold(b) < eps, np.log(np.cos(np.minimum(fold(b), 1.5))) - np.log(ce), 0.); lr = lambda b: np.where(fold(b) < eps, -np.log(np.cos(eps - np.minimum(fold(b), eps))), 0.)
            nor = (lambda b: np.where(b < eps, 0., b)) if name == 'caps' else (lambda b: np.where(b < eps, eps, b))        # normal angle at the boundary point with polar angle b (upper half)
            w = lambda c: lh(c) + np.log(np.exp((n - 1)*lr(np.arccos(np.clip(np.sin(c)[:, None]*z[None, :], -1, 1))))@g)
            b, V = pieces([0, eps, 2*eps, np.pi/2 - eps, np.pi/2]); V = V*np.sin(b)**(n - 2); V /= V.sum(); a1 = np.exp(-n*lh(b))*V; a2 = np.exp(n*lr(b))*V
            I = np.sum(a1*w(b))/a1.sum() - np.sum(a2*w(nor(b)))/a2.sum(); D = -np.log(a1.sum()*a2.sum()); print('n = %2d %s eps %.1f: (I) = %.3e, (I)/(D(K)/(16n)) = %.2f' % (n, name, eps, I, 16*n*I/D), end=' | ' if name == 'caps' else '\n')
print('(2) linearized equation: (2n - L_k) = q (1 + m_k); critical q for k = 4, 6, 8, 10 (all negative, so no q >= 0 is critical)')
for n in (3, 4, 6, 10): print('n = %2d:' % n, ['%.1f' % ((2*n - k*(k + n - 2))/(1 + (n - 1)*lam(n, k))) for k in (4, 6, 8, 10)])
