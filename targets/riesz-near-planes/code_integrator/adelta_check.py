# Curated by Paata Ivanisvili
"""Singular densities A_delta(z,t)=delta int_0^1 v^(delta-1) Theta(z,vt) dv instead of the Gaussian density Theta.
nu = m-fold product of H^2 on F coordinate 2-planes of R^(2F), in each plane the four squares a<=|x_1|,|x_2|<=b, a exp(-a^2/2)=b exp(-b^2/2); s=2m, d=2mF.
Test: (1) the maximum of A_delta over all points and scales is at the centre (points (w,...,w) are enough, Hoelder); (2) sign of I=1/2 iint K(x-y).(X(x)-X(y)),
X(x)=x int_1^oo c^((s-2delta-1)/2) exp(-c|x|^2/2t*) dc.  Double precision, not a proof.  Use: python3 adelta_check.py m F delta a"""
import sys
import numpy as np
from scipy.special import erf,gammaln
from scipy.optimize import brentq,minimize
m,F,delta,a=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); s=2*m
b=brentq(lambda u:u*np.exp(-u*u/2)-a*np.exp(-a*a/2),1.0000001,8,xtol=1e-15)
psi=lambda u,t: 0.5*(erf((b-u)/np.sqrt(2*t))-erf((a-u)/np.sqrt(2*t))+erf((-a-u)/np.sqrt(2*t))-erf((-b-u)/np.sqrt(2*t)))   # normalized: a line has density 1
def Th1(w,t):                                   # w in R^(2F), t array: normalized density of nu_1 (a plane has density 1)
    w=w.reshape(F,2); q=(w**2).sum(1); Q=q.sum(); return sum(psi(w[j,0],t)*psi(w[j,1],t)*np.exp(-(Q-q[j])/(2*t)) for j in range(F))
yv,wv=np.polynomial.legendre.leggauss(400); L0=-18.0; lv=L0*(1-yv)/2; wl=-L0*wv/2          # log v in (-18,0); the rest v<e^-18 is added with the value at the lower end
def A(w,t): f=Th1(w,t*np.exp(lv))**m; return delta*np.sum(wl*np.exp(delta*lv)*f)+np.exp(delta*L0)*Th1(w,np.array([t*np.exp(L0)]))[0]**m
z0=np.zeros(2*F); r=minimize(lambda L:-np.log(A(z0,np.exp(L[0]))+1e-300),[0.2],method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-14)); ts=np.exp(r.x[0]); A0=A(z0,ts)
rng=np.random.default_rng(3); best=0; arg=None
for k in range(260):
    c=k%5
    if c==0: w=rng.uniform(-b-.3,b+.3,2*F)
    elif c==1: w=np.zeros(2*F); w[:2]=rng.uniform(-b-.3,b+.3,2)
    elif c==2: w=rng.normal(0,.15,2*F)
    elif c==3: w=np.zeros(2*F); w[0]=rng.uniform(0,b+.3)
    else: w=np.zeros(2*F); w[:2]=rng.uniform(a,b)*np.array([1,rng.choice([-1,1])])
    v0=np.concatenate([w,[rng.uniform(-6,1.5)]]); q=minimize(lambda v:-np.log(A(v[:-1],np.exp(np.clip(v[-1],-14,6)))+1e-300),v0,method='Nelder-Mead' if c==3 else 'BFGS',options=dict(maxiter=400))
    if np.exp(-q.fun)>best: best=np.exp(-q.fun); arg=q.x
print('m=%d F=%d (s,d)=(%d,%d) delta=%.2f a=%.2f b=%.6f: t*=%.5f A(0,t*)=%.8f, largest value found %.8f at |w|=%.4f t=%.5f'%(m,F,s,2*m*F,delta,a,b,ts,A0,best,np.linalg.norm(arg[:-1]),np.exp(arg[-1])))
def rule(n,k):
    y,w=np.polynomial.legendre.leggauss(n); e=np.unique(np.concatenate([[0],0.5*2.0**np.arange(-k,1),1-0.5*2.0**np.arange(-1,-k-1,-1),[1]])); X=[];W=[]
    for l,rr in zip(e[:-1],e[1:]): X.append(l+(rr-l)*(y+1)/2); W.append(w*(rr-l)/2)
    return a+(b-a)*np.concatenate(X),(b-a)*np.concatenate(W)
def trace(t,X,W,Ls):                            # log|..| avoided: returns Z^(m-1) N tau^(-(s+1)/2) on the grid tau=exp(Ls), up to a common factor
    tau=np.exp(Ls)[:,None]; g=W*np.exp(-X*X/(2*t)); s2=np.sqrt(2*tau)
    G=np.sqrt(np.pi*tau/2)*(erf((b-X)/s2)-erf((a-X)/s2)+erf((-a-X)/s2)-erf((-b-X)/s2))
    H=tau*(np.exp(-(X-b)**2/(2*tau))-np.exp(-(X-a)**2/(2*tau))+np.exp(-(X+a)**2/(2*tau))-np.exp(-(X+b)**2/(2*tau)))
    P=2*(G*g).sum(1); n=2*(X*H*g).sum(1); E=np.exp(-X*X/(2*tau)); q=2*(W*E).sum(1); rr=2*(g*E).sum(1); r2=2*(g*E*X*X).sum(1)
    Z=F*P*P+F*(F-1)*rr*rr*q*q; N=2*F*n*P+2*F*(F-1)*r2*rr*q*q
    return -(s+1)/2*Ls+(m-1)*np.log(np.maximum(Z,1e-300)),N
for (nn,kk,h,nb) in ((12,20,0.04,40),(16,26,0.02,60)):
    X,W=rule(nn,kk); Ls=np.arange(-26,14,h); yb,wb=np.polynomial.legendre.leggauss(nb); Lm=5.5; lb=Lm*(yb+1)/2; wbb=Lm*wb/2; res=[]
    for l in lb: res.append(trace(ts*np.exp(-l),X,W,Ls))
    top=max((r[0]+(s-2*delta+1)/2*l).max() for r,l in zip(res,lb)); T=P=0
    for (lf,N),l,w in zip(res,lb,wbb):
        f=np.exp(lf-top+(s-2*delta+1)/2*l)*N; T+=w*h*f.sum(); P+=w*h*np.abs(f).sum()
    print('   nodes %d/%d, step %.2f, %d scales: I/|I| = %.6f'%(nn,kk,h,nb,T/P))
