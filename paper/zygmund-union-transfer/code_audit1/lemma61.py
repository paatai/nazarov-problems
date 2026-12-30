# Curated by Paata Ivanisvili
# Paper audit 1 (zygmund-union-transfer): numerical test of Lemma 6.1 and of the step (6.5) data (evidence only).
import numpy as np, itertools, math
from collections import Counter, defaultdict
rng=np.random.default_rng(7)
def R(S):
    c=Counter(a-b for a in S for b in S if a!=b); return max(c.values(),default=1)
worst1=worst2=0
for trial in range(300):
    J=int(rng.integers(2,4)); size=int(rng.integers(12,22))
    base=np.cumsum(rng.integers(1,400,size=size))
    parts=[]; used=set()
    for j in range(J):
        P=[int(b+rng.integers(0,3)+j*rng.integers(0,2)) for b in base]; P=sorted(set(P)-used); used|=set(P); parts.append(P)
    Lam=[x for P in parts for x in P]; idx={x:i for i,x in enumerate(Lam)}; n=len(Lam)
    r=max(R(P) for P in parts); eps1=.95; I=math.ceil(2/eps1); N=max(I*I*r,1)
    if N>n: continue
    N=int(rng.integers(N,n+1))
    Q,_=np.linalg.qr(rng.normal(size=(n,N))+1j*rng.normal(size=(n,N)))
    rho=Q @ Q.conj().T/N
    # special pairs: random mixed pairs, d = smallest admissible value through an orientation (greedy degeneracy bound)
    mixed=[(a,b) for i in range(J) for j in range(i+1,J) for a in parts[i] for b in parts[j] if abs(a-b)<6 or rng.random()<.02]
    deg=Counter(); 
    for a,b in mixed:
        deg[a if deg[a]<deg[b] else b]+=1
    d=max(deg.values(),default=1)       # every point receives at most d pairs, so (a) holds with this d
    w=defaultdict(complex)
    for a,b in mixed:
        w[a-b]+=rho[idx[a],idx[b]]; w[b-a]+=rho[idx[b],idx[a]]
    tot=sum(abs(v)**2 for v in w.values()); worst1=max(worst1,tot/(4*J*d))
    rl={x:rho[idx[x],idx[x]].real for x in Lam}
    def rY(rr,j): return sum(rl[x] for x in Lam if x+rr in set(parts[j]))
    S={rr for rr in w if any(max(rY(rr,j),rY(-rr,j))>eps1 for j in range(J))}
    rest=sum(abs(v)**2 for k,v in w.items() if k not in S)
    assert len(S)<=2*J*I
    worst2=max(worst2,rest/(4*J*d*eps1))
print('Lemma 6.1: largest quotients',round(worst1,4),round(worst2,4),'(must be <= 1)')
