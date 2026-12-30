# Curated by Paata Ivanisvili
# Exact and numerical checks of the statements of constructor_A5_v2.md and constructor_A4_v2.md (integrator, third reader; evidence only).
# 1. Theorem 1 (p = 3, 5, 7): A = {u(x)u}, B = {nu u(x)u} in Sym^2(F_p^D): disjoint, R, r(d), common sums, ||alpha^2-beta^2||^2 = 2/n.
# 2. A4, Proposition 2: the set E in F_p^3: |E^(xi)| <= 1/p for all xi != 0; value <1_E alpha_c, beta'_c> with 0 removed from U_c.
# 3. Proposition 3 for disjoint sets: extremal example; Proposition 4: both bounds on random and structured B_2-sets.
# 4. Proposition 2: the greedy pairs of B_2-sets after a few steps.
import itertools, random, math
from collections import Counter
import numpy as np
random.seed(1)
def t1(p,D):
    nu=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1); idx=[(i,j) for i in range(D) for j in range(i,D)]
    A=set(); B=set()
    for u in itertools.product(range(p),repeat=D):
        if any(u):
            A.add(tuple(u[i]*u[j]%p for i,j in idx)); B.add(tuple(nu*u[i]*u[j]%p for i,j in idx))
    n=len(A); assert n==len(B)==(p**D-1)//2 and not A&B
    sub=lambda a,b: tuple((x-y)%p for x,y in zip(a,b)); add=lambda a,b: tuple((x+y)%p for x,y in zip(a,b)); z=tuple([0]*len(idx))
    RA=max(v for k,v in Counter(sub(a,b) for a in A for b in A).items() if k!=z); RB=max(v for k,v in Counter(sub(a,b) for a in B for b in B).items() if k!=z)
    r=max(Counter(sub(a,b) for a in A for b in B).values()); sA=Counter(add(a,b) for a in A for b in A); sB=Counter(add(a,b) for a in B for b in B)
    S=sum((sA[k]-sB[k])**2 for k in set(sA)|set(sB)); pairs=[(a,b) for a,b in itertools.combinations(sorted(A),2)]; com=sum(1 for a,b in pairs if sB[add(a,b)]>0)
    assert RA==RB==(p-1)//2 and r==(p+1)//2 and S==2*n
    print('Theorem 1: p=%d D=%d n=%d R(A)=R(B)=%d max r(d)=%d common sums of two different elements %d/%d ||a^2-b^2||^2=2/n: %s'%(p,D,n,RA,r,com,len(pairs),S==2*n))
for p,D in ((3,2),(3,3),(5,2),(7,2)): t1(p,D)
def t2(p,k):
    w=np.exp(2j*np.pi/p); y=np.arange(p); inv=[0]+[pow(a,p-2,p) for a in range(1,p)]
    Y1,Y2,Y3=np.meshgrid(y,y,y,indexing='ij'); v=(-(Y1*Y2)*np.array(inv)[Y3])%p; J=np.zeros(p,bool); J[[j%p for j in range(-k,k+1)]]=True
    E=((Y3!=0)&J[v]).astype(float); F=np.fft.fftn(E)/p**3; m=E.mean(); F0=np.abs(F); F0[0,0,0]=0
    vals=[]
    for c in range(1,p):
        s=y; ph=lambda a,b,d: np.exp(2j*np.pi*((np.multiply.outer(a,Y1)+np.multiply.outer(b,Y2)+np.multiply.outer(d,Y3))%p)/p)
        al=ph(s,c*s%p,c*s*s%p).sum(0)/math.sqrt(p); be=(ph((-s)%p,c*s%p,c*s*s%p).sum(0)-1)/math.sqrt(p-1)
        vals.append((E*al*np.conj(be)).mean())
    vals=np.array(vals); M=(2*k+1)/p
    print('A4, Prop. 2: p=%d |J|=%d mu(E)=%.4f p*max|E^|=%.4f (<=1) values over the %d classes: min Re %.4f max Re %.4f, sin(pi m)/pi=%.4f (m=|J|/p)'%(p,2*k+1,m,p*F0.max(),p-1,vals.real.min(),vals.real.max(),math.sin(math.pi*M)/math.pi))
    assert p*F0.max()<=1+1e-9
for p,k in ((7,1),(13,1),(13,2),(31,3),(31,1)): t2(p,k)
def isB2(S):
    L=[a+b for a,b in itertools.combinations_with_replacement(sorted(S),2)]; return len(L)==len(set(L))
def data(A,B):
    r=Counter(a-b for a in A for b in B); SB={a+b for a,b in itertools.combinations_with_replacement(sorted(B),2)}; P=list(itertools.combinations(sorted(A),2)); n=len(A)
    S=sum(1 for a,b in P if a+b in SB)/len(P); diam=max(A|B)-min(A|B); L=sum(v*(v-1)*d*d for d,v in r.items()); return n,r,S,diam,L
n=12; T=[10**j for j in range(2,2+n)]; A=set(T); B={t-1 for t in T[:n//2]}|{t+1 for t in T[n//2:]}; assert isB2(A) and isB2(B) and not A&B
n_,r,S,diam,L=data(A,B); print('Prop. 3: example with r(1)=%d, r(-1)=%d of n=%d: common share %.4f (n/2 squared over the pairs: %.4f)'%(r[1],r[-1],n,S,(n/2)**2/(n*(n-1)/2)))
worst=0
def rnd(n,N):
    S=set()
    while len(S)<n:
        x=random.randrange(N)
        if x not in S and isB2(S|{x}): S.add(x)
    return S
for _ in range(60):
    k=random.randrange(3,8); A=rnd(k,400); B={sum(A)-a for a in A} if _%3==0 else rnd(k,400)
    if _%3==1: s=random.randrange(1,9); q=sorted(A); B={a-s for a in q[:k//2]}|{a+s for a in q[k//2:]}
    if len(B)!=k or not isB2(B): continue
    n_,r,S,diam,L=data(A,B); eps=1-S; bd=12*(eps+1/k)*k*k*diam**2; worst=max(worst,L/bd); assert L<=bd and L<=bd*10/12
print('Prop. 4: largest value of the left side divided by 12(eps+1/n)n^2 diam^2: %.3f'%worst)
A={0,1}; B={5}; steps=0
def step(A,B):
    SB={a+b for a,b in itertools.combinations_with_replacement(sorted(B),2)}; DB={a-b for a in B for b in B}; M=10*max(abs(x) for x in A|B)
    for a,b in itertools.combinations(sorted(A),2):
        if a+b not in SB: return A,B|{M,a+b-M}
        if a-b not in DB: return A,B|{M,M+a-b}
    return None
while steps<24:
    q=step(A,B) if steps%2==0 else step(B,A)
    if q: (A,B)=(q if steps%2==0 else (q[1],q[0]))
    steps+=1; assert isB2(A) and isB2(B) and not A&B and not {2*a for a in A}&{a+b for a in B for b in B} and not {2*b for b in B}&{a+b for a in A for b in A}
print('Prop. 2: %d greedy steps, sizes %d and %d, all conditions hold after every step'%(steps,len(A),len(B)))
