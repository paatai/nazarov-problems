# Section 7.3 for large N, n=1: lhs = sum X_k/P_k (exact) ; rhs = L1^{1/p}+L2^{1/p'} with the sup over all intervals bounded from both sides scale by scale.
# interval I, beta^{-k-1}<=|I|<beta^{-k}: spans of level-(k+2) cells inside two adjacent level-k cells (worst position), all self-similar -> depends on (c_{k+1},c_{k+2}) only.
import math
def run(gamma,beta,Ns,p,delta,rule):
    pp=p/(p-1); lb=math.log2(beta); X=lambda k:(1-gamma)*lb*k            # log2 X_k
    N=max(Ns); lP=[0.0]; P=1; c=[0]
    for k in range(1,N+1):
        r=2**(X(k)-lP[-1]); ck=max(1,math.ceil(r-1e-9)); c.append(ck); lP.append(lP[-1]+math.log2(ck))
    def pos(ck): return list(range(ck)) if rule=='first' else [(i*beta)//ck for i in range(ck)]
    from functools import lru_cache
    @lru_cache(None)
    def spans(a,b):                                                      # list of (length in units beta^-k, number of level k+2 cells) Pareto
        cells=[(x*beta+y)/beta**2 for x in pos(a) for y in pos(b)]; cells=cells+[1+t for t in cells] ; u=beta**-2; best={}
        for i in range(len(cells)):
            for j in range(i,len(cells)):
                best[j-i+1]=min(best.get(j-i+1,9),cells[j]-cells[i]+u)
        return sorted((l,m) for m,l in best.items())
    psi=lambda l2:(1+abs(l2))**(1+delta)
    m1=[-1e9]*(N+1); m2=[-1e9]*(N+1); lhs=0; out={}
    # end contributions for each N are recomputed: short intervals (inside one level-N cell), long intervals
    pre1=-1e9; pre2=-1e9; S=0
    scale=[]
    for k in range(0,N-1):
        a,b=c[k+1],c[k+2]; q1=q2=-1e9
        for l,m in spans(a,b):
            ll=math.log2(l)-k*lb; lw=math.log2(m)-lP[k+2]; t=(gamma-1)*ll+lw; w=lw-ll
            q1=max(q1,p*t+math.log2(psi(w))); q2=max(q2,pp*t+math.log2(psi(w)))
        scale.append((q1,q2))
    for N0 in Ns:
        S=sum(2**(X(k)-lP[k]) for k in range(N0+1)); a1=max(x[0] for x in scale[:max(1,N0-1)]); a2=max(x[1] for x in scale[:max(1,N0-1)])
        for e in range(0,4000):
            ll=-N0*lb-e/4; lw=-lP[N0]-e/4; t=(gamma-1)*ll+lw; w=lw-ll; a1=max(a1,p*t+math.log2(psi(w))); a2=max(a2,pp*t+math.log2(psi(w)))
            ll=e/4; t=(gamma-1)*ll; a1=max(a1,p*t+math.log2(psi(-ll))); a2=max(a2,pp*t+math.log2(psi(-ll)))
        rhs=2**(a1/p)+2**(a2/pp); print("  gamma=%.2f beta=%d p=%.1f delta=%.2f %s N=%5d: lhs %.1f, rhs %.1f, lhs/rhs %.3f, rhs/N^((1+d)/min) %.2f"%(gamma,beta,p,delta,rule,N0,S,rhs,S/rhs,rhs/N0**((1+delta)/min(p,pp))),flush=True)
for gamma,beta in ((.75,16),(.5,64),(.8,32)):
    for p,d in ((2.,.5),(1.5,.25),(3.,.25),(2.,.1)):
        for rule in ('first','spread'): run(gamma,beta,(10,100,1000,10000),p,d,rule)
