# Curated by Paata Ivanisvili
# N132, integrator: test of paper/zygmund-union-lambda-q: Prop. 3.1 (every step of the bound), Lemma 3.2(b), on random small pairs; sanity check only.
import numpy as np, itertools, random
from collections import Counter, defaultdict
random.seed(7); rng=np.random.default_rng(7)
def RR(S):
    c=Counter(a-b for a in S for b in S if a!=b); return max(c.values()) if c else 0
worst=defaultdict(float)
for trial in range(70):
    A=sorted(random.sample(range(0,random.choice([25,60,300])),rng.integers(4,8))); sh=[random.randrange(400,900) for _ in range(rng.integers(1,4))]
    B=sorted({a+s for s in sh for a in random.sample(A,rng.integers(2,len(A)+1))}); R=max(RR(A),RR(B),1); L=A+B; n=len(L); N=int(rng.integers(1,n))
    X=rng.normal(size=(n,N))+1j*rng.normal(size=(n,N))
    if trial%2: X*=rng.random((n,1))**3
    if trial%3==0:
        for l in range(N):
            a=random.choice(A); X[:,l]*=.05; X[L.index(a),l]=1
            for s in sh:
                if a+s in B: X[L.index(a+s),l]=-1
    Q,_=np.linalg.qr(X); v={x:Q[i] for i,x in enumerate(L)}; rho=lambda x,y:np.vdot(v[y],v[x])/N; r0={x:abs(rho(x,x)) for x in L}
    r=lambda x,y:abs(np.vdot(v[y],v[x]))/np.sqrt(np.vdot(v[x],v[x]).real*np.vdot(v[y],v[y]).real) if r0[x]*r0[y]>1e-28 else 0.
    kap={(x,y):np.sqrt(r0[x]*r0[y])*r(x,y)**2 for x in A for y in A}
    G=defaultdict(float)
    for (x,y),t in kap.items():
        if x!=y: G[x-y]+=t
    Th=sum(G[a]*G[b]*G.get(-a-b,0) for a in list(G) for b in list(G)); assert Th>-1e-15
    Bs=set(B); As=set(A); ks={a-b for a in A for b in B}; Ak={k:[a for a in A if a-k in Bs] for k in ks}; s={k:sum(r0[a] for a in Ak[k]) for k in ks}; w={k:sum(rho(a,a-k) for a in Ak[k]) for k in ks}
    for tau in(.01,.05,.2,1.):
        K=[k for k in ks if s[k]<tau]; x=sum(abs(w[k])**2 for k in K); worst['Prop3.1']=max(worst['Prop3.1'],x/(1/N+R**(2/3)*(1/N+3*tau+Th**.5)**(1/3)))
        nb=len(B); W=np.zeros((nb*N,nb*N),complex)
        for k in K:
            z=np.concatenate([v[b+k] if b+k in As else np.zeros(N) for b in B]); W+=np.outer(z,z.conj())/N
        for i in range(nb): W[i*N:i*N+N,i*N:i*N+N]=0
        ev=np.linalg.eigvalsh(W); t2=(ev**2).sum(); t3=(ev**3).sum()
        worst['x<=1/N+kappa']=max(worst['x<=1/N+kappa'],x/(1/N+max(ev.max(),0))); worst['trW2<=R^2']=max(worst['trW2<=R^2'],t2/R**2); worst['W>=-1/N']=max(worst['W>=-1/N'],-ev.min()*N)
        worst['trW3']=max(worst['trW3'],t3/(3*R*R*tau+R*R*Th**.5+1e-300))
    if RR(A)<=1:
        H=0
        for a,b in itertools.permutations(A,2):
            c=sum(1 for p in itertools.combinations_with_replacement(A,2) for q in itertools.combinations_with_replacement(A,2) if a+sum(p)==b+sum(q) and not({a,*p}&{b,*q})); H=max(H,c)
        worst['Lemma3.2b']=max(worst['Lemma3.2b'],Th/(2*N**-1.5+4*H/N**2)); worst['max H seen']=max(worst['max H seen'],H)
print({k:round(float(t),4) for k,t in worst.items()})
