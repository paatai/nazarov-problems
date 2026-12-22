# Curated by Paata Ivanisvili.
# D = infinity: sup ||S_t f||_p/||f||_p over tails of level d among functions Y_l(x)g(|x|) in R^m (Y_l harmonic of degree l); monotone power method on a grid.
# (m,l)=(1,0): even, (1,1): odd functions on the line;  full=True: all functions on the line
import sys
import numpy as np
from scipy.special import ive,gammaln
from core1 import herm
def grid(m,p,d,M):
    R=np.sqrt(max(d,1)*p)*1.6+7+np.sqrt(m); K=M//6; e=np.linspace(0,R,K+1); xg,wg=np.polynomial.legendre.leggauss(6); h=(e[1]-e[0])/2
    r=(e[:-1,None]+h+h*xg[None]).ravel(); w=np.tile(wg*h,K)*np.exp((m-1)*np.log(r)-r*r/2-(m/2-1)*np.log(2)-gammaln(m/2)); return r,w
def lagq(N,al,s):
    L=np.zeros((N+1,len(s))); L[0]=1; b=lambda k:-np.sqrt(k*(k+al))
    if N>0: L[1]=(s-(al+1))/b(1)
    for k in range(1,N): L[k+1]=((s-(2*k+al+1))*L[k]-b(k)*L[k-1])/b(k+1)
    return L
class Prob:
    def __init__(o,p,d,t,m,l=0,M=1200,full=False):
        o.p,o.d,o.t=p,d,t; o.q=p/(p-1); rho=np.exp(-t)
        if full:
            R=np.sqrt(max(d,1)*p)*1.6+8; K=M//6; e=np.linspace(-R,R,K+1); xg,wg=np.polynomial.legendre.leggauss(6); h=(e[1]-e[0])/2
            x=(e[:-1,None]+h+h*xg[None]).ravel(); o.w=np.tile(wg*h,K)*np.exp(-x*x/2)/np.sqrt(2*np.pi); o.x=x
            X,Y=np.meshgrid(x,x,indexing='ij'); o.K=np.exp(-(Y-rho*X)**2/(2*(1-rho**2))+Y*Y/2)/np.sqrt(1-rho**2)
            o.P=herm(d-1,x) if d>0 else np.zeros((0,len(x)))
        else:
            r,w=grid(m,p,d,M); o.x,o.w=r,w; al=m/2-1+l; s=r*r/2; S,Sp=np.meshgrid(s,s,indexing='ij'); z=2*rho*np.sqrt(S*Sp)/(1-rho**2)
            # kernel for g in L^2(Gamma(al+1)), then conjugate with r^l
            lk=gammaln(al+1)-np.log(1-rho**2)-al/2*np.log(S*Sp*rho**2)-rho**2*(S+Sp)/(1-rho**2)+z+np.log(np.maximum(ive(al,z),1e-300))
            c=gammaln(m/2)-gammaln(al+1)-l*np.log(2)      # E r^{2l} normalisation: d(mu_{m+2l}) = c r^{2l} d(mu_m)
            o.K=np.exp(lk+c+l*np.log(np.sqrt(4*S*Sp))+ (-l*t))    # S_t(r^l g)(r)=int K(r,r') r'^l g(r') dmu_m(r')
            k=(d-l+1)//2 if d>l else 0; o.P=lagq(k-1,al,s)*r**l if k>0 else np.zeros((0,len(r)))
            if k>0: o.P=o.P/np.sqrt((o.P**2)@w)[:,None]
        o.KW=o.K*o.w[None,:]
        # normalise quadrature errors: S_t applied to the lowest functions is checked by the caller
        o.c=np.zeros(len(o.P))
    def St(o,f): return o.KW@f
    def proj(o,v,it=200):
        """best L^q approximation of v from span P (IRLS majorisation with Newton-length trial steps); returns the residual"""
        q=o.q; P=o.P; w=o.w
        if len(P)==0: return v
        c=o.c; r=v-c@P
        if not np.any(c) or (w@np.abs(r)**q)>(w@np.abs(v)**q): c=np.zeros(len(P)); r=v.copy()
        F=w@np.abs(r)**q
        for k in range(it):
            a=np.abs(r); wt=w*np.maximum(a,1e-9*F**(1/q))**(q-2); sw=np.sqrt(wt)
            Q,Rr=np.linalg.qr((P*sw).T); y=Q.T@(sw*r); dl=np.linalg.solve(Rr,y)
            best=(F,None)
            for st in (1/(q-1),.5*(1+1/(q-1)),1.0):
                r1=r-st*(dl@P); F1=w@np.abs(r1)**q
                if F1<best[0]: best=(F1,st,r1)
            if best[1] is None: break
            dec=F-best[0]; F=best[0]; r=best[2]; c=c+best[1]*dl
            if dec<1e-14*F: break
        o.c=c; o.pit=k; return r
    def run(o,f0,it=400,tol=1e-12):
        p=o.p; w=o.w; f=f0/(w@np.abs(f0)**p)**(1/p); old=-np.inf
        for k in range(it):
            u=o.St(f); A=(w@np.abs(u)**p)**(1/p); 
            v=o.KW@(np.abs(u)**(p-1)*np.sign(u)); v=v/(w@np.abs(v)**o.q)**(1/o.q); r=o.proj(v); f=np.abs(r)**(1/(p-1))*np.sign(r); f=f/(w@np.abs(f)**p)**(1/p)
            la=np.log(A)+o.d*o.t
            if abs(la-old)<tol: break
            old=la
        o.f=f; o.it=k; o.val=la; 
        o.orth=np.max(np.abs((o.P*w)@f)/np.array([ (w@np.abs(z)**o.q)**(1/o.q) for z in o.P])) if len(o.P) else 0
        return la
