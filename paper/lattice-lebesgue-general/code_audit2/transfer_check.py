# Curated by Paata Ivanisvili
"""Planned Section 7.1: the coset identity behind the transfer theorem, on an example. Evidence only."""
import numpy as np
rng=np.random.default_rng(7)
def norm(P,n=1024):
    a=np.zeros((n,n),complex); np.add.at(a,(P[:,0]%n,P[:,1]%n),1); return np.abs(np.fft.fft2(a)).mean()
def inW(x,y):   # disc with a horizontal inward cusp and an outward tip: regular boundary
    r=np.hypot(x,y); return ((r<1)&~((x>0.3)&(abs(y)<0.2*(x-0.3)**2)))|((x>=.9)&(x<1.3)&(abs(y)<.3*(1.3-x)**2))
th=.61; T=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])
for N,H in ((150.,6),(240.,6),(330.,11)):
    lam=N/H; A=np.rint(H*np.linalg.inv(T)).astype(int); b=rng.random(2)*5
    g=np.arange(-int(1.6*N)-3,int(1.6*N)+4); X,Y=np.meshgrid(g,g,indexing='ij'); R=np.argwhere(inW((X-b[0])/N,(Y-b[1])/N))+g[0]
    full=norm(R); best=0; same=0; tot=0; m=np.arange(-int(1.6*lam)-6,int(1.6*lam)+7); mm=np.stack(np.meshgrid(m,m,indexing='ij'),-1).reshape(-1,2)
    for x0 in rng.integers(0,H,(40,2)):
        k=mm@A.T+x0; sub=mm[inW((k[:,0]-b[0])/N,(k[:,1]-b[1])/N)]
        bx=np.linalg.solve(A,b-x0); q=(mm-bx)/lam; z=q@T; other=mm[inW(z[:,0],z[:,1])]
        s1={tuple(v) for v in sub}; s2={tuple(v) for v in other}; same+=(len(s1^s2)); tot+=1
        best=max(best,norm(sub,256))
    print("N=%d, H=%d, lambda=%.1f: norm of the full set %.3f, largest norm over 40 cosets %.3f (must be smaller); mean number of points in which a coset and the set lambda*TW+b_x0 differ: %.1f of %d"%(N,H,lam,full,best,same/tot,len(s2)))
