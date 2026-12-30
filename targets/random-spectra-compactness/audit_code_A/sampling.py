# Curated by Paata Ivanisvili
# Hostile audit A of N233: test of the inequalities in the proof of Lemma 12(ii),(iii) with true maximizers (toy model Z_L)
import numpy as np
from potential import maximizer
rng=np.random.default_rng(21)
sq=lambda F: np.sum(np.abs(F)**2,axis=1)
W=[];T=[];U=[]
for trial in range(40):
    n=60; L=2*n+9; M=int(rng.integers(4,30)); eps=float(rng.choice([1.0,0.3,0.1])); kap=float(rng.uniform(0.15,0.5)); i0=2
    A=[int(a) for a in rng.choice(np.arange(1,n+1),int(rng.integers(20,45)),replace=False)]; x=np.arange(L)
    lev={a:int(rng.integers(2,7)) for a in A}; f={}
    for a in A:
        v=rng.standard_normal(M)+1j*rng.standard_normal(M); f[a]=2**(-lev[a]/2)*v*np.sqrt(rng.uniform(0.51,1))/np.linalg.norm(v)
    tot=sum(np.linalg.norm(f[a])**2 for a in A)
    while tot>2:
        for a in A: lev[a]+=1; f[a]=f[a]/2**0.5
        tot/=2
    P=lambda I: sum((np.exp(2j*np.pi*a*x/L)[:,None]*f[a][None,:] for a in I),np.zeros((L,M),complex))
    l=max(lev.values()); l1=l-i0; low=[a for a in A if lev[a]<l1]
    S=[a for a in A if lev[a]<l or rng.random()<0.5]; N=[a for a in S if lev[a]>=l1]
    F=lambda j: P([a for a in A if lev[a]<j])
    om=np.ones(L)
    for j in range(min(lev.values()),l+1): om=np.maximum(om,1+sq(F(j)))
    phi=maximizer(sq(P(S)),om,eps,iters=60000)[0]
    Sp=[a for a in N if rng.random()<kap]; Spp=[a for a in N if rng.random()<kap]; Fl=P(low)
    def g(Tset):
        I=[a for a in Sp if a in Tset]; return sq(Fl+P(I)/kap)-(kap**-2-1/kap)*sum(np.linalg.norm(f[a])**2 for a in I)
    base=np.ones(L)
    for j in range(min(lev.values()),l1+1): base=np.maximum(base,1+sq(F(j)))
    omp=base.copy(); e=np.abs(g(set(N))-sq(P(S)))
    for j in range(l1+1,l+1):
        Nj=set(a for a in A if l1<=lev[a]<j); gj=g(Nj); omp=np.maximum(omp,1+gj); e=e+np.abs(gj-sq(Fl+P(Nj)))
    assert np.all(np.abs(g(set(N))-sq(P(S)))+np.abs(omp-om)<=e+1e-9) and np.min(omp)>=1
    php=maximizer(g(set(N)),omp,eps,iters=60000)[0]; D=php-phi
    W.append((np.mean(D**2*om)-np.mean(np.abs(D)*e))); T.append(np.mean(D**2*om)/np.mean(e**2))
    lhs=np.mean(D**2*sq(P(S))); top=sq(P([a for a in S if lev[a]==l]))
    U.append(lhs-(2*np.mean(D**2*om)+2*np.mean(D**2*top)))
print("int D^2 omega_l - int |D| e : max",max(W)); print("int D^2 omega_l / int e^2 : max",max(T)," (bound 1)"); print("int D^2|f_S|^2 - 2 int D^2 omega_l - 2 int D^2|f_{S-A_<l}|^2 : max",max(U))
