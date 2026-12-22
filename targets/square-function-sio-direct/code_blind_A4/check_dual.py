"""Numerical checks for the dual kernel B* of Theorem 1 (double precision).  B* is computed from the multipliers (5.3)
and, where the exponents allow it, independently from star integrals."""
import numpy as np
from scipy.special import loggamma, gamma
from dual_lib import *

T = (0.3, 1.0, 2.1); P, Q, R = T
perms = ((P, Q, R), (P, R, Q), (Q, R, P))
print('Triangle (P,Q,R) = (0.3, 1, 2.1)')

print('\n0. The formula for b_l(tau) reproduces the kernel itself')
N = nullform(-2., -2., -1.)
for name, B, d, k in (('null form of (PQ)^-2 R^-1, kappa=5, d=7', N, 7, 5.), ('p_5, d=7', ps_terms(5.), 7, 5.)):
    print('   %-42s direct %.10e  multipliers %.10e' % (name, value(B, P, Q, R), kernel(B, d, k, P, Q, R, dual=False)))

print('\n1. Null forms: B* from the multipliers (5.3) and from star integrals; (A1) = cyclic sum 0')
for B, d, k, name in ((N, 7, 5., '(PQ)^-2 R^-1, kappa=5, d=7, s=2'),
                      (nullform(-1.25, -1.25, -1.1), 6, 3.6, '(PQ)^-1.25 R^-1.1, kappa=3.6, d=6, s=2.4'),
                      (nullform(-1.6, -1.2, -1.4), 6, 4.2, '(P^-1.6 Q^-1.2) symmetrised, R^-1.4, kappa=4.2, d=6, s=1.8')):
    print('   null form of', name); v = []
    for t in perms:
        m, st = kernel(B, d, k, *t), star_kernel(B, d, *t); v.append(m)
        print('      B*%-16s multipliers % .11e  star integrals % .11e' % (t, m, st))
    print('      cyclic sum %.1e (sum of absolute values %.1e)' % (sum(v), sum(map(abs, v))))

print('\n2. The kernel of Section 7:  B = (P+Q)S/(4P^2Q^2R^2) - 1/(PQR), kappa=3, s=d-3; cyclic sum of B* against c^2 p_s')
B3 = [(0.5, -1., 0., -2.), (-0.5, 1., -2., -2.), (1.0, -2., 0., -1.), (-0.5, -1., -2., 0.)]
assert abs(value(B3, P, Q, R)-((P+Q)*(2*P*Q+2*P*R+2*Q*R-P*P-Q*Q-R*R)/(4*P*P*Q*Q*R*R)-1/(P*Q*R))) < 1e-12
def closed(d, l, t):     # formula (7.2)
    s = d-3
    return (s*s-1)*np.pi**(d/2-1)*gamma(d/2-2)/64*np.exp(2*(loggamma((l-1+1j*t)/2)-loggamma((l+d+1+1j*t)/2)).real)*t**2*(t**2+l*l+l*(d-2)+1)
for d in (5, 6, 8):
    err = max(abs(mult_real(B3, d, 3., l, [t])[0]/closed(d, l, t)-1) for l in (0, 1, 2, 3, 7) for t in (0.4, 1.3, 5.0, 12.))
    v = [kernel(B3, d, 3., *t) for t in perms]
    print('   d=%d: (7.2), max relative error %.1e;  cyclic sum of B* = %.9e,  c^2 p_s = %.9e' % (d, err, sum(v), c_dual(d, 3.)**2*p(d-3., P, Q, R)))

print('\n3. (A2) for the dual of the kernel in 2, d=5, s=2: B* M^{s+1} m^{s-1} near the diagonals')
d, s = 5, 2.
def dualval(P, Q, R):    # for R much smaller than P, Q use (A1), which was tested in 2
    if R < 0.2*min(P, Q): return c_dual(d, 3.)**2*p(s, P, Q, R)-kernel(B3, d, 3., P, R, Q)-kernel(B3, d, 3., Q, R, P)
    return kernel(B3, d, 3., P, Q, R)
for e in (1e-1, 1e-2, 1e-3, 1e-4):
    row = []
    for th in (0., 0.3*np.pi, 0.5*np.pi, 0.8*np.pi, np.pi):
        third = 1+e*e-2*e*np.cos(th); w = max(1, np.sqrt(third))**(s+1)*e**(s-1)
        row.append('%8.4f %8.4f' % (dualval(e*e, 1., third)*w, dualval(1., third, e*e)*w))
    print('   shortest side %.0e: (P->0, R->0) at five angles: %s' % (e, ' | '.join(row)))
