# Curated by Paata Ivanisvili
# constructor_V.md: Lemma 3 (S(g) >= 0) and Theorem A (t -> log||R_t: L^q -> L^2(F)|| convex), random tests on {-1,1}^n.
import numpy as np
rng=np.random.default_rng(8); lo3=9; loA=9; cnt=0
for tr in range(1500):
    n=int(rng.integers(1,5)); M=2**n; idx=np.arange(M); c=np.where(rng.random(M)<.5,rng.random(M)**3,0); c[0]=0
    if c.sum()==0: c[1]=1
    q=2+10**rng.uniform(-1.5,1.3); pop=np.array([[bin(a&b).count('1')&1 for b in idx] for a in idx])          # J_B w_S = w_S if |S cap B| odd
    lam=pop @ c; Wm=np.where(np.array([[bin(a&b).count('1')&1 for b in idx] for a in idx]),-1.,1.)
    N=lambda u:Wm @ (lam*(Wm.T @ u))/M
    g=np.exp(rng.normal(size=M)*rng.choice([.1,1.,3.])); G=g**(q-1); w0=g**(q-2); Ng,NG=N(g),N(G)
    t1=(NG**2/w0).mean(); t3=(w0*Ng**2).mean()*(q-1); S=t1+(q-2)*(Ng*NG).mean()-t3; lo3=min(lo3,S/(t1+t3+1e-300))
    F=np.where(rng.random(M)<.6,rng.random(M)**2,0); F[rng.integers(M)]=1
    def lognorm(t):
        R=(Wm*np.exp(-t*lam)) @ Wm.T/M; g=np.ones(M)
        for _ in range(3000):
            v=R @ (F*(R @ g)); v=np.maximum(v,0)**(1/(q-1)); v/=(v**q).mean()**(1/q)
            if np.abs(v-g).max()<1e-13: g=v; break
            g=v
        return .5*np.log((F*(R @ g)**2).mean())
    if tr<500:
        t=rng.uniform(.05,2); h=.04; loA=min(loA,(lognorm(t+h)+lognorm(t-h)-2*lognorm(t))/h**2); cnt+=1
print('Lemma 3: min S(g)/(sum of the two square terms) over 1500 cases:',lo3); print('Theorem A: min second difference/h^2 over',cnt,'cases:',loA)
