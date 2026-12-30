# Curated by Paata Ivanisvili
# Number of sign changes of T(f_t), 0<=t<=pi, for the random spherical harmonic of even degree n.
# T=+1 iff a component of {f>0} on the sphere contains a pair of antipodal points.
import sys, numpy as np
from scipy.ndimage import label
from scipy.special import lpmv, gammaln
def basis(n, th):
    x=np.cos(th); B=[]
    for m in range(n+1):
        lg=0.5*(gammaln(n-m+1)-gammaln(n+m+1))
        B.append(lpmv(m,n,x)*np.exp(lg)*(np.sqrt(2) if m else 1.0))
    return np.array(B)            # (n+1, nth)
def sample(B, ph, rng):
    n=B.shape[0]-1
    a=rng.standard_normal(n+1); b=rng.standard_normal(n+1)
    m=np.arange(n+1)[:,None]
    C=np.cos(m*ph[None,:]); S=np.sin(m*ph[None,:]); b[0]=0
    return (B*a[:,None]).T @ C+(B*b[:,None]).T @ S
def T(f):
    # grid theta_i=(i+1/2)pi/N, phi_j=2 pi j/(2M): antipode (N-1-i, j+M)
    N,P=f.shape; M=P//2
    pos=f>0
    lab,k=label(pos)
    parent=np.arange(k+1)
    def find(a):
        while parent[a]!=a:
            parent[a]=parent[parent[a]]; a=parent[a]
        return a
    for i in np.nonzero(pos[:,0]&pos[:,-1])[0]:
        a,b=find(lab[i,0]),find(lab[i,-1]); parent[a]=b
    for row in (0,N-1):           # near the poles all grid points of the row are close to each other
        l=[find(v) for v in np.unique(lab[row]) if v]
        for v in l[1:]: parent[find(v)]=find(l[0])
    root=np.array([find(a) for a in range(k+1)])
    L=root[lab]; A=np.roll(L[::-1],-M,axis=1)
    return 1 if np.any((L==A)&(L>0)) else -1
def changes(f,g,t0,t1,T0,T1,depth):
    if depth==0: return int(T0!=T1)
    tm=0.5*(t0+t1); Tm=T(np.cos(tm)*f+np.sin(tm)*g)
    return changes(f,g,t0,tm,T0,Tm,depth-1)+changes(f,g,tm,t1,Tm,T1,depth-1)
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for n,ns,steps in ((4,200,128),(8,200,128),(16,120,256),(32,60,512),(64,16,1024)):
        N=max(24,5*n); P=2*N; th=(np.arange(N)+.5)*np.pi/N; ph=np.arange(P)*2*np.pi/P
        B=basis(n,th); res=[]
        for _ in range(ns):
            f=sample(B,ph,rng); g=sample(B,ph,rng)
            v=[T(np.cos(t)*f+np.sin(t)*g) for t in np.linspace(0,np.pi,steps+1)]
            res.append(sum(v[i]!=v[i+1] for i in range(steps)))
        res=np.array(res); print(n,ns,steps,"mean",res.mean(),"+-",res.std()/np.sqrt(ns),"odd fraction",np.mean(res%2),"n^.75",n**.75,flush=True)
