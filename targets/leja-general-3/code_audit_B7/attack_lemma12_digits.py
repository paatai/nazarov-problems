# Curated by Paata Ivanisvili
# Sign of pi at separation 22 eps (and at neighbouring values) with 60 digits, hexagonal clusters (strongest shielding) and random ones.
import numpy as np, mpmath as mp
import attack_lemma12 as A
mp.mp.dps=60
def minpi(P,scale,rad,nz):
    n=len(P); P=[mp.mpc(*map(float,(p.real,p.imag))) for p in P]; L=mp.log(scale); M=mp.matrix(n+1,n+1)
    for i in range(n):
        for l in range(n): M[i,l]=L if i==l else L-mp.log(abs(P[i]-P[l]))
        M[i,n]=1; M[n,i]=1
    inv=M**-1; best=mp.inf
    for i in range(n):
        for q in range(nz):
            z=P[i]+rad*mp.expjpi(mp.mpf(2*q+.37)/nz); kz=[L-mp.log(abs(z-P[l])) for l in range(n)]+[mp.mpf(1)]
            for r in range(n):
                v=mp.fsum(inv[r,l]*kz[l] for l in range(n+1))
                if v<best: best=v
    return best
for rho in [22,16,13,11.5,10]:
    out=[]
    for kind,n in [("hex",7),("hex",19),("hex",37),("random",25)]:
        P=A.cluster(n,rho,kind); sc=2*np.abs(P[:,None]-P[None,:]).max()+4; out.append("%s%d: %s"%(kind,n,mp.nstr(minpi(P,mp.mpf(float(sc)),2,12),4)))
    print("separation %.1f eps, |z-x_i|=2 eps: min pi  "%rho+"   ".join(out),flush=True)
