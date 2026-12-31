# Curated by Paata Ivanisvili
"""Audit: scan of the Bellman inequality for the own candidate: E(x,tau)=2B(x)-B(X(x,-tau))-B(X(x,tau)), all tau in (0,1); B on [0,1] = dyadic suspension bridge (level 15)."""
import numpy as np, sys
from bvec import *
B=BV(3,int(sys.argv[1]) if len(sys.argv)>1 else 6); top=B.top
rng=np.random.default_rng(1)
xs=np.sort(np.concatenate([1+(top-1)*rng.random(5000),1.4053+0.0024*rng.random(400),1.6193+0.0143*rng.random(400),1.5065+0.0012*rng.random(300),1+0.02*rng.random(300)]))
u=np.linspace(0,1,3001)[1:-1]; taus=np.concatenate([u*0.999,np.geomspace(1e-3,0.05,300)])
def psi_ex(a,b,x): return (Phi(a)+Phi(b))/2-Phi(x)
mn=[];
for x in xs:
    r=np.sqrt(1-taus**2); a=(x-taus)/r; b=(x+taus)/r
    ok=((b<=top)|(b>=S3))&((a<=top)|(a>=S3))
    E=2*B(np.array([x]))[0]-B(a)-B(b); E=np.where(ok,E,np.inf)
    ps=np.abs(psi_ex(a,b,x)); q=E/(2*c*ps+1e-300)
    j=np.argmin(E); big=taus>0.05; qq=np.where(big,q,np.inf); jj=np.argmin(qq)
    mn.append((x,E[j],taus[j],a[j],b[j],qq[jj],taus[jj],a[jj],b[jj]))
mn=np.array(mn); np.save('scan.npy',mn)
print('pairs scanned',len(xs)*len(taus))
i=np.argmin(mn[:,1]); print('min E = %.3e at x=%.7f tau=%.5f a=%.6f b=%.6f'%tuple(mn[i,:5]))
i=np.argmin(mn[:,5]); print('min relative defect (tau>0.05) = %.3e at x=%.7f tau=%.5f a=%.6f b=%.6f'%(mn[i,5],mn[i,0],*mn[i,6:9]))
s=mn[:,5]<1e-3; print('x with relative defect<1e-3 for tau>0.05:',s.sum()); 
# list intervals of such x
idx=np.where(s)[0]; groups=np.split(idx,np.where(np.diff(idx)>3)[0]+1)
for g in groups:
    if len(g): print('  [%.6f,%.6f] n=%d  a in [%.5f,%.5f] b in [%.5f,%.5f]'%(xs[g[0]],xs[g[-1]],len(g),mn[g,7].min(),mn[g,7].max(),mn[g,8].min(),mn[g,8].max()))
s=mn[:,7]<1; print('smallest relative defect when the best a<1:',mn[s,5].min() if s.any() else None)
