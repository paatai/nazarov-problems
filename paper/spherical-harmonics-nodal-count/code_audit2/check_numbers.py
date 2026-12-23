# Independent numerical checks for paper audit 2 (evidence only).
import numpy as np
from mpmath import mp, mpf, quad, sin, asin, sqrt, log, pi, findroot, besseljzero, besseli, legendre, cosh, cos
from scipy.special import eval_legendre, lpmv
from scipy.optimize import brentq

mp.dps = 25
print('(1) constants')
pos = lambda x: sqrt(x) if x > 0 else mpf(0)            # rounding at the zero of the integrand
Phi = lambda x: quad(lambda t: pos(1 / (4 * sin(t) ** 2) - 1), [x, 0.2, 0.4, pi / 6])
ts = findroot(lambda x: Phi(x) - log(2), (mpf('0.09'), mpf('0.11')), solver='anderson')
print('  theta_* =', mp.nstr(ts, 12), ' arcsin(1/28) =', mp.nstr(asin(mpf(1) / 28), 12), ' Phi(1/27) =', mp.nstr(Phi(mpf(1) / 27), 8), ' log 2 =', mp.nstr(log(2), 8))
cs = {}
for s in range(1, 40, 2):
    a = asin(mpf(1) / (4 * s))
    if a < ts:
        cs[s] = quad(lambda t: pos(1 - 1 / (16 * s * s * sin(t) ** 2)), [a, a + (ts - a) / 50, ts]) / (2 * pi * s)
print('  s = 1 excluded: arcsin(1/4) =', mp.nstr(asin(mpf(1) / 4), 6), '> theta_*')
print('  gain for s = 3,5,7,9,11,13:', [mp.nstr(cs[s], 9) for s in (3, 5, 7, 9, 11, 13)], ' best s =', max(cs, key=cs.get))
j01 = besseljzero(0, 1)
print('  1/j01 =', mp.nstr(1 / j01, 10), ' 4/j01^2 =', mp.nstr(4 / j01 ** 2, 8), ' limit of n sin(theta_n):', end=' ')


def theta(n):
    f = lambda t: eval_legendre(n, np.cos(t))
    return brentq(f, 1.5 / n if n > 1 else 1.0, 2.9 / n if n > 2 else 1.6)


print([round(n * np.sin(theta(n)), 6) for n in (10, 100, 1000)])
print('(2) Theorem 3(b): min over 2 <= n <= 400 of sin(theta_n)(n+1)/2 =', round(min(np.sin(theta(n)) * (n + 1) / 2 for n in range(2, 401)), 6), '(must exceed 1)')
print('    bounds of Theorem 1 for n = 1..6:', [round(n / np.sin(theta(n)), 4) for n in range(1, 7)], ' odd version:', [round(1 + (n - 1) / np.sin(theta(n)), 4) for n in range(1, 7)])

print('(3) Lemma 8.2, amplitude: smallest quotient |p_j|/(alpha_j/nu |sin psi|) = R(pi/2) nu / alpha_j over 1 <= j <= n; must be >= 1. Printed: the minimum over j')
for n in (2, 3, 4, 5, 12, 30, 60, 85):
    nu, worst = n + .5, (9e9, None)
    th = np.linspace(1e-3, np.pi / 2, 20001)
    for j in range(1, n + 1):
        y = lpmv(j, n, np.cos(th))
        M = np.abs(y).max()
        h = 1e-4
        u = lambda t: np.sqrt(np.sin(t)) * lpmv(j, n, np.cos(t)) / M
        u0, u1 = u(np.pi / 2), (u(np.pi / 2 + h) - u(np.pi / 2 - h)) / (2 * h)
        mu = np.sqrt(j * j - .25) / nu
        R = np.sqrt(u0 ** 2 + u1 ** 2 / (nu ** 2 * (1 - mu ** 2)))
        worst = min(worst, (R * nu / (2 / np.pi * np.sqrt(mu)), j))
    print('    n = %3d: %.3f at j = %d' % (n, *worst))
