# Curated by Paata Ivanisvili
# Deterministic part of Lemma 16: for all b < a < N
#   |U_{l>a} I_l(a)| <= |(U_{l>b,l!=a} I_l(b)) \ I_a(b)| + 1/2 + K + 3 + u,  u = |{s <= log D : exists l>a, R_l > e^s, |x_a-x_l| < e^{s-K}}| .
# Also: I_l(a) does not meet I_a(b). Random multi-scale sequences; K >= 3 suffices for the geometric steps.
import numpy as np
rng=np.random.default_rng(5)
def union(iv): 
    iv=sorted([i for i in iv if i[1]>i[0]]); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
ln=lambda U: sum(b-a for a,b in U)
def cut(U,J):                                                     # U \ J
    out=[]
    for a,b in U:
        if J[1]<=J[0] or b<=J[0] or a>=J[1]: out.append([a,b]); continue
        if a<J[0]: out.append([a,J[0]])
        if b>J[1]: out.append([J[1],b])
    return out
def points(n):
    kind=rng.integers(4)
    if kind==0: r=np.exp(-rng.uniform(0,60,n)); return .45*r*np.exp(2j*np.pi*rng.random(n))                      # accumulation at 0
    if kind==1:                                                                                                  # random tree in double precision
        z=np.zeros(n,complex); s=.3
        for _ in range(rng.integers(2,6)): z=z+s*np.exp(2j*np.pi*rng.integers(0,rng.integers(2,5),n)/5); s*=np.exp(-rng.uniform(1,7))
        return z+s*(rng.random(n)+1j*rng.random(n))
    if kind==2: r=np.sort(np.exp(-rng.uniform(0,60,n)))[::rng.choice([-1,1])]; return .45*r*np.exp(2j*np.pi*rng.random(n))   # monotone radii
    c=.3*np.exp(2j*np.pi*rng.random(4)); r=np.exp(-rng.uniform(0,28,n)); return c[rng.integers(0,4,n)]*rng.choice([0,1],n)+r*.2*np.exp(2j*np.pi*rng.random(n))
worst={}; meets=0; cnt=0; big=0
for trial in range(6000):
    N=int(rng.integers(4,40)); x=points(N+1); d=np.abs(x[:,None]-x[None,:]); 
    if (d+np.eye(N+1)).min()<1e-300: continue
    K=float(rng.choice([3.,4.,6.])); R=[d[l,l+1:].min() for l in range(N)]; lR=np.log(R); ld=np.log(d+np.eye(N+1))
    I=lambda b,l: (ld[b,l]+K,lR[l]) if lR[l]>K+ld[b,l] else (0.,0.)
    for _ in range(12):
        b=int(rng.integers(0,N-1)); a=int(rng.integers(b+1,N)); lD=ld[a,b]
        Ua=union([I(a,l) for l in range(a+1,N)]); J=I(b,a); Ub=cut(union([I(b,l) for l in range(b+1,N) if l!=a]),J)
        u=ln(union([(ld[a,l]+K,min(lR[l],lD)) for l in range(a+1,N)])); v=ln(Ua)-ln(Ub)-(.5+K+3+u); worst[K]=max(worst.get(K,-1e9),ln(Ua)-ln(Ub)-u); cnt+=1; big+=ln(Ua)>K+4
        meets+=any(min(q[1],J[1])-max(q[0],J[0])>1e-9 for q in Ua) if J[1]>J[0] else 0
print("pairs (b,a):",cnt," with |U I_l(a)| > K+4:",big," violations of disjointness:",meets)
for K in sorted(worst): print("K=%.0f: largest |U I_l(a)|-|U I_l(b) minus I_a(b)|-u = %.3f, allowed K+3.5 = %.1f"%(K,worst[K],K+3.5))
