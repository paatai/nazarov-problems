# Curated by Paata Ivanisvili
"""Sign of the trace of the matrix in (M*) for nu = k-fold product of H^2 on E in R^4 (s=2k, d=4k); double precision, Gauss-Legendre and trapezoidal rule."""
import numpy as np
from scipy.special import erf,gammaln
from scipy.optimize import brentq
a=0.3; b=brentq(lambda b:b*np.exp(-b*b/2)-a*np.exp(-a*a/2),1.2,3,xtol=1e-15)
def rule(n,m):                                  # composite Gauss-Legendre on [a,b], graded towards both ends (boundary layers of width sqrt(t))
    y,w=np.polynomial.legendre.leggauss(n); e=np.concatenate([[0],0.5*2.0**np.arange(-m,1),1-0.5*2.0**np.arange(-1,-m-1,-1),[1]]); e=np.unique(np.round(e,17)); X=[];W=[]
    for l,r in zip(e[:-1],e[1:]): X.append(l+(r-l)*(y+1)/2); W.append(w*(r-l)/2)
    return a+(b-a)*np.concatenate(X),(b-a)*np.concatenate(W)
def ints(L,X,W):
    t=np.exp(L); s2=np.sqrt(2*t); x=X
    G=np.sqrt(np.pi*t/2)*(erf((b-x)/s2)+erf((x-a)/s2)+erf((-a-x)/s2)-erf((-b-x)/s2))
    H=t*(np.exp(-(x-b)**2/(2*t))-np.exp(-(x-a)**2/(2*t))+np.exp(-(x+a)**2/(2*t))-np.exp(-(x+b)**2/(2*t)))
    g=np.exp(-x*x/2); p=2*np.sum(W*G*g); n=2*np.sum(W*x*H*g); c=(1/t+1)/2; r=2*np.sum(W*np.exp(-c*x*x)); r2=2*np.sum(W*x*x*np.exp(-c*x*x)); q=2*np.sum(W*np.exp(-x*x/(2*t)))
    return 2*p*p+2*r*r*q*q, 4*n*p+4*r2*r*q*q
Z=2*(2*np.sum(rule(20,30)[1]*np.exp(-rule(20,30)[0]**2/2)))**2
for (n,m,h) in ((12,24,0.02),(20,30,0.01)):
    X,W=rule(n,m); Ls=np.arange(-24,40,h); V=np.array([ints(L,X,W) for L in Ls]); out=[]
    for k in (1,2,5,8,10,12,13,14,15,16,20,30):
        s=2*k; lf=-(s+1)/2*Ls+(k-1)*np.log(V[:,0])-(s+1)/2*np.log(2)-gammaln((s+1)/2)-2*k*np.log(Z)
        f=np.exp(lf)*V[:,1]*k; T=h*np.sum(f); P=h*np.sum(np.clip(f,0,None)); out.append('%d:%+.6e (pos. part %.2e)'%(k,T,P))
    print('n=%d m=%d h=%.3f'%(n,m,h)); print('\n'.join('   k=%s'%o for o in out))
