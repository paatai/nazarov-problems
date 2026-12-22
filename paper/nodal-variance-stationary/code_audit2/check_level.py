"""Numerical test of the two-point estimate in Section 3 at a level l != 0 (evidence only, no part of a proof).

F, F', F'' independent copies of a normalized isotropic field on R^m, lam = sqrt(1-t), G1 = sqrt(t) F + lam F',
G2 = sqrt(t) F + lam F'', V1 = (G1(x), grad G1(x)), V2 = (G2(y), grad G2(y)), z = (l, 0), rho = |x-y| <= 1.
Sigma = Cov(V2 | V1), w = z - E[V2 | V1 = z], q = w^T Sigma^{-1} w.  The paper claims
  (a) det Sigma >= c lam^2 (lam+rho)^(2m),
  (b) the conditional mean of the product of the Hessian determinants is at most C (1+q)^m, and it is compensated by exp(-q/2).
Printed for lam = 1e-1,...,1e-5: the maximum over rho in [1e-5, 1] of (1+q)^m exp(-q/2) (det Sigma)^(-1/2) lam (lam+rho)^m,
which has to stay bounded as lam -> 0; and over all lam, rho the minimum in (a) and the maximum of q.
For these fields q itself stays bounded; the factor exp(-q/2) makes the proof independent of this."""
import mpmath as mp
mp.mp.dps = 60

def gauss(r): return mp.exp(-r*r/2), -r*mp.exp(-r*r/2), (r*r-1)*mp.exp(-r*r/2), -mp.exp(-r*r/2)
def wave2(r):
    a = mp.besselj(1, r)/r
    return mp.besselj(0, r), -mp.besselj(1, r), -(mp.besselj(0, r)-a), -a
def wave3(r):
    k = mp.sin(r)/r; k1 = (mp.cos(r)-k)/r
    return k, k1, -k-2*k1/r, k1/r

def quantities(K, m, rho, lam, l):
    k, k1, k2, kr = K(rho); a = -K(mp.mpf(10)**(-15))[2]; t = 1-lam**2
    # first block: (value, derivative along y-x); E G1(x)G2(y)=t k, E G1(x) d_n G2(y)=t k', E d_n G1(x) G2(y)=-t k', E d_n G1(x) d_n G2(y)=-t k''
    A = mp.matrix([[1, 0], [0, a]]); B = t*mp.matrix([[k, k1], [-k1, -k2]])          # rows: V1, columns: V2
    M = B.T*A**-1; S = A-M*B
    w = mp.matrix([l, 0])-M*mp.matrix([l, 0]); q = (w.T*S**-1*w)[0]
    s = a-(t*kr)**2/a                                                               # each of the m-1 transversal derivatives
    return mp.det(S)*s**(m-1), q

RHO = [mp.mpf(10)**(-mp.mpf(j)/3) for j in range(0, 16)]
for name, K, m in (('gauss', gauss, 2), ('gauss', gauss, 3), ('wave', wave2, 2), ('wave', wave3, 3)):
    for l in (0, 1, 3):
        lo, qm, row = mp.inf, 0, []
        for e in range(1, 6):
            lam = mp.mpf(10)**(-e); hi = 0
            for rho in RHO:
                d, q = quantities(K, m, rho, lam, l)
                lo = min(lo, d/(lam**2*(lam+rho)**(2*m))); qm = max(qm, q)
                hi = max(hi, (1+q)**m*mp.exp(-q/2)/mp.sqrt(d)*lam*(lam+rho)**m)
            row.append('%.2e' % hi)
        print('%-5s m=%d level %d: %s   min in (a) %.2e   max q %.2f' % (name, m, l, ' '.join(row), lo, qm))
