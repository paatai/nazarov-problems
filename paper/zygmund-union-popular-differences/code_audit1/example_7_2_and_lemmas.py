# Curated by Paata Ivanisvili
# Paper audit 1: Proposition 7.2(a) for small L, V; Lemma 2.4; potentials of Corollary 1.7; inequality in Step 2 of Section 6. Finite checks only.
import random, itertools, math
from collections import defaultdict
random.seed(20261230)
def test72(L,V):
    H=(L*V*V)**4+1
    for attempt in range(50):
        x1={(s,t):random.randint(1,H) for s in range(1,V+1) for t in range(1,V+1)}
        r={(i,v):random.randint(100**i*H,2*100**i*H) for i in range(1,L) for v in range(1,V+1)}
        x={}
        for z in x1:
            x[(1,z)]=x1[z]
            for i in range(1,L):
                v=z[0] if i%2==1 else z[1]
                x[(i+1,z)]=x[(i,z)]+r[(i,v)]
        # linear forms
        def form(i,z):
            d=defaultdict(int); d[('x',z)]+=1
            for k in range(1,i):
                d[('r',k,z[0] if k%2==1 else z[1])]+=1
            return d
        keys=list(x)
        diffs=defaultdict(set)
        ok=True
        for a in keys:
            for b in keys:
                val=x[a]-x[b]
                fa=form(*a); fb=form(*b)
                f=defaultdict(int)
                for k in fa: f[k]+=fa[k]
                for k in fb: f[k]-=fb[k]
                ff=tuple(sorted((str(k),c) for k,c in f.items() if c))
                diffs[val].add(ff)
        if any(len(s)>1 for s in diffs.values()): continue
        A=[x[k] for k in keys if k[0]%2==1]; B=[x[k] for k in keys if k[0]%2==0]
        assert not set(A)&set(B) and len(set(A))==len(A) and len(set(B))==len(B)
        def R(S):
            c=defaultdict(int)
            for a in S:
                for b in S:
                    if a!=b: c[a-b]+=1
            return max(c.values())
        assert R(A)==1 and R(B)==1
        c=defaultdict(int)
        for a in A:
            for b in B: c[a-b]+=1
        pop={ (-r[(i,v)] if i%2==1 else r[(i,v)]) for (i,v) in r}
        assert len(pop)==(L-1)*V
        for d,m in c.items():
            assert (m==V) if d in pop else (m==1), (L,V,d,m)
        assert all(d in c for d in pop)
        # paths: consecutive, increasing
        return attempt
    return None
for L in range(2,8):
    for V in range(2,5 if L<6 else 4):
        print('7.2(a)',L,V,'generic choice found at attempt',test72(L,V))
# Lemma 2.4
worst=9
for _ in range(20000):
    m=random.random(); r=random.choice([1,2,3,5]); ph=random.random()*2*math.pi
    # random union of cells
    N=600; k=max(1,int(m*N)); cells=random.sample(range(N),k)
    I=sum(1+math.cos(2*math.pi*r*(c+.5)/N+ph) for c in cells)/N
    mm=k/N; b=mm-math.sin(math.pi*mm)/math.pi
    worst=min(worst,I-b)
print('Lemma 2.4 min slack',worst)
# potentials in Corollary 1.7
for first in 'AB':
    for t in range(1,12):
        pot={}
        for j in range(1,t+1):
            typ=first if j%2==1 else ('B' if first=='A' else 'A')
            if first=='A': pot[j]=((j-1)//2 if j%2==1 else j//2-1)
            else: pot[j]=((j-1)//2 if j%2==1 else j//2)
        for j in range(1,t):
            lo,hi=j,j+1
            tl=first if lo%2==1 else ('B' if first=='A' else 'A')
            if tl=='A': assert pot[lo]-pot[hi]==0   # a<b
            else: assert pot[hi]-pot[lo]==1         # a>b
print('potentials ok')
# inequality of Step 2
w=9
for _ in range(100000):
    z=complex(random.gauss(0,1),random.gauss(0,1)); y=complex(random.gauss(0,1),random.gauss(0,1))
    c=(z*y.conjugate()).real/abs(z)/abs(y); psi=math.acos(max(-1,min(1,c)))
    w=min(w,abs(z+y)-(abs(z)+abs(y))*math.cos(psi/2))
print('Step 2 min slack',w)
# exceptional indices
for J in range(1,5):
    for D in range(1,3):
        L=(J+1)*(J*J*D+1); q=J*J*D
        assert L-1-q==J*(q+1)
print('run count ok')
