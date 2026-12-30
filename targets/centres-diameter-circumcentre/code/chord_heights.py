# Curated by Paata Ivanisvili
"""m=1, N=3 (d=4): F(s0,s1;C)=sup_T int T^3 (C s(w)+(3/4)T)/int T^3, T concave on [0,1], T^2+2 T s(w)<=w(1-w), s(w)=s0(1-w)+s1 w (units: D=1)."""
import numpy as np
from scipy.optimize import minimize
xg,wg=np.polynomial.legendre.leggauss(60)
def F(s0,s1,C,N=3,full=False,om=1.0,gain=(0,0)):
    b=lambda w: (lambda s: -s+np.sqrt(s*s+np.maximum(w*(1-w),0)))(om*(s0*(1-w)+s1*w)+gain[0]*(1-w)+gain[1]*w)
    def val(z):
        wa=1/(1+np.exp(-z[0])); wb=wa+(1-wa)/(1+np.exp(-z[1])); aa=b(wa)/wa; bb=b(wb)/(1-wb); num=den=0.
        for lo,hi,f in ((0,wa,lambda w:aa*w),(wa,wb,b),(wb,1,lambda w:bb*(1-w))):
            w=lo+(hi-lo)*(xg+1)/2; T=f(w); W=wg*(hi-lo)/2; num+=np.sum(W*T**N*(C*(s0*(1-w)+s1*w)+om*N/(N+1)*T)); den+=np.sum(W*T**N)
        return num/den
    best=None
    for z0 in ((-1.1,.7),(-2,1.5),(-.5,0)):
        r=minimize(lambda z:-val(z),z0,method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-14,maxiter=2000))
        if best is None or -r.fun>best[0]: best=(-r.fun,r.x)
    return best[0]
if __name__=="__main__":
    c=F(0,0,0); print("c_4/2=%.7f"%c)
    e=1e-3; sl=-(F(e,e,0)-F(-e,-e,0))/(2*e); print("slope_1=%.5f"%sl)
    for tau in (-.2,-.1,-.05,-.02,.02,.05,.1,.2): print("mean height %.2f: F(C=slope)-c = %.6f  /tau^2 = %.4f"%(tau,F(tau,tau,sl)-c,(F(tau,tau,sl)-c)/tau**2))
    for tau in (.02,.05,.1,.2,.3): print("antisym height %.2f: F(C=slope)-c = %.6f  /tau^2 = %.4f ; C=1: %.4f; C=0: %.4f"%(tau,F(tau,-tau,sl)-c,(F(tau,-tau,sl)-c)/tau**2,(F(tau,-tau,1)-c)/tau**2,(F(tau,-tau,0)-c)/tau**2))
