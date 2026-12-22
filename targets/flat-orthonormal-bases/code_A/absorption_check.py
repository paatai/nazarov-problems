# Curated by Paata Ivanisvili
# Check of Lemma 2.2 (absorption matrix) on random and extremal data. Not used in the proof.
import numpy as np
def haar(q):
    W=[np.full(q,q**-0.5)]; k=int(round(np.log2(q)))
    for l in range(k):
        L=q>>l
        for s in range(2**l):
            c=np.zeros(q); c[s*L:s*L+L//2]=(2**l/q)**.5; c[s*L+L//2:(s+1)*L]=-(2**l/q)**.5; W.append(c)
    return np.array(W).T
def absorb(s):
    s=np.asarray(s,float); D=len(s); A=np.sqrt((s**2).mean()); O=np.eye(D)
    if A==0: return O,A
    big=[j for j in range(D) if s[j]>2**.5*A]; small=[j for j in range(D) if s[j]<=2**.5*A]
    for j in big:
        x=s[j]**2/(4*A*A); q=2**int(np.ceil(np.log2(x)-1e-15)); assert x<=q*(1+1e-12) and q<2*x*(1+1e-12) and q>=1
        T=[small.pop() for _ in range(q-1)]; idx=[j]+T; O[np.ix_(idx,idx)]=haar(q)
    return O,A
rng=np.random.default_rng(0); worst=0
for t in range(400):
    D=int(rng.integers(1,300)); kind=t%5
    if kind==0: s=rng.random(D)
    elif kind==1: s=rng.pareto(1.0,D)
    elif kind==2: s=np.array([1/np.sqrt(j+1) for j in range(D)])
    elif kind==3: s=np.zeros(D); s[0]=1
    else: s=(rng.random(D)<0.1)*rng.pareto(0.7,D)
    O,A=absorb(s)
    assert np.allclose(O@O.T,np.eye(D),atol=1e-9)
    if A>0: worst=max(worst,(abs(O)@s).max()/A)
print('max over tests of row sum / A =',round(worst,4),' bound 4+sqrt2 =',round(4+2**.5,4))
