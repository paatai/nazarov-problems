# Curated by Paata Ivanisvili
# Paper audit 1 of N121: numerical lower bounds for h_{m,d}. T = (concave hull of the part {T >= eta} of the hemisphere and of W_m x {0});
# for w outside of C = {sum w^2 <= tau^2} the hull is eta*lambda(w), lambda = sum min(w,mu) with the largest mu for which |min(w,mu)|_2 <= tau sum min(w,mu).
import numpy as np, math, mpmath as mp
from scipy.stats import qmc
from scipy.optimize import minimize_scalar
def samples(m,logn,seed):
    u=qmc.Sobol(m,seed=seed).random_base2(logn); s=np.sort(u,1); return np.diff(np.hstack([np.zeros((len(u),1)),s,np.ones((len(u),1))]),axis=1)
def F(w,eta,D2):
    # F = D_m T on the unit hemisphere: F^2 = 1-|p|^2 = D2*(1-sum w^2)/2
    s2=(w**2).sum(1); full=np.sqrt(np.maximum(0,D2*(1-s2)/2)); tau2=1-2*eta**2/D2; out=full<eta
    W=w[out]; lo=np.zeros(len(W)); hi=W.max(1)
    for _ in range(45):
        mid=(lo+hi)/2; v=np.minimum(W,mid[:,None]); ok=(v**2).sum(1)<=tau2*v.sum(1)**2; lo=np.where(ok,mid,lo); hi=np.where(ok,hi,mid)
    r=full.copy(); r[out]=eta*np.minimum(W,lo[:,None]).sum(1); return r
c={2:0.427873397125,3:0.597082517059,4:0.689641635212,5:0.748123850319}

def cn(n):
    f=lambda g: mp.quad(lambda t:(t-g)*t**(n-2)*mp.sqrt(1-t*t),[mp.mpf(n+1)/n*g,1])-(mp.mpf(n+1)/n*g)**n/((n-1)*n*(n+1))
    return float(mp.findroot(f,(0.4 if n<4 else 1-1.6/n,n/(n+1)-1e-4),solver='anderson'))
for d in range(3,13):
    row=["m=1: %.5f"%(cn(d)/2)]; best=(cn(d)/2,1)
    for m in range(2,min(d-1,6)+1):
        k=d-m; D2=2+2/m; w=samples(m,15,1)
        def neg(eta):
            f=F(w,eta,D2); return -(k/(k+1))*(f**(k+1)).mean()/(f**k).mean()/math.sqrt(D2)
        g=np.linspace(0.3,0.99,24); v=[neg(e) for e in g]; i=int(np.argmin(v)); r=minimize_scalar(neg,bounds=(g[max(0,i-1)],g[min(23,i+1)]),method='bounded',options=dict(xatol=1e-4))
        val=-min(r.fun,min(v)); row.append("m=%d: %.5f"%(m,val)); 
        if val>best[0]: best=(val,m)
    print("d=%d  %s   -> max at m=%d"%(d,"  ".join(row),best[1]))
