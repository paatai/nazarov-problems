"""Checks for Section 1 of the report: the explicit function U and the one-phase identity (evidence only)."""
import numpy as np
from scipy.special import gamma
from scipy.integrate import quad
eta=(5-np.sqrt(13+4*np.sqrt(5)))/2
print("eta",eta,"eta/(2-eta)",eta/(2-eta),"quartic at eta:",eta**4-10*eta**3+31*eta**2-30*eta+4)
a=[1,2,2]
def U(xi,zeta,P,Q,e=eta):
    A=P+zeta; B=Q+xi; s=P+Q
    return sum(a[i]*a[j]*(-gamma(4-e-i-j))*A**(2-i)*B**(2-j)*s**(e-4+i+j) for i in range(3) for j in range(3))
rng=np.random.default_rng(0)
worst=0
for _ in range(200):
    P=10**rng.uniform(-1,2); xi=P*rng.uniform(0,1); Q0=10**rng.uniform(-1,2); zeta=Q0*rng.uniform(0,1)
    if rng.random()<.3: xi=0
    if rng.random()<.5: zeta=Q0
    # law of R: P(R<=q)=((q+xi)/(q+P))^2 ; E U(P,zeta;P,max(Q0,R))
    F=lambda q:((q+xi)/(q+P))**2
    dens=lambda q:2*(q+xi)*(P-xi)/(q+P)**3
    # substitution q=Q0+ (Q0+P) t/(1-t)
    f=lambda t:U(P,zeta,P,Q0+(Q0+P)*t/(1-t))*dens(Q0+(Q0+P)*t/(1-t))*(Q0+P)/(1-t)**2
    val=F(Q0)*U(P,zeta,P,Q0)+quad(f,0,1,limit=200)[0]
    u=U(xi,zeta,P,Q0); worst=max(worst,abs(val-u)/(P+Q0)**eta)
    assert u>=-1e-9*(P+Q0)**eta
print("one-phase identity: largest relative deviation",worst)
print("U at the dead state (xi=P, zeta=Q):",U(3.,5.,3.,5.))
