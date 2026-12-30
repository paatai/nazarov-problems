# Curated by Paata Ivanisvili
# Paper audit 1: test of the formula for z (Lemma 5.1) and of S(c-z) >= 2 pi A_lambda (5.19) for random polytopes in R^3, direction u = (0,0,1). Evidence only.
import numpy as np
from scipy.spatial import ConvexHull
from attack3 import data
def e(b): return b/(2*np.sqrt(1+b*b))-np.pi*b/12-b/6*np.arctan(b)
def test(P,ny=1200,nw=720):
    P=P-[0,0,P[:,2].min()]; P=P/P[:,2].max(); k=data(P); S=ConvexHull(P).area
    z=k['s'][2]-k['w']/3; c=k['b'][2]; H=ConvexHull(P); V=P[H.vertices]
    om=(np.arange(nw)+.5)*2*np.pi/nw; W=np.stack([np.cos(om),np.sin(om)],1)
    ys=np.linspace(0,1,ny+1); I=[(p,q) for i,p in enumerate(V) for q in V[i+1:] if p[2]!=q[2]]
    # section at height y: points of all segments between vertices (their convex hull is the section)
    B=np.full((ny+1,nw),-1e9); pr=V[:,:2] @ W.T
    for i in range(len(V)):
        for j in range(len(V)):
            if V[i,2]<V[j,2]:
                m=(ys>=V[i,2]-1e-12)&(ys<=V[j,2]+1e-12); t=((ys[m]-V[i,2])/(V[j,2]-V[i,2]))[:,None]; B[m]=np.maximum(B[m],(1-t)*pr[i]+t*pr[j])
    for i in range(len(V)):
        m=np.abs(ys-V[i,2])<1e-12; B[m]=np.maximum(B[m],pr[i])
    phi=B.mean(1); d=np.diff(B,axis=0)*ny; zf=1/3+e(d).mean()-np.pi/6*phi[0]
    a=np.linalg.norm(2*(((B[-1]-B[0])[:,None]*W).mean(0))); out=[]
    ym=(ys[1:]+ys[:-1])/2; f=(phi[1:]+phi[:-1])/2
    if 0<z<1:
        for l in (1.,.95,.8,.6):
            if l<1 and z>1/3: continue
            e0=1-np.sqrt(1-l*l); rho=1-e0+e0*(1+4*(z-ym)/(1-ym))*(ym<z); th=np.sqrt(1-l*l)/l; ea=np.sqrt(1+a*a)-l-np.sqrt(1-l*l)*a if a>th else 0
            A=l*((ym-z)*f).mean()-.5*(rho*f*f).mean()-ea*(np.maximum(z-ym,0)*f).mean(); out.append(S*(c-z)-2*np.pi*A)
    return z,zf,c,out
rng=np.random.default_rng(5); mz=0; ms=9; cnt=0
for t in range(400):
    n=int(rng.integers(5,14)); P=rng.normal(size=(n,3))*[rng.uniform(.05,2),rng.uniform(.05,2),1]; P[:,:2]+=np.outer(P[:,2],rng.normal(size=2)*rng.uniform(0,1.5))
    z,zf,c,out=test(P); mz=max(mz,abs(z-zf)); 
    if out: ms=min(ms,min(out)); cnt+=len(out)
    assert z<c, 'counterexample to Theorem 1 ?'
print('largest |z - formula (5.12)|: %.1e ; smallest S(c-z) - 2 pi A_lambda over %d cases: %.4f'%(mz,cnt,ms))
