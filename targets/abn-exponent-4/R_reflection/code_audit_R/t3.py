# Curated by Paata Ivanisvili
from gram import *
# reality at complex points: K(w) with F_j(w); pass conj(w)
import sys
cfg=[([(0,1),('1.12','1.3')],[(0,'0.62'),('0.9','1.28')],"A"),([('-0.25','-0.1'),(0,1),('1.2','1.33')],[(0,'0.2'),('0.5','0.95'),('1.6','1.95')],"B")]
def f(x): return float(A(x))
for S,Sig,name in cfg:
    LS=sum(f(b)-f(a) for a,b in S); LG=sum(f(b)-f(a) for a,b in Sig)
    for T in (8,16,24,32):
        t=T/(LS*LG); g=Gram(S,Sig,t); out=[]
        for w in ((0.5,0),(0.97,0),(1.06,0),(1.45,0),(0.5,.3),(0.98,.1),(1.06,.15),(1.25,.4),(-.5,.5),(1.5,-1.2),(0.6,-2.5)):
            K=g.K(acb(w[0],-w[1])); out.append(f"{relmax(conj(K),K)/(2*t):.4f}")
        print(f"{name} T={T} t={t:.1f}: psi_t at 11 points: "+" ".join(out),flush=True)
