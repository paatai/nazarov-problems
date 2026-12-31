# Curated by Paata Ivanisvili
# Proof of Theorem 7.4, own test of the inequality || e^{u(tau)N} K ||_{L^r(gamma)} <= N_tau(K), 1 < r < 2, one variable, random complex polynomials K (Hermite coefficients c_k)
import numpy as np
from numpy.polynomial.hermite_e import hermegauss, hermeval
rng=np.random.default_rng(3); x,wx=hermegauss(120); wx=wx/wx.sum(); worst=0; worst2=9
Z=None
for it in range(4000):
    r=rng.uniform(1.05,1.95); tau=10**rng.uniform(-2,.3); X=np.exp(2*tau); A=(X+1)/2; B=(X-1)/2; u=.5*np.log(1+r/2*(X-1))
    n=rng.integers(1,7); c=(rng.normal(size=n+1)+1j*rng.normal(size=n+1)*rng.choice([0,1]))*np.exp(rng.normal(size=n+1))/np.sqrt(np.cumprod(np.r_[1,np.arange(1,n+1)]))
    if it%4==0: c=np.zeros(n+1,complex); c[n]=1
    L=(wx @ np.abs(hermeval(x,c*np.exp(u*np.arange(n+1))))**r)**(1/r)
    zz=np.sqrt(A)*x[:,None]+1j*np.sqrt(B)*x[None,:]
    R=(wx @ (np.abs(hermeval(zz,c))**r) @ wx)**(1/r); worst=max(worst,L/R)
    u2=.5*np.log(1+1.25*r/2*(X-1)); L2=(wx @ np.abs(hermeval(x,c*np.exp(u2*np.arange(n+1))))**r)**(1/r); worst2=max(worst2 if worst2<9 else 0,L2/R)
print('largest quotient (must be <= 1):',worst,'   with the factor 1.25 r/2 in place of r/2 in u:',worst2)
# exponentials K = e^{a zeta - a^2/2}: e^{uN}K = e^{b x - b^2/2}, b = a e^u; both norms are explicit
best=0
for r in (1.2,1.5,1.8):
    for tau in (.1,.5,1.):
        X=np.exp(2*tau); A=(X+1)/2; B=(X-1)/2; q=1+r/2*(X-1)
        for ph in np.linspace(0,np.pi/2,91):
            a=np.exp(1j*ph); b2=(a*a*q); lhs=r*(a.real**2*q)/2-b2.real/2; rhs=r*(a.real**2*A+a.imag**2*B)/2-(a*a).real/2
            best=max(best,lhs-rhs)
print('exponentials: largest log(left/right)/|a|^2 (must be <= 0):',best)
