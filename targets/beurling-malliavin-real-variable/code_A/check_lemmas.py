# Curated by Paata Ivanisvili
# Sanity checks quoted in constructor_A.md, Section 4.5, Remark 4 (evidence only, not used in any proof).
# sanity checks (evidence only): (1) tree lemma, (2) size function ell, (3) h of Phi
import numpy as np, math, random
random.seed(1); np.random.seed(1)
# (1) tree lemma: V on 2^n leaves; minimal measure by recursion M_Q(s)
def solve(V):
    n=int(round(math.log2(len(V))))
    # M function by recursion with bisection
    def M(lo,hi,s):
        if hi-lo==1: return max(V[lo]-s,0.0)
        mid=(lo+hi)//2
        a,b=0.0,sum(max(v-s,0) for v in V[lo:hi])+1e-15
        for _ in range(60):
            m=(a+b)/2
            if m-M(lo,mid,s+m)-M(mid,hi,s+m)>0: b=m
            else: a=m
        return (a+b)/2
    return M(0,len(V),0.0)
worst=0
for trial in range(60):
    n=random.choice([1,2,3])
    N=2**n
    beta={}
    V=[0.0]*N
    for g in range(n):
        for k in range(2**g):
            b=np.random.exponential()*random.choice([0,1,1,3])
            beta[(g,k)]=b
            for x in range(k*N//2**g,(k+1)*N//2**g): V[x]+=b
    m=solve(V)
    worst=max(worst,m/math.sqrt(sum(b*b for b in beta.values())+1e-30))
print("tree lemma: max mass/||beta|| =",worst,"(should be <=1)")
# (2) sup_x int ell/(ell^2+(x-t)^2) dt for random disjoint cells
def test_ell():
    cells=[];
    J=1.0
    def rec(l,r):
        L=r-l
        if L<2**-12: return
        if random.random()<0.12 and L<0.1: cells.append((l,r)); return
        m=(l+r)/2
        rec(l,m); rec(m,r)
    rec(0.0,1.0)
    if not cells: return 0,0
    c=np.array([(a+b)/2 for a,b in cells]); L=np.array([b-a for a,b in cells])
    t=(np.arange(60000)+.5)/60000*3-1
    ell=np.zeros_like(t)
    for ci,Li in zip(c,L): ell=np.maximum(ell,Li*(1+abs(t-ci)/Li)**-1.5)
    dt=t[1]-t[0]; mask=(t>=0)&(t<1)
    best=0
    for x in np.concatenate([c[:200],np.random.rand(100)*1.4-.2]):
        best=max(best,np.sum(ell[mask]/(ell[mask]**2+(x-t[mask])**2))*dt)
    return best, np.sum(ell)*dt/np.sum(L**2)
print("ell: max integral, int ell/sum|c|^2:",[tuple(round(v,3) for v in test_ell()) for _ in range(8)])
