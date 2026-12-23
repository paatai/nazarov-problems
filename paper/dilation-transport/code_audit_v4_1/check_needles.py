# Curated by Paata Ivanisvili
# Numerical check (evidence only) of the step "Lemma 11.1 on a needle": for random kappa-concave densities on (0,1) and random source sets C
# (finite unions of intervals) the largest mu(B), B = complement of A, under condition (1.9) for the increasing map T is computed by linear programming.
# B is replaced by a density beta with values in [0,1], constant on the cells of a grid that contains the end points of C and their images under T.
# For such beta it suffices to impose (1.9) at the end points of the gaps of C (Lemma 8.2) and at the grid points y (both sides are linear in y on a cell),
# so the linear program is exact up to the quadrature of the density. Theorem: 1 - max mu(B) >= phi(mu(C)).
import sys
import numpy as np
from scipy.optimize import linprog
seed=int(sys.argv[1]) if len(sys.argv)>1 else 11
rng=np.random.default_rng(seed)
def make(kap):
    k=int(rng.integers(1,4)); sl=rng.normal(size=k)*3; ic=rng.random(k)*2+0.2; c=rng.random(k)
    def p(x):
        L=ic[:,None]+sl[:,None]*(x[None,:]-c[:,None])
        if kap==0: return np.exp(np.min(L,axis=0))
        g=np.maximum(np.min(L,axis=0),0) if kap>0 else np.maximum(np.max(L,axis=0),0.05)
        r=kap/(1-kap); out=np.zeros_like(g); q=g>0; out[q]=g[q]**(1/r); return out
    return p
def phi(k,d,u): return u**d if k==0 else (d*u**k+1-d)**(1/k)
fine=np.linspace(0,1,400001)
worst=np.inf; rows=[]; runs=0
for trial in range(400):
    kap=[0.5,1/3,0.25,0.0,-0.5,-1.0,-2.0][int(rng.integers(7))]; d=0.03+0.94*rng.random()
    p=make(kap)(fine); pos=np.nonzero(p>0)[0]
    if len(pos)<1000: continue
    F=np.concatenate([[0],np.cumsum((p[1:]+p[:-1])/2)]); F/=F[-1]
    lo,hi=fine[pos[0]],fine[pos[-1]]
    if hi-lo<0.2: continue
    j=int(rng.integers(1,5)); cuts=np.sort(lo+(hi-lo)*rng.random(2*j))
    if rng.random()<0.3: cuts[0]=lo
    if rng.random()<0.3: cuts[-1]=hi
    Fx=lambda x: np.interp(x,fine,F)
    ints=[(cuts[2*q],cuts[2*q+1]) for q in range(j)]
    s=sum(Fx(b)-Fx(a) for a,b in ints)
    if not 0.02<s<0.98: continue
    FC=lambda x: sum(max(Fx(min(x,b))-Fx(a),0) for a,b in ints if x>a)/s
    finv=lambda t: np.interp(t,F[pos[0]:pos[-1]+1],fine[pos[0]:pos[-1]+1])
    gaps=[]; prev=lo
    for a,b in ints:
        if a>prev+1e-12: gaps.append((prev,a))
        prev=b
    if hi>prev+1e-12: gaps.append((prev,hi))
    if not gaps: continue
    zs=[float(finv(FC((a+b)/2))) for a,b in gaps]
    nodes=np.unique(np.concatenate([np.linspace(lo,hi,161),cuts,zs])); nodes=nodes[(nodes>=lo)&(nodes<=hi)]
    w=np.diff(nodes); m=np.diff(Fx(nodes)); mid=(nodes[1:]+nodes[:-1])/2
    inC=np.zeros(len(w),bool)
    for a,b in ints: inC|=(mid>a)&(mid<b)
    A=[];bb=[]
    for (a,b),z in zip(gaps,zs):
        if b<hi-1e-12 and z<b:       # b in C, T(b)=z
            for y in nodes[(nodes>=z-1e-13)&(nodes<b-1e-13)]:
                A.append(np.where((mid>y)&(mid<b),w,0)); bb.append(d*(b-y))
        if a>lo+1e-12 and z>a:       # a in C, T(a)=z
            for y in nodes[(nodes<=z+1e-13)&(nodes>a+1e-13)]:
                A.append(np.where((mid<y)&(mid>a),w,0)); bb.append(d*(y-a))
    A=np.array(A); bb=np.array(bb)
    res=linprog(-m,A_ub=A,b_ub=bb,bounds=list(zip(np.zeros(len(w)),np.where(inC,0.0,1.0))),method='highs')
    gap=(1+res.fun)-phi(kap,d,s); rows.append((gap,kap,d,s,len(gaps))); runs+=1
rows.sort()
print("seed %d, runs: %d; min of mu(A)-phi(mu(C)): %.2e (theorem: >= 0)"%(seed,runs,rows[0][0]))
print("five smallest (gap,kappa,delta,mu(C),number of gaps):",[tuple(float('%.3g'%v) for v in r) for r in rows[:5]])
