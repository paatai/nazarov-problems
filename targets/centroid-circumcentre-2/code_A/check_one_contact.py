# Curated by Paata Ivanisvili
"""Independent sanity test (floating point, evidence only) of the one-contact inequality in R^3: random convex polytopes K in the ball with 0,e in K, random v with sigma=<e,v> >= -0.36.
I(K)= int_S F_e(theta,rho_K(theta)) dtheta must be <= 0; also int_S h(rho_K) <= 0 if sigma<=-0.36. Includes thin bodies near the extremal ones and a local ascent."""
import numpy as np, sys, time
from scipy.spatial import ConvexHull
eta=0.7961100227457248; kap=np.sqrt(1-eta**2); c=.75*eta; g=(2*kap+1)/eta; rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def sphere(v,nY,nP):       # quadrature adapted to v: split at Y=eta
    x,w=np.polynomial.legendre.leggauss(nY); a=np.linalg.svd(v[None])[2][1:]; p=(np.arange(nP)+.5)/nP*2*np.pi; T=[];Wt=[]
    for lo,hi in ((-1,0),(0,eta),(eta,1)):
        Y=(lo+hi)/2+(hi-lo)/2*x; ww=(hi-lo)/2*w; s=np.sqrt(1-Y*Y)
        T.append((Y[:,None,None]*v+s[:,None,None]*(np.cos(p)[None,:,None]*a[0]+np.sin(p)[None,:,None]*a[1])).reshape(-1,3)); Wt.append(np.repeat(ww,nP)*2*np.pi/nP)
    return np.concatenate(T),np.concatenate(Wt)
def value(P,e,v,T,W,plain):
    H=ConvexHull(np.vstack([P,[0,0,0],e])); N=H.equations[:,:3]; b=np.maximum(-H.equations[:,3],0); D=T@N.T
    with np.errstate(divide='ignore',invalid='ignore'): r=np.where(D>1e-12,b/D,np.inf).min(1)
    r=np.minimum(r,1.); Y=T@v; h=r**3*(r*Y-eta)
    if plain: return (h*W).sum()
    sg=e@v; n=(T-Y[:,None]*v)/np.sqrt(1-Y*Y)[:,None]; chi=n@e; hm=-(c/np.maximum(Y,1e-9))**3*eta/4; cone=Y>eta; M=np.where(cone&(r*Y>c),(h-hm)/(Y-eta-hm),0.)
    return (((1+chi)*h-np.where(cone,(chi+g*sg)*(Y-eta)*M,0.))*W).sum()
def proj(P): return P/np.maximum(1,np.linalg.norm(P,axis=1))[:,None]
best={'weighted':-9,'plain':-9}; t0=time.time(); n=0
v=np.array([0,0,1.]); T,W=sphere(v,60,200); TF,WF=sphere(v,120,1200)
while time.time()-t0<float(sys.argv[2]) if len(sys.argv)>2 else 60:
    plain=rng.random()<.3; sg=rng.uniform(-.61,-.36) if plain else rng.choice([rng.uniform(-.36,1),rng.normal()*.08]); e=np.array([np.sqrt(1-sg*sg),0,sg]); k=int(rng.integers(2,9))
    if rng.random()<.6:      # near the plane (e,v), upper part
        al=rng.uniform(-1.2,1.2,k); P=np.c_[np.sin(al),rng.normal(size=k)*rng.choice([.01,.05,.2]),np.cos(al)]
        if rng.random()<.5: P=np.vstack([P,-e])
    else: P=rng.normal(size=(k,3)); P[:,2]=np.abs(P[:,2])*rng.choice([1,2])
    P=proj(P)
    try: cur=value(P,e,v,T,W,plain)
    except Exception: continue
    st=.2
    for it in range(25):
        Q=proj(P+st*rng.normal(size=P.shape)*(rng.random((len(P),1))<.5))
        try: z=value(Q,e,v,T,W,plain)
        except Exception: continue
        n+=1
        if z>cur: P,cur=Q,z
        else: st*=.9
    key='plain' if plain else 'weighted'; best[key]=max(best[key],value(P,e,v,TF,WF,plain)/ConvexHull(np.vstack([P,[0,0,0],e])).volume)
print('evaluations %d ; largest value of integral/volume after re-evaluation on the fine grid: weighted (sigma>=-0.36) %.3e , unweighted (sigma<=-0.36) %.3e ; both must be <= 0'%(n,best['weighted'],best['plain']))
