# Curated by Paata Ivanisvili
# O2: ||P_T f|| <= 1/2 ||f||, T = 5L/d, and ||Nf|| >= d/(10L) ||f||, values in l_1^k, l_inf^k, random chains, r = 1, 2, 4, inf
import numpy as np
rng=np.random.default_rng(5); w1=0; w2=1e9
for it in range(3000):
    n=rng.integers(3,9); pi=rng.uniform(.1,2,n)**2; W=rng.uniform(0,1,(n,n))**4; W=np.triu(W,1); W=W+W.T; W[np.arange(n-1),np.arange(1,n)]+=1e-3; W=np.triu(W,1); W=W+W.T
    s=np.sqrt(pi); S=np.diag(W.sum(1)/pi)-W/np.outer(s,s); lam,V=np.linalg.eigh(S)
    k=rng.integers(1,n); idx=np.sort(rng.choice(np.arange(1,n),k,replace=False)); d=lam[idx[0]]; L=k; m=rng.integers(1,6)
    c=rng.normal(size=(k,m))*np.exp(rng.normal(size=(k,1))*2); F=(V[:,idx] @ c)/s[:,None]; T=5*L/d
    PF=(V[:,idx] @ (np.exp(-T*lam[idx])[:,None]*c))/s[:,None]; NF=(V[:,idx] @ (lam[idx][:,None]*c))/s[:,None]
    for X in (1,np.inf):
        for r in (1,2,4,np.inf):
            nr=lambda G:(np.max(np.linalg.norm(G,X,axis=1)) if r==np.inf else (pi @ np.linalg.norm(G,X,axis=1)**r)**(1/r))
            w1=max(w1,nr(PF)/nr(F)); w2=min(w2,nr(NF)/nr(F)*10*L/d)
print('largest ||P_T f||/||f||:',w1,'(bound 0.5)   smallest 10L||Nf||/(d||f||):',w2,'(bound 1)')
