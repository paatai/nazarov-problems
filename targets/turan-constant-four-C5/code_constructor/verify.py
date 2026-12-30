# Curated by Paata Ivanisvili
# verification of the two violations of (UB): (A) outlier frequency, small s, critical b ; (B) large SL/m, equilibrium zeros, three components. Finer quadrature, more digits.
import numpy as np
from rkl import *
from fam import lists
from crit import critb, zerosE
def report(name,lam,T,E,Ns,top_list=(True,False)):
    for b in critb(lam,T,E):
        L=E[-1][1]-b
        for N in Ns:
            X,W,cap=eq(E,N); leb=sum(q-p for p,q in E); m=len(T); S=max(lam)-min(lam); out=[]
            for top in top_list:
                h,lq=hk(lam,T,np.concatenate([X,[b]]),top); l=max(lam) if top else min(lam); G=np.exp(W @ np.log(np.abs(h[:-1])))/cap; F=abs(lq[-1]-1j*l); Rb=np.abs(h[-1])/np.abs(b-T)
                out.append("lambda_%s: (UB) %.6f  (UB') %.6f  min cost - log(4L/|E|) %.5f  max_k rho_k/mean %.2f"%("max" if top else "min",G.sum()/(4*L/leb*np.hypot(m/L,S/2)),G.sum()/(4*L/leb*F),np.min(np.log(G)-np.log(Rb))-np.log(4*L/leb),G.max()/G.mean()))
            print(name,"b=%.4f SL/m=%.3f N=%d Re q'/q(b)L/m=%.6f | "%(b,S*L/m,N,lq[-1].real*L/m)+" | ".join(out),flush=True)
if __name__=="__main__":
    setprec(2500); m=10
    # (A)
    s=.3; lam=np.array(dict(lists(m,s*m,np.random.default_rng(5)))["atom + 1"]); E=[(0,.5)]; T=dict(zerosE(m,E,np.random.default_rng(5)))["all at max E"]
    report("(A)",lam,T,E,(30,120))
    # (A') exact limit: multiplicity m atom + outlier, zeros exactly at 1 (separation 1e-7)
    lam=np.concatenate([[-1.5],1.5-1e-6*np.arange(m)]); T=.5-1e-6*np.arange(1,m+1); report("(A')",lam,T,E,(60,))
    # (B)
    s=3.; lam=np.array(dict(lists(m,s*m,np.random.default_rng(5)))["two atoms 1:4"]); E=[(0,.3),(.35,.7),(.8,1)]; T=dict(zerosE(m,E,np.random.default_rng(5)))["equilibrium"]
    report("(B)",lam,T,E,(30,100,400))
