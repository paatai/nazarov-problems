# Curated by Paata Ivanisvili
# Random test of Lemma 6.1 (and Lemma 3.1): w(r) for special pairs, constants 4Jd, 4Jd eps_1, #S <= 2J ceil(2/eps_1).
import numpy as np, itertools, math
from collections import defaultdict
rng=np.random.default_rng(11)
def sidon(n,seed):                       # greedy B_2-set, random start
    r=np.random.default_rng(seed); S=[int(r.integers(1,50))]; D=set(); x=S[0]
    while len(S)<n:
        x+=int(r.integers(1,9)); d={x-s for s in S}
        if not d&D and len(d)==len(S): S.append(x); D|=d
    return S
def Rmax(X):
    c=defaultdict(int)
    for a in X:
        for b in X:
            if a!=b: c[a-b]+=1
    return max(c.values()) if c else 0
def density(X,E): return max(1,math.ceil(max_ratio(X,E)))
def max_ratio(X,E):                      # max over A of #pairs in A / #A by greedy peeling (lower bound) and degeneracy (upper bound)
    adj=defaultdict(set)
    for a,b in E: adj[a].add(b); adj[b].add(a)
    best=0; deg=0; live=set(adj); m=len(E)
    while live:
        best=max(best,m/len(live)); v=min(live,key=lambda u:len(adj[u]&live)); k=len(adj[v]&live); deg=max(deg,k); m-=k; live.discard(v)
    return deg                            # every A spans at most deg*#A pairs
worst=[0,0]; done=0
for trial in range(300):
    kind=trial%4; n=40; A=sidon(n,trial); J=2
    if kind==0: sh=max(A)*3+1; B=[a+sh for a in A]; P={(a,a+sh) for a in A}                         # one difference
    elif kind==1: shs=[max(A)*3+1+7*i for i in range(3)]; B=sorted({A[i]+shs[i%3] for i in range(n)}); P={(a,b) for a in A for b in B if b-a in shs}
    elif kind==2: B=sidon(n,1000+trial); B=[b+max(A)*3 for b in B]; P={(a,B[int(rng.integers(3))]) for a in A}|{(A[int(rng.integers(3))],b) for b in B}
    else: B=[b+10**6 for b in sidon(n,2000+trial)]; P={(a,B[i]) for i,a in enumerate(A)}
    L=sorted(A+B); idx={x:i for i,x in enumerate(L)}; assert len(L)==len(set(L)); R=max(Rmax(A),Rmax(B)); d=max(1,max_ratio(L,P))
    e1=[.95,.7][trial%2]; I=math.ceil(2/e1); N=I*I*R
    if N>len(L): continue
    # orthonormal system concentrated in the direction that makes w large
    Z=rng.normal(size=(len(L),N))+1j*rng.normal(size=(len(L),N)); 
    if kind<2 and trial%3: Z=np.zeros((len(L),N)); pairs=list(P)[:N]; 
    if kind<2 and trial%3:
        for l,(a,b) in enumerate(pairs): Z[idx[a],l]=Z[idx[b],l]=1
        for l in range(len(pairs),N): Z[:,l]=rng.normal(size=len(L))
    Q,_=np.linalg.qr(Z); rho=Q @ Q.conj().T/N; rd=np.real(np.diag(rho)); assert abs((abs(rho)**2).sum()-1/N)<1e-9
    w=defaultdict(complex)
    for a,b in P: w[a-b]+=rho[idx[a],idx[b]]; w[b-a]+=rho[idx[b],idx[a]]
    tot=sum(abs(v)**2 for v in w.values()); S=set()
    for X in (A,B):
        Xs=set(X)
        for r in {x-l for x in X for l in L}-{0}:
            if sum(rd[idx[l]] for l in L if l+r in Xs)>e1: S|={r,-r}
    out=sum(abs(v)**2 for r,v in w.items() if r not in S)
    assert tot<=4*J*d+1e-9 and len(S)<=2*J*I and out<=4*J*d*e1+1e-9
    done+=1; worst=[max(worst[0],tot/(4*J*d)),max(worst[1],out/(4*J*d*e1))]
print('Lemma 6.1: %d trials, no violation;'%done,' largest quotients: all r %.3f, r outside S %.3f'%tuple(worst))
