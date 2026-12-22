# Curated by Paata Ivanisvili
# Statement (P) of audit_hostile_A.md: random dust, ratio 2, holes of relative size 1/(n+1) at independent uniform positions, I=[0,M d_1).
# Compares the sample variance of |E| with the bound |I| d_1/(2(n+1)^2) (and with |I| d_1/4, used in constructor_A.md), and the sample mean with
# the lower bound (1-1/n)^L |I|. L<=11 levels only (2^11 cells per d_1-cell). Evidence only.
import numpy as np
rng=np.random.default_rng(11)
def sample(M,L,n):
    lo=[];hi=[]
    for j in range(L):
        N=M*2**j; d=2.0**-j; ln=d/(n+1); a=np.arange(N)*d+rng.random(N)*(d-ln); lo.append(a); hi.append(a+ln)
    lo=np.concatenate(lo); hi=np.concatenate(hi); o=np.argsort(lo); lo=lo[o]; hi=np.maximum.accumulate(hi[o])
    prev=np.concatenate(([0.0],hi[:-1])); return M-np.sum(np.maximum(0,hi-np.maximum(lo,prev)))
for M,L,n,K in ((1,8,8,1500),(1,11,63,1500),(3,9,16,1000),(6,8,8,1000)):
    x=np.array([sample(M,L,n) for _ in range(K)]); v=x.var(ddof=1); b=M/(2*(n+1)**2); low=(1-1/n)**L*M
    assert v<=b*1.1 and x.mean()>=low-4*np.sqrt(v/K)
    print('M=%d L=%d n=%d samples=%d: mean %.4f >= %.4f; variance %.3e <= bound %.3e (crude bound %.3e)'%(M,L,n,K,x.mean(),low,v,b,M/4))
