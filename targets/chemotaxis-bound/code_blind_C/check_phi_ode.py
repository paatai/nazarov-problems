"""Check that phi(y) = y^{mu/2} K_mu(sqrt(2 lam y)) solves 2y phi'' + (2-2mu) phi' = lam phi (BESQ of dim 2-2mu),
and the flux identity  lam * int_{1/2}^inf phi = -phi'(1/2) + 2 mu phi(1/2)."""
import mpmath as mp
mp.mp.dps = 40
for mu in [mp.mpf(12.5), mp.mpf(50)]:
    for lam in [mp.mpf('0.3'), mp.mpf(7), mp.mpf(200)]:
        phi = lambda y: y**(mu/2)*mp.besselk(mu, mp.sqrt(2*lam*y))
        for y in [mp.mpf('0.5'), mp.mpf(3)]:
            res = 2*y*mp.diff(phi, y, 2) + (2-2*mu)*mp.diff(phi, y, 1) - lam*phi(y)
            print(f"mu={mu} lam={lam} y={y}: residual/phi = {mp.nstr(res/phi(y),5)}")
        lhs = lam*mp.quad(phi, [0.5, 2, 10, 50, mp.inf])
        rhs = -mp.diff(phi, mp.mpf(0.5)) + 2*mu*phi(mp.mpf(0.5))
        print(f"   flux identity: lhs/rhs = {mp.nstr(lhs/rhs, 15)}")
