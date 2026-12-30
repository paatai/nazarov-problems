# Curated by Paata Ivanisvili
# N132, integrator: numerical test of Prop. 3.1, the claim tr Z^3 <= R(tau+1/N), Lemma 4.1 and Prop. 5.1 of
# paper/zygmund-union-three-sums on random pairs (B_3-set A, set B built from translates and reflections of parts of A).
import numpy as np, itertools, random
from collections import Counter
random.seed(5); rng=np.random.default_rng(5)
def b3(n,M):
    A=[];S3=set()
    while len(A)<n:
        x=random.randrange(M)
        if x in A: continue
        T=A+[x]; new=[sum(c) for c in itertools.combinations_with_replacement(T,3) if x in c]
        if len(set(new))==len(new) and not (set(new)&S3): A=T; S3|=set(new)
    return A
def RR(S):
    c=Counter(a-b for a in S for b in S if a!=b); return max(c.values()) if c else 0
worst=dict(few=0,cube=0,grid=0,mass=0,card=0)
for trial in range(120):
    A=b3(rng.integers(5,11),4000); As=set(A)
    B=set(); shifts=[rng.integers(-3000,3000) for _ in range(rng.integers(1,4))]
    for s in shifts:
        for a in random.sample(A,rng.integers(2,len(A)+1)): B.add(int(a-s))
    B=[b for b in B if b not in As]
    while RR(B)>3: B.pop(random.randrange(len(B)))
    R=max(1,RR(B)); L=A+B; n=len(L)
    N=int(rng.integers(1,n))
    X=rng.normal(size=(n,N))+1j*rng.normal(size=(n,N))
    if trial%2: X*=(rng.random((n,1))**4)
    if trial%3==0:                      # functions that live on pairs (a, a-s)
        for l in range(N):
            a=random.choice(A); X[:,l]*=.05; X[L.index(a),l]=1
            for s in shifts:
                if a-s in B: X[L.index(int(a-s)),l]=-1
    Q,_=np.linalg.qr(X); rho=Q @ Q.conj().T/N
    r=np.real(np.diag(rho)); ia={a:i for i,a in enumerate(A)}; ib={b:len(A)+i for i,b in enumerate(B)}
    ks=set(a-b for a in A for b in B)
    Ak={k:[a for a in A if a-k in ib] for k in ks}; s={k:sum(r[ia[a]] for a in Ak[k]) for k in ks}
    w={k:sum(rho[ia[a],ib[a-k]] for a in Ak[k]) for k in ks}
    for tau in (.02,.1,.3,1.0):
        S=[k for k in ks if s[k]>=tau]
        if N>=R*np.ceil(2/tau)**2: worst['card']=max(worst['card'],len(S)/np.ceil(2/tau))
        lhs=sum(abs(w[k])**2 for k in ks if s[k]<tau); worst['few']=max(worst['few'],lhs/((R*(tau+2/N))**(1/3)+1/N))
        Z=np.zeros((len(B),len(B)),complex)
        for k in ks:
            if s[k]>=tau: continue
            y=np.array([rho[ia[b+k],ib[b]]/np.sqrt(r[ib[b]]) if (b+k in ia and r[ib[b]]>1e-14) else 0 for b in B])
            Z+=np.outer(y,y.conj())
        np.fill_diagonal(Z,0); worst['cube']=max(worst['cube'],np.real(np.trace(Z @ Z @ Z))/(R*(tau+1/N)))
    x=np.arange(16384)/16384; F=np.exp(2j*np.pi*np.outer(x,L)) @ Q; dens=np.mean(np.abs(F)**2,axis=1)
    for m in (.1,.4,.8):
        E=dens<=np.quantile(dens,m); eps=np.sum(dens[E])/len(x); mu=E.mean()
        RAB=max(R,1); worst['mass']=max(worst['mass'],max(s.values())/(np.pi/(2*mu**2)*(eps**.5+(2*RAB/N)**.5)))
    nu=Counter(a-b for a in A for b in B); nn=max(len(A),len(B))
    for K in range(2,nn): worst['grid']=max(worst['grid'],sum(v*v for v in nu.values() if K<=v<=nn/K)/(20*nn*nn/K))
print('largest quotients (must be <=1):',{k:round(float(v),4) for k,v in worst.items()})
