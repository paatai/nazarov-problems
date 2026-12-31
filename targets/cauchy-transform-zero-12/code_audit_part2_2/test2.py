# Curated by Paata Ivanisvili
# Test 2: one atom and ONE hole ([a,b] on the line, atom at 0). (i) hole folded once: R = 0; (ii) hole with free border = plane domain C\[a,b]:
# exact disc from P = zeta, Q' = (zeta^2-g^2)/((zeta^2-al^2)(zeta^2-be^2))^{1/2}, zeta = z^{-1/2}; (iii) hole folded along the n-th step of a Cantor set.
import numpy as np, time, sys
from scipy.special import ellipk, ellipe
from scipy.integrate import quad
from combdisc import solve
pi=np.pi
def one(m1):
    a=1.; b=a/m1**2
    I=quad(lambda x: (np.sqrt((a-x)/(b-x))/m1-1)/x,0,a)[0]
    A=a*np.exp(I); C1=m1*0.5*(-1/a+1/b); c0=-A*C1/m1
    kk=1-a/b
    R=A*((1/a+1/b)/2-(1/a)*ellipe(kk)/ellipk(kk))
    return c0,R
def cantor(L,n,r=1/3.):
    """n-th step: border intervals N of length L r^n, folded gaps"""
    if n==0: return [('N',L)]
    s=cantor(L*r,n-1,r)
    return s+[('F',L*(1-2*r))]+s
if __name__=="__main__":
    for m1 in (0.3,0.6):
        c0,R=one(m1); LA=2*pi*m1; LB=2*pi-LA
        p,pp=solve([('A',LA),('F',LB)],m1,nmid=24,ratio=0.6)
        print("m1=%.2f exact c(Z_0)=%.7f; folded once: -(p+p')=%.7f, p-p'=%.1e"%(m1,c0,-(p+pp).real,(p-pp).real))
        print("   exact disc of the free hole: centre %.7f radius %.7f, real part from %.6f to %.6f"%(c0+R,R,c0,c0+2*R))
        for n in range(0,6):
            t=time.time()
            p,pp=solve([('A',LA)]+cantor(LB,n),m1,nmid=10,ratio=0.5,hmin=1e-6)
            cs=-(p+pp); RR=(p-pp)
            print("   Cantor step %d: centre %.6f%+.0ej radius %.6f%+.0ej  |p+p'|<=p-p': %s  (%.1fs)"%(n,cs.real,cs.imag,RR.real,RR.imag,abs(cs)<=RR.real,time.time()-t),flush=True)
