# Curated by Paata Ivanisvili
# GL-invariant candidate: I(K) = avg of log(hA) w.r.t. cone measure of K° minus avg w.r.t. cone measure of K (>= 0 ?)
from lab import *
from t1 import bodies
from scipy.spatial import ConvexHull
import sys
def facets(K):
    V=K.V; hull=ConvexHull(V); eq=hull.equations; ar=hull.area if False else None
    # facet areas by grouping simplices
    n=eq[:,:3]; d=-eq[:,3]; P=V[hull.simplices]; a=.5*np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)
    return n,d,a,hull.volume
def circ(K,u,M=720):
    a=np.where(np.abs(u[:,:1])<.7,[[1.,0,0]],[[0,1.,0]]); e1=np.cross(u,a); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(u,e1)
    th=(np.arange(M)+.5)*np.pi/M; out=np.zeros(len(u))
    for i in range(0,len(u),250):
        w=e1[i:i+250,None]*np.cos(th)[None,:,None]+e2[i:i+250,None]*np.sin(th)[None,:,None]; r,_=K.rad(w); out[i:i+250]=(r**2).mean(1)*np.pi
    return out
rng=np.random.default_rng(1)
if __name__=='__main__':
  for name,K in bodies().items():
    K=pos(K); q,_=np.linalg.qr(rng.normal(size=(3,3))); u=fib(2000)@q.T
    h,x=K.sup(u); A=circ(K,u); H=np.log(h*A); mu=h**-3.; volo=4*np.pi/3*mu.mean(); av1=(H*mu).sum()/mu.sum()
    n,d,a,vol=facets(K); Hf=np.log(d*circ(K,n)); wt=a*d; av2=(Hf*wt).sum()/wt.sum(); P=vol*volo; de=np.log(16*np.pi**2/9/P); C0=np.log((3*np.pi**2/4*vol**2/volo)**(1/3)); gam=np.exp(H)/vol
    print('%-16s Santalo deficit %.4f | I(K) %.4f  I/deficit %.3f | max H-logC0 %.4f  | hA/|K| %.4f..%.4f, avgK° %.4f avgK %.4f'%(name,de,av1-av2,(av1-av2)/de,H.max()-C0,gam.min(),gam.max(),np.exp(av1)/vol,np.exp(av2)/vol),flush=True)
