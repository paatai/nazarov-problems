# Curated by Paata Ivanisvili
# Evidence only. Threshold case beta = beta_{L^2} for the radial potential R = 1_{|z|<=1}, d = 3,4,5.
# G^(lam) = int_0^inf e^{-lam r} <R, e^{rH} R> dr = int_{|z|<=1} w, (lam - Delta - gam 1_{|z|<=1}) w = 1_{|z|<=1}.
# Radial: w(r) = A r^{-nu} J_nu(k r) - 1/k^2 inside (k^2 = gam - lam), w = B r^{-nu} K_nu(sqrt(lam) r) outside, nu = d/2-1.
# Critical coupling: zero energy resonance, J_{nu-1}(sqrt gam) = 0 (first zero).
# Expected at criticality: G^ ~ lam^{-1/2} (d=3), 1/(lam log(1/lam)) (d=4), 1/lam (d=5).
import mpmath as mp
mp.mp.dps=40
def area(d): return 2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)
def G(d,gam,lam):
    nu=mp.mpf(d)/2-1; k=mp.sqrt(gam-lam); s=mp.sqrt(lam)
    f=lambda r: r**(-nu)*mp.besselj(nu,k*r); fp=lambda r: -k*r**(-nu)*mp.besselj(nu+1,k*r)
    h=lambda r: r**(-nu)*mp.besselk(nu,s*r); hp=lambda r: -s*r**(-nu)*mp.besselk(nu+1,s*r)
    # A f - 1/k^2 = B h, A f' = B h' at r=1
    A=(1/k**2)*hp(1)/(f(1)*hp(1)-fp(1)*h(1))
    # int_{|z|<=1} f = area * int_0^1 r^{d-1} f dr = area * J_{nu+1}(k)/k   (nu=d/2-1)
    return area(d)*(A*mp.besselj(nu+1,k)/k-1/(k**2*d))
for d in (3,4,5):
    nu=mp.mpf(d)/2-1
    z=mp.pi/2 if d==3 else (mp.besseljzero(0,1) if d==4 else mp.pi)
    gam=z**2
    print('d=%d  critical gamma=%s'%(d,mp.nstr(gam,8)))
    for e in (2,3,4,5,6,8,10):
        lam=mp.mpf(10)**(-e); g=G(d,gam,lam)
        sc={3:g*mp.sqrt(lam),4:g*lam*mp.log(1/lam),5:g*lam}[d]
        print('   lam=1e-%d  G^=%s  scaled=%s'%(e,mp.nstr(g,8),mp.nstr(sc,8)))
