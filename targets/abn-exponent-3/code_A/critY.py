# Curated by Paata Ivanisvili
# critical points of Y = sum nu_e nu_j cot((b_e-a_j)/2); which ones belong to pairs (S,Sigma)?
import numpy as np, sys
from scipy.optimize import least_squares
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 0)
M,N=int(sys.argv[1]),int(sys.argv[2]); T=int(sys.argv[4]) if len(sys.argv)>4 else 2000
nb=np.array([1,-1]*M); na=np.array([1,-1]*N)
def Y(b,a): return np.sum(nb[:,None]*na[None,:]/np.tan((b[:,None]-a[None,:])/2))
def grad(v):
    b=v[:2*M]; a=v[2*M:]; s=nb[:,None]*na[None,:]/(2*np.sin((b[:,None]-a[None,:])/2)**2)
    return np.concatenate([-s.sum(1),s.sum(0)])
def comps(xe,nu,xb):
    """end points xe with signs nu -> disjoint intervals? and boundary values xb outside, 0 inside"""
    o=np.argsort(xe); s=nu[o]; x=xe[o]
    if not (np.all(s[::2]==s[0]) and np.all(s[1::2]==-s[0])): return None
    # intervals [l,r]: smallest must be a left end (sign -) or all signs reversed (orientation)
    I=[(x[2*i],x[2*i+1]) for i in range(len(x)//2)]
    if s[0]!=-1: return None
    for l,r in I:
        if np.any((xb>l+1e-6*(r-l))&(xb<r-1e-6*(r-l))): return None
    return I
found={}
for t in range(T):
    v0=rng.uniform(0,2*np.pi,2*M+2*N)
    r=least_squares(grad,v0,method='lm',xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=400)
    if np.abs(r.fun).max()>1e-9: continue
    v=np.mod(r.x-r.x[0],2*np.pi); b=v[:2*M]; a=v[2*M:]
    y=Y(b,a); ph=np.linspace(0,2*np.pi,20001)[:-1]+1e-5
    X=np.sum(na[None,:]/np.tan((ph[:,None]-a[None,:])/2),1); Z=np.sum(nb[None,:]/np.tan((ph[:,None]-b[None,:])/2),1)
    xe=np.sum(na[None,:]/np.tan((b[:,None]-a[None,:])/2),1); ze=np.sum(nb[None,:]/np.tan((a[:,None]-b[None,:])/2),1)
    best=None
    for sx in (1,-1):
        for sz in (1,-1):
            I=comps(sx*xe,nb,sx*X); K=comps(sz*ze,na,sz*Z)
            if I and K: best=(I,K)
    ok=best is not None and any(l<0<r for l,r in best[0]) and any(l<0<r for l,r in best[1])
    key=(round(abs(y),6),best is not None,ok)
    if key not in found: found[key]=[0,best,np.sort(v)]
    found[key][0]+=1
for k in sorted(found): 
    if k[1] or len(sys.argv)>5: print(k,found[k][0], None if found[k][1] is None else [[tuple(np.round(i,3)) for i in q] for q in found[k][1]])
print('number of different |Y|:',len(found),' min |Y|:',min(k[0] for k in found) if found else None)
