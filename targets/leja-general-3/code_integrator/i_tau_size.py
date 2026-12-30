# Curated by Paata Ivanisvili
# N162, target leja-general-3, integrator: exact values of log I_1 (Section 7 of constructor_B5_v2.md) by dynamic programming, and check of the identity 7.1.
# Points: y_0 = 0, then on the circles |z| = s, s = 1,...,R (inside to outside) n_s points in bit-reversal order; n_s = power of 2 in [8s,16s).  Double precision; evidence only.
import numpy as np
def rev(n):
    r=np.zeros(1)
    while len(r)<n: r=np.concatenate([r,r+1/(2*len(r))])
    return r
def logI1(y):
    q=len(y)-1; g=np.zeros(q+1); lg=np.log(np.abs(y[:,None]-y[None,:])+np.eye(q+1))
    for t in range(1,q+1):
        tail=np.cumsum(lg[t,:t][::-1])[::-1]; g[t]=(g[:t]+tail).min()                       # last step of the path starts at k
    return g[q]-lg[0,1:].sum(),g,lg
rng=np.random.default_rng(1)
for R in (4,8,12,16,20):
    y=[0j]
    for s in range(1,R+1):
        n=2**int(np.ceil(np.log2(8*s))); y+=list(s*np.exp(2j*np.pi*rev(n)))
    y=np.array(y); q=len(y)-1; dist=np.abs(y[:,None]-y[None,:])+1e9*np.eye(q+1); Delta=dist.min(); v,g,lg=logI1(y); perm=np.concatenate([[0],1+rng.permutation(q)])
    w=lambda z,k: np.log(np.abs(z-y[:k])).sum()
    z=y[-1]+1e-3*np.exp(2j*np.pi*rng.random(200)); z=np.concatenate([z,R*np.sqrt(rng.random(400))*np.exp(2j*np.pi*rng.random(400))])
    L=np.zeros((len(z),q+1)); L[:,1:]=np.cumsum(np.log(np.abs(z[:,None]-y[None,:-1])),axis=1); h=np.maximum(0,(L-g).max(axis=1)); err=((L-h[:,None])-g).max()
    print(f"R={R:2d} q={q:5d} D/Delta={R/Delta:6.1f}  log I_1={v:7.2f}  log I_1/(D/Delta)={v*Delta/R:.3f}  the same points in random order: {logI1(y[perm])[0]:7.2f}   max(log|w_k|-h-g_k) at 600 points: {err:.1e}",flush=True)
