# Curated by Paata Ivanisvili
# "other planes" part of tr I/c for s=14 / s=13, fine quadrature (24 nodes per segment)
import sys, numpy as np
from s14_own import *
s=int(sys.argv[1]); F=np.load(V+f'F_s{s}.npy'); z=Ex(s,[0,.24,.67,2.3],F); e=z.Ef(1.); x,w=np.polynomial.legendre.leggauss(24); oth=0.
segs=[0,.1,.2,.35,.55,.8,1.1,1.5,2.,2.8,4.,6.,10.,20.,60.,200.]
for lo,hi in zip(segs,segs[1:]):
    for v,wv in zip((hi-lo)/2*x+(hi+lo)/2,(hi-lo)/2*w):
        tau=v*v; sig=1/np.sqrt(1+1/tau); u=z.e/sig; f0=np.diff(Phi(u)); uu=np.where(np.isfinite(u),u,0); g=uu*ph(uu); f2=f0-np.diff(g); pa=sig*f0; qa=sig**3*f2/tau
        M0=z.mult*F*np.prod(pa[None,:]**z.n,1); oth+=2*wv*(M0*(z.n*np.divide(qa,pa,out=np.zeros(4),where=pa>0)[None,:]).sum(1)).sum()/e*z.Ef(tau)/e
print(f"s={s}: other = (1-p)*{oth:.6f} = {(1-32*e)*oth:.6f}")
