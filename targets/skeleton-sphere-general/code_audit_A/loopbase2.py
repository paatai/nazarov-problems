# Curated by Paata Ivanisvili  (fast version of loopbase.py in double precision)
import numpy as np
from math import gamma, comb, factorial
from numpy.polynomial import polynomial as P
def base(m,J,bet):
    k=J//2; al=m/2-1+(J%2)
    def jac(j):
        c=np.array([(-1)**(j-i)*comb(j,i)*gamma(j+i+al+1)/gamma(i+al+1)/factorial(j) for i in range(j+1)]); return c/c.sum()
    Q=np.zeros(k+1)
    for j in range(k+1): c=jac(j); Q[:j+1]+=(2*j+al+1)*c
    R=P.polymul(Q,Q)
    if J%2: R=P.polymul([0,1],R)
    R[0]+=bet; T=R/(m+2*np.arange(len(R))); ratio=R.sum()/T.sum(); b=[]
    for y in P.polyroots(T):
        c=1-2*y+0j; z=c+np.sqrt(c*c-1); b.append(z if abs(z)<1 else 1/z)
    N=m+2*J; x=np.concatenate([np.linspace(.02,.98,20001),1-np.geomspace(.02,1e-3,4000)[1:]]); f=4*x*P.polyval(x*x,T)/P.polyval(x*x,R)/(1-x*x)*N/2
    return ratio,np.array(b),np.trapezoid(f,x)
if __name__=='__main__':
    for J in (4,5,6,8):
        for m in list(range(1,14))+[25,50]:
            N=m+2*J; sup=(J//2+1)*(2*(J//2)+m) if J%2==0 else (J//2+1)*(2*(J//2)+m+2)
            if sup<=2*N: continue
            best=None
            for bet in 10.**np.arange(-2,5,.1):
                r,b,I=base(m,J,bet)
                if r>2*N*1.01 and (best is None or I<best[2]): best=(bet,r,I)
            if best: print(f"J={J} m={m} N={N}: sup={sup} > 2N={2*N}; bet={best[0]:.3g} F'(1)/F(1)={best[1]:.5g} growth exponent {best[2]:.4g}",flush=True)
