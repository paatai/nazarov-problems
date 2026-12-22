# Curated by Paata Ivanisvili
# Lemma A: |int_0^1 exp(i t u)| <= (1+b t^2 V)^(-1/(8D)); size of the best b over random and structured u. Evidence only.
import numpy as np
rng=np.random.default_rng(2); M=1<<14; th=np.arange(M)/M
T=np.concatenate([np.linspace(.05,20,300),np.exp(np.linspace(np.log(20),np.log(600),160))])
def psi(u,T): return np.array([abs(np.exp(1j*t*u).mean()) for t in T])
def normal(u): u=u-u.mean(); return u/np.sqrt((u**2).mean())
for D in (1,2,3):
    g=1/(8*D); best=9e9; dec=0
    cand=[normal((1-np.cos(2*np.pi*th))**D)]+[normal(np.cos(2*np.pi*m*th)) for m in range(1,D+1)]
    # u' with a zero of maximal order 2D-1
    for _ in range(60):
        u=np.zeros(M)
        for m in range(1,D+1): a,b=rng.normal(size=2)*rng.choice([1,.1,.01]); u=u+a*np.cos(2*np.pi*m*th)+b*np.sin(2*np.pi*m*th)
        cand.append(normal(u))
    # local search for the smallest b
    basis=[f(2*np.pi*m*th) for m in range(1,D+1) for f in (np.cos,np.sin)]
    def bval(u):
        p=np.maximum(psi(u,T),1e-9); return np.min((p**(-1/g)-1)/T**2)
    vals=[bval(u) for u in cand]; i=int(np.argmin(vals)); u=cand[i]; best=vals[i]
    for it in range(120):
        w=normal(u+.1*rng.normal()*basis[rng.integers(len(basis))]); v=bval(w)
        if v<best: best,u=v,w
    p=psi(cand[0],T[-60:]); s=np.polyfit(np.log(T[-60:]),np.log(np.maximum.accumulate(p[::-1])[::-1]),1)[0]
    print(f"D={D}: smallest admissible b found={best:.3f}; decay exponent of |psi| for u=(1-cos)^D: {s:.3f} (theory -1/(2D)={-1/(2*D):.3f})")
