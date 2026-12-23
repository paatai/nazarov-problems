# Test (not a proof): number of components N(f_n) of random spherical harmonics on a grid, and its split by diameter.
# Components of the zero set <-> nodal domains except one (nodal tree). The diameter of a component is measured as the
# largest width (13 directions) of the domain just inside it; the root is the domain of largest width.
import numpy as np, sys, time
from math import lgamma,log
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def R_all(n,th):
    s=np.sin(th); c=np.cos(th); out=np.zeros((n+1,len(th)))
    for m in range(n+1):
        a=np.exp(.5*lgamma(2*m+1)-m*log(2)-lgamma(m+1)+m*np.log(np.maximum(s,1e-300))); b=np.zeros_like(a)
        for l in range(m,n): a,b=((2*l+1)*c*a-np.sqrt(max(l*l-m*m,0))*b)/np.sqrt((l+1)**2-m*m),a
        out[m]=a
    return out
dirs=np.array([(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1),(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1)],float); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
def domains(pos,conn):
    lab,k=label(pos,structure=np.ones((3,3)) if conn==8 else None); e=[]
    a,b=lab[:,0],lab[:,-1]; q=(a>0)&(b>0); e.append((a[q],b[q]))
    if conn==8:
        for s in (1,-1):
            b2=np.roll(b,s); q=(a>0)&(b2>0); q[0 if s==1 else -1]=False; e.append((a[q],b2[q]))
    for row in (0,-1):
        r=lab[row]; r=r[r>0]
        if len(r): e.append((np.full(len(r),r[0]),r))
    i=np.concatenate([x[0] for x in e])-1; j=np.concatenate([x[1] for x in e])-1
    nc,cl=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(k,k)),directed=False)
    out=np.zeros_like(lab); out[lab>0]=cl[lab[lab>0]-1]+1; return out,nc
def run(n,S,ppw=12,seed=0):
    rng=np.random.default_rng(seed+n); Nt=int(ppw*n/2); Np=2*Nt; th=(np.arange(Nt)+.5)*np.pi/Nt; ph=2*np.pi*np.arange(Np)/Np; R=R_all(n,th)
    X=np.stack([np.outer(np.sin(th),np.cos(ph)),np.outer(np.sin(th),np.sin(ph)),np.outer(np.cos(th),np.ones(Np))],-1); P=[X@d for d in dirs]
    N=[]; Lc=[]
    for _ in range(S):
        c=np.zeros((Nt,Np//2+1),complex); c[:,0]=rng.standard_normal()*R[0]
        z=(rng.standard_normal(n)-1j*rng.standard_normal(n))/np.sqrt(2); c[:,1:n+1]=(R[1:].T*z)
        f=np.fft.irfft(c,Np,axis=1)*Np; A,na=domains(f>0,4); B,nb=domains(f<=0,8); w=[]
        lab=(A+np.where(B>0,B+na,0)).ravel(); o=np.argsort(lab,kind='stable'); st=np.flatnonzero(np.r_[True,np.diff(lab[o])>0]); W=np.zeros(na+nb)
        for p in P:
            v=p.ravel()[o]; W=np.maximum(W,np.maximum.reduceat(v,st)-np.minimum.reduceat(v,st))
        w.append(W)
        w=np.sort(np.concatenate(w))[:-1]; N.append(na+nb-1); Lc.append(np.histogram(2*n*np.arcsin(np.minimum(w/2,1)),bins=[0,2,4,8,16,32,64,128,1e9])[0])
    return np.array(N),np.array(Lc)
if __name__=='__main__':
    print(' n  samples  mean/n^2   Var/n^2 (+-)     | Var(N_L)/n^2 for diameter in [0,2),[2,4),[4,8),[8,16),[16,32),[32,64),..')
    for n,S in ((10,1500),(20,1000),(40,600),(80,250)):
        t=time.time(); N,Lc=run(n,S); v=N.var(ddof=1)/n**2
        print(f'{n:3d} {S:5d}   {N.mean()/n**2:.4f}   {v:.4f} ({v*np.sqrt(2/S):.4f})  |',' '.join(f'{x:.4f}' for x in Lc.var(0,ddof=1)/n**2),f'  [{time.time()-t:.0f} s]',flush=True)
