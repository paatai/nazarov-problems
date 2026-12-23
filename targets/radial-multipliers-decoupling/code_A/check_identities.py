# Curated by Paata Ivanisvili
# Numerical sanity checks for constructor_A.md (evidence only, no step of the proof depends on them).
import numpy as np
from scipy.special import jv
rng=np.random.default_rng(1)
def chi(r):
    r=np.asarray(r,float); o=np.zeros_like(r); m=(r>1)&(r<2); o[m]=np.exp(-1/((r[m]-1)*(2-r[m]))+4); return o
rho=np.linspace(1,2,4001); dr=rho[1]-rho[0]; X=chi(rho)
e=lambda x:np.exp(2j*np.pi*x)
phi=lambda t: np.array([np.sum(X*e(rho*tt))*dr for tt in np.atleast_1d(t)])
# (1) half-wave packet: F_P(x)=r^s int rho^s chi(rho) e(-rho r) B(rho|x-y|) drho, B(v)=int_S e(v w_1)dw. Compare with c_+ (r/R)^s phi(R-r), c_+=i^{-s}
for d in (3,4,5):
    s=(d-1)/2
    B=lambda v: 2*np.pi*v**(-(d-2)/2)*jv((d-2)/2,2*np.pi*v)
    for r in (50.,200.,800.):
        err=0;mx=0
        for R in r+np.linspace(-3,3,25):
            F=r**s*np.sum(rho**s*X*e(-rho*r)*B(rho*R))*dr
            app=(1j)**(-s)*(r/R)**s*phi(R-r)[0]; err=max(err,abs(F-app)); mx=max(mx,abs(F))
        print("(1) d=%d r=%5.0f  max|F_P|=%.4f  max|F_P-i^{-s}(r/R)^s phi(R-r)|*r=%.4f"%(d,r,mx,err*r))
# (2) scalar products, d=3: exact value via Archimedes against (1+|D|)^{-1}(1+||Dy|-|Dr||)^{-N}
eta=X*X
def gram3(dy,drr):
    u=2*np.pi*rho*dy; ang=np.where(u>1e-9,4*np.pi*np.sin(u)/np.maximum(u,1e-12),4*np.pi)
    return abs(np.sum(eta*e(-rho*drr)*ang)*dr)
for N in (2,4):
    out=[]
    for T in (10,100,1000):
        m=0
        for _ in range(3000):
            dy=T*rng.uniform(0,1); drr=rng.choice([-1,1])*(dy+rng.normal()*3 if rng.uniform()<.7 else T*rng.uniform(0,1))
            m=max(m,gram3(dy,drr)*(1+np.hypot(dy,drr))*(1+abs(dy-abs(drr)))**N) if gram3(dy,drr)>1e-9 else m
        out.append(round(m,2))
    print("(2) decay order",N,"sup of ratio for |Delta|<=10,100,1000:",out)
# (3) contact identity in d=3: r int_{S^2} -(1/b)Psi'(pi_w(P-Q)/b)dw = 2 pi (r/D0)[Psi((D0-a0)/b)-Psi((D0+a0)/b)], Psi(x)=exp(-x^2)
w=0
for _ in range(200):
    D0=rng.uniform(.5,20);a0=rng.uniform(.5,20);b=rng.uniform(.5,3);tau=np.linspace(-1,1,40001)
    v=(a0+D0*tau)/b; lhs=2*np.pi*np.trapezoid(2*v*np.exp(-v*v)/b,tau)
    rhs=2*np.pi/D0*(np.exp(-((D0-a0)/b)**2)-np.exp(-((D0+a0)/b)**2)); w=max(w,abs(lhs-rhs))
print("(3) max error of the contact identity: %.1e"%w)
# (4) rescaled phase: pi_{w_th(v)}P=b+<z,v>-a kappa_D(v); exponents
w=0
for _ in range(2000):
    d=rng.integers(3,7);D=10**rng.uniform(1,4);y=rng.normal(size=d)*100;r=rng.normal()*100;v=rng.normal(size=d-1);v*=rng.uniform(0,3)/np.linalg.norm(v)
    om=np.concatenate([[np.sqrt(1-(v@v)/D**2)],v/D]);b=r+y[0];z=y[1:]/D;a=y[0]/D**2
    kap=(v@v)/(1+np.sqrt(1-(v@v)/D**2)); w=max(w,abs(r+y@om-(b+z@v-a*kap)))
print("(4) max error of the rescaled phase: %.1e"%w)
from fractions import Fraction as Fr
for d in range(3,12):
    q=Fr(2*(d+1),d-1);p=q/(q-1);al=Fr(d-1,d+1);s=Fr(d-1,2)
    assert p==Fr(2*(d+1),d+3) and 2*d/q-(d-1)==-al and (d-1)*(Fr(1,2)-1/q)==al and 1/q==al/2 and (d-1)/p-s==al and (2-p)/(q-2)==p-1 and p<Fr(2*d,d+1)
    n=d+1; assert -Fr(n-2,4)+Fr(n)/(2*q)==0 and q==Fr(2*n,n-2)
print("(5) exponent identities hold for d=3..11")
