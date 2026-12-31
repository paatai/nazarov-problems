# Curated by Paata Ivanisvili
# Random and adversarial tests of the lemma on sequences (Lemma 3.1): N(w) <= 2P for w >= 10*sum(mu).
import numpy as np
rng=np.random.default_rng(1)
def largest(sig,mu,P):
    # largest values v_i that satisfy v_i <= w + mu_i/sig_i (P+N(w)) for all w>=0: monotone iteration from above
    n=len(sig); v=np.full(n,1e9)
    for it in range(400):
        # g_i = min over w in {0}+{v_j} (N is right-continuous step function) of w+mu/sig*(P+N(w))
        ws=np.concatenate([[0.0],v]); 
        N=np.array([sig[v>w].sum() for w in ws])
        cand=ws[None,:]+(mu/sig)[:,None]*(P+N)[None,:]
        new=np.minimum(v,cand.min(axis=1))
        if np.allclose(new,v,rtol=1e-12,atol=1e-15): break
        v=new
    return v
best=0
for trial in range(4000):
    n=rng.integers(1,14); P=1.0
    sig=np.exp(rng.uniform(-4,5,n)); mu=np.exp(rng.uniform(-6,1,n))
    v=largest(sig,mu,P)
    # threshold w0 = smallest w with N(w)<=2P
    order=np.argsort(-v); W=np.cumsum(sig[order]); 
    idx=np.where(W>2*P)[0]
    w0=v[order][idx[0]] if len(idx) else 0.0
    best=max(best,w0/mu.sum())
print("largest quotient threshold/sum(mu), random:",best)
# geometric example sigma_k = 2^k
for q in (1.5,2,3,4):
    n=30; sig=q**np.arange(n); 
    for p in (0.5,1.0):
        mu=np.ones(n)*1.0
        v=largest(sig,mu,1.0); order=np.argsort(-v); W=np.cumsum(sig[order]); idx=np.where(W>2)[0]
        print(q,p,(v[order][idx[0]] if len(idx) else 0)/mu.sum())
