# Curated by Paata Ivanisvili
"""Control of Proposition 9.1 of the optional diff (floating point, not used in any proof).  Line model with the metric |p - y|, p = 0,
random and adversarial families b_n(y) on 13, 25 and 49 dyadic scales.  Printed: the largest quotient sum n^a M'_n(p) / sum n^a M_n(p)
(Step 3 claims a bound that does not depend on the number of scales) and the largest sum in (1.4) for the widths of Step 2 (bound 1/4)."""
import numpy as np
rng=np.random.default_rng(2)
def run(al,J,lam,kind,Y=400):
    gam=al+1; n=2.0**np.arange(J+1)
    # points y at distances u*n0^{-1/2}
    n0=2.0**(rng.random(Y)*J); u=np.exp(rng.normal(size=Y)*1.0)*rng.choice([1,2,4],Y); y=u/np.sqrt(n0)*rng.choice([-1,1],Y); y[0]=0
    lb=np.full((Y,J+1),-1e9)
    for i in range(Y):
        c=np.log2(n0[i])
        if kind=='plateau':   # constant b up to a late time m, with n0^al b of order one
            m=min(J,int(c+rng.integers(0,J))); lb[i,:m+1]=-al*c+rng.normal()
        elif kind=='steps':
            v=0.
            for k in range(J+1):
                if rng.random()<.25: v-=rng.exponential(2*al*2)
                lb[i,k]=v-al*2*rng.random()
            lb[i]=np.minimum.accumulate(lb[i])
        else:
            m=rng.integers(0,J+1); lb[i,:m+1]=-al*m*rng.random()-al*rng.random()*c
    lb=np.minimum(lb,0)
    dist=abs(y[:,None]-y[None,:]); eps=np.empty((Y,J+1))
    for k in range(J+1): eps[:,k]=np.max(lb[None,:,k]-2*al*np.log2(1+np.sqrt(n[k])*dist),axis=1)
    e=2.0**eps; M=np.empty_like(e); prev=np.ones(Y)
    for k in range(J+1): M[:,k]=(1-2**-gam)*e[:,k]+2**-gam*prev; prev=M[:,k]
    j=np.zeros((Y,J+1),int); ext=np.concatenate([M,np.zeros((Y,J+1))],1)
    # beyond J continue M by the slowest decay 2^-gam
    for k in range(J+1): ext[:,J+1+k]=ext[:,J+k]*2**-gam
    for k in range(J+1):
        for t in range(1,k+1):
            ok=ext[:,k-t]<=2*ext[:,k+t]; j[:,k]=np.where(ok,t,j[:,k])
    om=np.sqrt(np.log(2+j)); w=2*lam*om
    Mp=np.array([max(M[(np.sqrt(n[k])*abs(y)<=w[:,k]),k].max(),M[0,k]) for k in range(J+1)])
    r=(n**al*Mp).sum()/(n**al*M[0]).sum()
    # widths
    mx=0
    for i in range(0,Y,7):
        for m in range(0,J+1,3):
            th=(M[i,:m+1]/M[i,m])**(1/(2*al)); s=lam*(om[i,:m+1]+th-1); mx=max(mx,np.exp(-s**2).sum())
    return r,mx
for al in (.5,1.,2.):
    for kind in ('plateau','steps','mixed'):
        out=[]
        for J in (12,24,48): 
            v=[run(al,J,2.5,kind) for _ in range(12)]; out.append((max(a for a,b in v),max(b for a,b in v)))
        print(f"alpha={al} {kind:8s} max ratio for 12,24,48 scales:",' '.join('%.2f'%a for a,b in out),'  largest sum in (1.4):',' '.join('%.3f'%b for a,b in out),flush=True)
