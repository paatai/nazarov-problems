# Curated by Paata Ivanisvili
# products of unions of coordinate j-planes: factor = union_{i=1..m} w^{(x)j} on the i-th R^j, n-fold product; s=jn, d=jmn; w=1_{a<=|x|<=b}
# trace/c = - int dtau tau^{-1/2} n A(tau) E(tau)^{n-1}
import numpy as np
from scipy.special import erf
from scipy.optimize import brentq
Phi=lambda x:0.5*(1+erf(x/np.sqrt(2)))
xg,wg=np.polynomial.legendre.leggauss(80)
v,dv=np.polynomial.legendre.leggauss(400)
# tau=v^2, v from 0 to 12: split
def nodes():
    segs=[(0,.05),(.05,.2),(.2,.6),(.6,1.5),(1.5,4),(4,15)]
    x,w=np.polynomial.legendre.leggauss(60); V=[];W=[]
    for a,b in segs: V.append((b-a)/2*x+(a+b)/2); W.append((b-a)/2*w)
    return np.concatenate(V),np.concatenate(W)
V,WV=nodes()
def bfroma(a):
    f=lambda b: b*np.exp(-b*b/2)-a*np.exp(-a*a/2)
    return brentq(f,1.0,40)
def stats(a,b):
    x=(b-a)/2*xg+(a+b)/2; gx=np.exp(-x*x/2)*wg; gx=gx/gx.sum()
    r=V[:,None]; X=x[None,:]
    p=Phi((b-X)/r)-Phi((a-X)/r)+Phi((b+X)/r)-Phi((a+X)/r)
    ph=lambda u:np.exp(-u*u/2)/np.sqrt(2*np.pi)
    dp=(ph((a-X)/r)-ph((b-X)/r)+ph((b+X)/r)-ph((a+X)/r))/r
    q=2*(Phi(b/V)-Phi(a/V)); q1=2*(Phi(b)-Phi(a))
    e=np.exp(-X*X/(2*r*r))
    A=p @ gx; al=(X*dp) @ gx; B=(e @ gx)*q; be=-((X*X/(r*r)*e) @ gx)*q
    return A,al,B,be,q1
def trace(a,b,j,m,n):
    A,al,B,be,q1=stats(a,b); N=m*q1**j
    E=(A**j+(m-1)*B**j)/N; D=(j*A**(j-1)*al+(m-1)*j*B**(j-1)*be)/N
    return -(2*WV*n*D*E**(n-1)).sum(), 1/N, E.max()
if __name__=="__main__":
    print('Q^15:',trace(0.3,bfroma(0.3),2,2,15),'b=',bfroma(.3))
    print('cross^40:',trace(0.5,bfroma(0.5),1,2,40),bfroma(.5))
    best=[]
    for j in (1,2,3,4,5,6,8,10,12,15,20):
        for m in (2,3,4,5,6,8,10,16,32):
            # a max such that m q1^j >= 1
            F=lambda a: m*(2*(Phi(bfroma(a))-Phi(a)))**j-1
            amax=brentq(F,1e-6,0.9999) if F(0.9999)<0 else 0.9999
            for n in range(1,60):
                if j*n>45: break
                t=min((trace(a,bfroma(a),j,m,n)[0],a) for a in np.linspace(0.05,amax,16))
                if t[0]<0:
                    print('j=%d m=%d n=%d s=%d d=%d d-s=%d tr/c=%.3e a=%.3f (amax %.3f)'%(j,m,n,j*n,j*m*n,j*(m-1)*n,t[0],t[1],amax),flush=True); break
