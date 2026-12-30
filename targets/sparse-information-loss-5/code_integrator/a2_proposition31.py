# Curated by Paata Ivanisvili
# Numerical control of Proposition 3.1 of paper/multilinear-llogl (m = 2); evidence only, not used in a proof.
# Usage: python3 a2_proposition31.py SEED GRID   with GRID = uniform or graded (graded: large masses far from J).
# A random search looks for f >= 0 with a small delta-quantile of (f^2+|Rf|)/<f>_J^2 on J. The proposition says that it is bounded from below.
# Setting (m = 2): J = (-1,1), f step function on a grid of (-L,L), values c_k >= 0.
# V = 2 R f from the exact formula: phi(x,0) = -sum c_k c_l [[K]], d_a K(a,b) = asinh(b/|a|), K antiderivative of (a^2+b^2)^(-1/2).
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def setup(edges,x):
    a=x[:,None]-edges[None,:]                      # distances to the cell end points
    A=a[:,:,None]; B=a[:,None,:]
    D=np.arcsinh(B/np.abs(A))                      # d_a K; (d_a+d_b)K = D + D^T
    S=D+np.transpose(D,(0,2,1))
    M=S[:,1:,1:]-S[:,:-1,1:]-S[:,1:,:-1]+S[:,:-1,:-1]
    return -M                                      # V(x) = c^T M_x c
def ratio(c,M,ink,h,nJ,delta):
    V=np.einsum('xkl,k,l->x',M,c,c); fx=c[ink]; av=(c*nJ).sum()/2
    g=(fx**2+np.abs(V)/2)/av**2
    return np.quantile(g,delta)
GR={'uniform':np.linspace(-4,4,33),'graded':np.unique(np.concatenate([np.linspace(-1,1,25),2.0**np.arange(0.5,7,0.5),-2.0**np.arange(0.5,7,0.5)]))}
for name,edges in [(sys.argv[2],GR[sys.argv[2]])]:
    mid=(edges[1:]+edges[:-1])/2; h=np.diff(edges); x=-1+2*(np.arange(400)+0.5)/400+1e-7
    M=setup(edges,x); ink=np.searchsorted(edges,x)-1; nJ=np.where(np.abs(mid)<1,h,0)
    for delta in (0.25,0.05):
        best=1e9
        for trial in range(12):
            c=np.exp(rng.normal(size=len(mid))*rng.choice([0.5,2,4])); c[rng.random(len(mid))<rng.choice([0,0.5])]=1e-9
            if (c*nJ).sum()<1e-6: c[np.argmax(nJ)]=1
            r=ratio(c,M,ink,h,nJ,delta); s=1.0
            for it in range(2500):
                d=c.copy(); k=rng.integers(len(c),size=rng.integers(1,4)); d[k]=d[k]*np.exp(s*rng.normal(size=len(k)))+(rng.random()<0.1)*rng.random()*d.max()
                q=ratio(d,M,ink,h,nJ,delta)
                if q<r: c,r=d,q
                elif it%500==499: s*=0.6
            best=min(best,r)
        print(name,'delta',delta,'smallest delta-quantile of (f^2+|Rf|)/<f>^2:',round(best,5),flush=True)
