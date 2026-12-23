# n = 3: log Phi(K) / ||grad log rho||^2 for isotropic polytopes near the ball (inscribed and circumscribed), and the hexagon quotient 2/5 of Remark 4.8.
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(2)
N=220; x,w=np.polynomial.legendre.leggauss(N); ph=(np.arange(2*N)+.5)*np.pi/N
sph=lambda x,p: np.stack([np.sqrt(1-x**2)*np.cos(p),np.sqrt(1-x**2)*np.sin(p),x],-1)
X,P=np.meshgrid(x,ph,indexing='ij'); T=sph(X,P).reshape(-1,3); W=np.repeat(w,2*N)/(4*N)
n2=26; x2,w2=np.polynomial.legendre.leggauss(n2); p2=(np.arange(2*n2)+.5)*np.pi/n2; X2,P2=np.meshgrid(x2,p2,indexing='ij'); U=sph(X2,P2).reshape(-1,3); W2=np.repeat(w2,2*n2)/(4*n2)
tt=(np.arange(500)+.5)*np.pi/500
def fr(u):
    e=np.eye(3)[np.argmin(np.abs(u))]; a=np.cross(u,e); a/=np.linalg.norm(a); return a,np.cross(u,a)
def rg(eq,off,th):
    r=np.empty(len(th)); g=np.empty(len(th))
    for i in range(0,len(th),4000):
        M=th[i:i+4000]@eq.T; k=(M/off).argmax(1); m=M[np.arange(len(k)),k]; r[i:i+4000]=off[k]/m; g[i:i+4000]=1/m**2-1
    return r,g
def data(V):
    for _ in range(3):
        H=ConvexHull(V); eq,off=H.equations[:,:3],-H.equations[:,3]; r,_g=rg(eq,off,T); l,O=np.linalg.eigh(np.einsum('i,ij,ik->jk',W*r**5,T,T)); V=V@(O@np.diag(l**-.5)@O.T)
    H=ConvexHull(V); eq,off=H.equations[:,:3],-H.equations[:,3]; r,g=rg(eq,off,T); s=H.area/(4*np.pi); v=H.volume/(4*np.pi/3)
    a=np.array([np.mean(rg(eq,off,np.outer(np.cos(tt),p)+np.outer(np.sin(tt),q))[0]**2) for p,q in map(fr,U)])
    lp=3*np.log(s)+4*np.log(W2@a**3)-2*np.log(v)-3*np.log(W2@a**4); f=np.log(r); h=np.max(T@V.T,axis=1)
    return r.max()/r.min(),lp,W@g,W@(f-W@f)**2,W@(np.log(h)-f)
for m in (20,60,200):
    Y=rng.normal(size=(m,3)); Y/=np.linalg.norm(Y,axis=1)[:,None]
    for _ in range(60):                                        # spread the points (repulsion)
        Z=np.vstack([Y,-Y]); D=Y[:,None]-Z[None]; d=np.linalg.norm(D,axis=2)+1e-9; d[d<1e-6]=1e9; Y=Y+.4/m**.5*np.sum(D/d[...,None]**4,axis=1)/np.max(np.linalg.norm(np.sum(D/d[...,None]**4,axis=1),axis=1)); Y/=np.linalg.norm(Y,axis=1)[:,None]
    Vi=np.vstack([Y,-Y]); H=ConvexHull(Vi); Vc=H.equations[:,:3]/(-H.equations[:,3:4])           # inscribed; its polar is circumscribed
    for name,V in (('inscribed',Vi),('circumscribed',Vc)):
        q,lp,g,var,EG=data(V); print(f'{name:14s} m={2*m:5d} R/r={q:.4f} log Phi={lp:.5f} |grad|^2={g:.5f} quotient={lp/g:.3f} (claim >= 3/8)   E G/|grad|^2={EG/g:.3f}',flush=True)
