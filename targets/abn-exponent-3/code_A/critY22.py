# Curated by Paata Ivanisvili
# all critical points of Y for (2,2): cyclic order, end points, |Y|
import numpy as np
from scipy.optimize import least_squares
rng=np.random.default_rng(5); M=N=2
nb=np.array([1,-1]*M); na=np.array([1,-1]*N)
def grad(v):
    b=v[:2*M]; a=v[2*M:]; s=nb[:,None]*na[None,:]/(2*np.sin((b[:,None]-a[None,:])/2)**2); return np.concatenate([-s.sum(1),s.sum(0)])
F={}
for t in range(1500):
    r=least_squares(grad,rng.uniform(0,2*np.pi,8),method='lm',xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=400)
    if np.abs(r.fun).max()>1e-9: continue
    v=np.mod(r.x,2*np.pi); b=v[:4]; a=v[4:]; C=1/np.tan((b[:,None]-a[None,:])/2); y=(nb[:,None]*na[None,:]*C).sum()
    xe=(C*na[None,:]).sum(1); ze=-(C*nb[:,None]).sum(0)
    lab=['Q+','Q-','Q+','Q-','P+','P-','P+','P-']; o=np.argsort(v); d=np.diff(np.append(v[o],v[o[0]]+2*np.pi)).min()
    key=round(abs(y),5)
    if key not in F: F[key]=[0,' '.join(lab[i] for i in o),np.round(xe,3),np.round(ze,3),round(d,5)]
    F[key][0]+=1
for k in sorted(F): print(k,*F[k])
