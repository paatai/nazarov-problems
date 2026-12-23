"""Numerical test for the one-cell estimate in Section 3 (evidence only, no part of a proof).

f, f' are independent copies of a normalized stationary field on R^m, g is a copy of f, t = 1 - lam^2 and
G1 = sqrt(t) g + sqrt(1-t) f', G2 = sqrt(t) g + sqrt(1-t) f''.  U_x(u) = (u(x), grad u(x)).
Claim: the density at 0 of (U_x(G1), U_y(G2)) is at most C / (lam (lam + rho)^m), rho = |x-y| <= r0.
Fields: exp(-|x|^2/2) in dimensions 2, 3, 4, and the isotropic plane waves in dimensions 2 and 3.
The covariance matrix splits into one 4x4 block (value, derivative along x-y) and m-1 blocks of size 2x2."""
import mpmath as mp
mp.mp.dps = 60

def gauss(r): return mp.exp(-r*r/2), -r*mp.exp(-r*r/2), (r*r-1)*mp.exp(-r*r/2), -mp.exp(-r*r/2)
def wave2(r):   # J_0: k, k', k'', k'/r
    a = mp.besselj(1, r)/r
    return mp.besselj(0, r), -mp.besselj(1, r), -(mp.besselj(0, r)-a), -a
def wave3(r):   # sin r / r
    k = mp.sin(r)/r; k1 = (mp.cos(r)-k)/r
    return k, k1, -k-2*k1/r, k1/r

def density(K, m, rho, lam):
    k, k1, k2, kr = K(rho); a = -K(mp.mpf(10)**(-15))[2]; t = 1-lam**2
    M = mp.matrix([[1, 0, t*k, -t*k1], [0, a, t*k1, -t*k2], [t*k, t*k1, 1, 0], [-t*k1, -t*k2, 0, a]])
    return (2*mp.pi)**(-(m+1))/mp.sqrt(mp.det(M)*(a*a-(t*kr)**2)**(m-1))

for name, K, m in (('gauss', gauss, 2), ('gauss', gauss, 3), ('gauss', gauss, 4), ('wave', wave2, 2), ('wave', wave3, 3)):
    for tag, power in (('claimed bound', 1), ('without the factor 1/lam', 0)):
        row = []
        for lam in ('0.5', '1e-1', '1e-2', '1e-3', '1e-4'):
            lam = mp.mpf(lam)
            row.append(max(density(K, m, mp.mpf(r), lam)*lam**power*(lam+mp.mpf(r))**m
                           for r in ('1', '0.5', '0.2', '0.1', '0.03', '0.01', '0.003', '0.001', '1e-4', '1e-5')))
        print('%-5s m=%d  %-26s max over rho of density/bound for lam=0.5,1e-1,..,1e-4:' % (name, m, tag),
              ' '.join('%.2e' % float(x) for x in row))
