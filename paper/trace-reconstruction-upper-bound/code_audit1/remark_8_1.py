# Curated by Paata Ivanisvili
# N203, paper audit 1: Section 8.1. Smallest number 2c (in the paper 5.79) for which the argument of Lemma 3.2(ii) works. Numerical, not a proof.
# Mean of g+h normalized to 1, |theta| <= 2.002; the half-length of the interval of the lambda may depend on theta. No reserve for the small losses
# (0.01 in Lemma 4.1, 0.04 in Section 5.6). R = 2G/mass, mass = mass of the pairs with the difference |lambda| ("fixed": with the largest difference).
# "g<=c": the witness must satisfy g(lambda) <= c, as in the paper. "free": without this condition (then h >= 2c-R-max(g,R) is needed for g < 2c-R).
import numpy as np
mass=lambda r:1-4/np.pi*np.arctan(np.exp(-np.pi/np.maximum(r,1e-9)))
def adversary(c2,th,J,dep,free):
    lam=np.linspace(-J,J,1201); w=(lam[1]-lam[0])/(np.pi*(1+(lam-th)**2)); best=9; c=c2/2
    for G in np.linspace(0,1.0,101):
        R=2*G/(mass(abs(lam)) if dep else mass(J))*np.ones_like(lam); h0=np.maximum(c2-2*R,0); full=np.maximum(c2-R,1e-9) if free else c*np.ones_like(lam)
        ratio=h0/full; o=np.argsort(-ratio); cum=np.cumsum(full[o]*w[o]); k=int(np.searchsorted(cum,G)); saved=(h0*w)[o][:k].sum()
        if k<len(o): saved+=ratio[o][k]*(G-(cum[k-1] if k else 0))
        best=min(best,G+max((h0*w).sum()-saved,0))
    return best
print('variant | smallest 2c | log2(2c) | log2(2c+0.05)')
for dep in (False,True):
    for free in (False,True):
        lo,hi=4.,6.5
        for _ in range(16):
            mid=(lo+hi)/2; ok=all(max(adversary(mid,th,J,dep,free) for J in np.linspace(1.4,3.6,23))>=1 for th in (0,1,1.6,2.002)); lo,hi=(lo,mid) if ok else (mid,hi)
        print('R %s, %s | %.3f | %.3f | %.3f'%('= R(|lambda|)' if dep else 'fixed      ','free ' if free else 'g<=c',hi,np.log2(hi),np.log2(hi+.05)))
