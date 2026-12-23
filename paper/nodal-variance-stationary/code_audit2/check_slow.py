"""Numerical check of the optional remark of audit 1 (evidence only)."""
# independent check: R^{-2} V_R for m=2, W = unit disc: int kappa_1(z)^2 rho(z/R) dz, kappa_1(z)=2 pi J_1(|z|)/|z|; compare with (2 pi)^2 pi (2+cos log(1+log R))
import mpmath as mp
mp.mp.dps=20
def rho(r): return 2+mp.cos(mp.log(1+mp.log(1/r))) if 0<r<=0.5 else mp.mpf(0)
def V(R):
    f=lambda x: (2*mp.pi*mp.besselj(1,x)/x)**2*rho(x/R)*2*mp.pi*x
    pts=[mp.mpf(10)**(-12),mp.mpf('1e-6'),mp.mpf('1e-3'),mp.mpf('0.1')]+[mp.mpf(k)*mp.pi for k in range(1,61)]
    top=min(mp.mpf(R)/2,60*mp.pi); pts=[p for p in pts if p<top]+[top]
    return mp.quad(f,pts)+(8*mp.pi**2/top*rho(top/R) if top<mp.mpf(R)/2 else 0)   # tail: the mean of J_1(x)^2 is 1/(pi x)
for e in (3,6,12,23,60,150,400,1000):
    R=mp.mpf(10)**e; print('R=1e%d'%e, mp.nstr(V(R)/((2*mp.pi)**2*mp.pi),6), mp.nstr(2+mp.cos(mp.log(1+mp.log(R))),6))
