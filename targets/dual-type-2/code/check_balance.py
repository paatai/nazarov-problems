# Curated by Paata Ivanisvili
# Test of the balance lemma (blind_reconstruction_2.md, Section 8): for lambda_j(sigma) > 0 there are t(sigma) in [0,1], max t = 1, with
# max over sigma_j = 1 of t*lambda_j = max over sigma_j = -1 of t*lambda_j for every j. The monotone iteration below starts with t = 1;
# it stays above every solution, so it converges to the largest solution, and the lemma says that its maximum is 1.
import numpy as np, itertools
rng=np.random.default_rng(3)
def balance(S,lam,tol=1e-13,steps=200000):
    n=S.shape[1]; t=np.ones(len(S))
    for _ in range(steps):
        v=t[:,None]*lam; P=np.array([v[S[:,j]>0,j].max() for j in range(n)]); M=np.array([v[S[:,j]<0,j].max() for j in range(n)])
        new=np.minimum(t,(np.where(S>0,M,P)/lam).min(1))
        if np.max(t-new)<=tol: break
        t=new
    return t
bad=0; low=1.; gap=0.; stat=0.; N=0
for n,rep in ((1,20),(2,300),(3,300),(4,200),(5,100),(6,40)):
    S=np.array(list(itertools.product((-1,1),repeat=n)))
    for _ in range(rep):
        lam=np.exp(rng.uniform(-1,1,size=S.shape)*rng.choice([.1,1,3,8])); t=balance(S,lam); v=t[:,None]*lam; g=v.max(0); N+=1; low=min(low,t.max())
        for j in range(n):
            for e in (1,-1):
                k=np.flatnonzero(S[:,j]==e); k=k[np.argmax(v[k,j])]; gap=max(gap,1-v[k,j]/g[j]); stat=max(stat,(v[k]/g).max())
print('%d random systems, n <= 6: smallest max t = %.12f, largest relative gap of the two maxima = %.1e, largest |coordinate|/g_i = %.12f'%(N,low,gap,stat))
print('Statement 6 with constant g and one point mass:', 'ok' if low>1-1e-9 and gap<1e-6 and stat<=1+1e-12 else 'FAILED')
