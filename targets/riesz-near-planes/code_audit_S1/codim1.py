# Curated by Paata Ivanisvili
# Section 4 (d=k, s=k-1), own derivation:  tr I/c = cone(k) - (1/beta) int_0^oo e(tau) E_mu[ f x.grad P_tau(f/|.|) ] dtau,
# e(tau) = 2 sum_{n>=1} exp(-pi n^2 tau/m^2) (Poisson summation over the layers), beta = E|N|^{-1}, r^2/2 ~ Gamma((k-1)/2) under mu.
# Limit k->oo:  2 - 2^{1/2} m K k^{1/4}, K = max_f int phi_{1/2}(x) f(x) int_0^oo u^{-1/2} f'(x+u) du dx.
import numpy as np, sys
from scipy.special import gammaln
from scipy.optimize import minimize
from math import lgamma, exp, pi, sqrt
cone=lambda s,d: sqrt(2)*exp(lgamma((s+1)/2)-lgamma(s/2))*sqrt(2*pi)*exp(lgamma(d/2)+lgamma((d-s)/2+.5)-lgamma((d-s)/2)-lgamma(d/2+.5))
def quad_form(k,m):
    q=sqrt(k); g=np.linspace(-4.5,4.5,91); n=len(g); h=g[1]-g[0]; beta=exp(lgamma((k-1)/2)-lgamma(k/2))/sqrt(2)
    R=np.linspace(-4,4,161); r=q+R; lw=(k-2)*np.log(r)-r*r/2; w=np.exp(lw-lw.max()); w/=w.sum()
    def hat(x): x=np.clip((x-g[0])/h,0,n-1-1e-9); i=x.astype(int); return i,x-i
    def interp(x):
        i,t=hat(x); M=np.zeros((x.size,n)); a=np.arange(x.size); M[a,i]+=1-t; M[a,i+1]+=t; return M
    A0=interp(R); gh,gw=np.polynomial.hermite_e.hermegauss(14); gw=gw/gw.sum(); O1,O2=[a.ravel() for a in np.meshgrid(gh,gh)]; W=np.outer(gw,gw).ravel()
    def P(rr,tau):                                       # matrix of f -> P_tau(f/|.|)(rr)
        y2=(rr[:,None]+sqrt(tau)*O1[None,:])**2+tau*(k-1)+tau*sqrt(2*(k-1))*O2[None,:]; y=np.sqrt(np.maximum(y2,1e-9)); M=interp((y-q).ravel())*(W[None,:]/y).ravel()[:,None]
        return M.reshape(len(rr),len(W),n).sum(1)
    x,wx=np.polynomial.legendre.leggauss(10); Q=np.zeros((n,n)); seg=[0]+list(np.geomspace(.02,6,14)); dl=.02
    for lo,hi in zip(seg,seg[1:]):
        for v,wv in zip((hi-lo)/2*x+(hi+lo)/2,(hi-lo)/2*wx):          # tau = v^2 k^{-1/2}
            tau=v*v/sqrt(k); dt=2*v*wv/sqrt(k); nn=np.arange(1,400); e=2*np.exp(-pi*nn**2*tau/m**2).sum() if tau>.02 else m/sqrt(tau)-1
            D=(P(r+dl,tau)-P(r-dl,tau))/(2*dl)*r[:,None]; Q+=dt*e*(A0*w[:,None]).T @ D
    return g,Q/beta
def best(Q,g):
    S=Q+Q.T; b=None
    for a0,c in ((.3,0),(.1,.5),(.5,-.5)):
        f=a0+(1-a0)*(g>c); 
        r=minimize(lambda f:(-f @ Q @ f,-(S @ f)),f,jac=True,bounds=[(0,1)]*len(g),method='L-BFGS-B',options=dict(maxiter=3000,maxfun=5000))
        if b is None or r.fun<b[0]: b=(r.fun,r.x)
    return -b[0],b[1]
for k,m,txt in ((120,.9,1.11),(1000,.9,.07),(10000,.9,-1.96),(4000,.8,-.66),(10000,.6,-.58)):
    g,Q=quad_form(k,m); v,f=best(Q,g); print('k=%d m=%.1f: cone %.4f, layers -%.4f, trace/c = %.3f (text %.2f); K_k=%.4f; f at -2,-1,-.5,0,.5,1,2: %s'%(k,m,cone(k-1,k),v,cone(k-1,k)-v,txt,v/(sqrt(2)*m*k**.25),np.round(np.interp([-2,-1,-.5,0,.5,1,2],g,f),2)),flush=True)
