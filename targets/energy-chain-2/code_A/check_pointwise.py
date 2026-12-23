"""Curated by Paata Ivanisvili.
Random test (evidence only) of the pointwise inequality of Section 5 of constructor_A.md, with the constants of the written proof:
  F_1(a,b)  <= 26/Lam + 91*Lam*KK*b*1{b>=B},   F_{-9}(a,b) <= C*Lam + 91*Lam*KK*b*1{b>=B},
KK = kappa(1-exp(-(b^2-xi)/kappa)), B = kappa^0.45, for large kappa and Lam0 <= Lam <= sqrt(kappa)."""
import numpy as np
rng=np.random.default_rng(1)
S=lambda v: np.where(v<=2,v,2+2*np.log(np.maximum(v,2)/2)); Sp=lambda v: np.where(v<=2,1.0,2/np.maximum(v,2))
q=lambda v: np.where(v<=2,.5*v*v,4*v-6); g=lambda v: np.where(v<=2,2/3*v**3-3*v*v+7/3,-13/3)
def F(a,b,kap,Lam,xi):
    KK=-kap*np.expm1(-(b*b-xi)/kap); e=np.exp(-(b*b-xi)/kap)
    Eab=Sp(a)*a*b+q(a)-1.5
    D=np.where((a<=2)&(b<=2),-.5*(a-b)**2,np.where((a>2)&(b>2),-(2/np.maximum(b,1e-300))*(a-b)**2,Sp(a)*a*b-Sp(b)*a*a+q(a)-q(b)))
    return Lam*((2*a*a*b-2)*(1-S(a))+KK*Eab+kap*e*D)+2*a*a*b-2-3*KK+g(a)-e*g(b), KK
for kap in (1e12,1e16,1e24,1e30):
    for Lam in (1e3,1e4,1e6):
        if Lam**2>kap: continue
        B=kap**.45; w1=-1e99; w2=-1e99; r1=0; r2=0
        for rep in range(40):
            n=200000
            b=np.concatenate([2*rng.random(n),np.exp(rng.uniform(np.log(1e-6),np.log(1e3*kap**.5),n)),1+rng.normal(size=n)*Lam**-.5])
            mode=rng.integers(0,3,b.size)
            a=np.where(mode==0,b*(1+rng.normal(size=b.size)*10**rng.uniform(-12,0,b.size)),np.where(mode==1,np.exp(rng.uniform(np.log(1e-6),np.log(1e4*kap**.5),b.size)),2*rng.random(b.size)))
            a=np.abs(a); b=np.abs(b)
            f,KK=F(a,b,kap,Lam,1.0); s=b<B
            w1=max(w1,(f[s]*Lam).max()); r1=max(r1,(f[~s]/(Lam*KK[~s]*b[~s])).max())
            f,KK=F(a,b,kap,Lam,-9.0)
            w2=max(w2,(f[s]/Lam).max()); r2=max(r2,(f[~s]/(Lam*KK[~s]*b[~s])).max())
        print("kappa=%.0e Lam=%.0e  max Lam*F_1 (b<B) = %8.3f  max F_1/(Lam KK b) (b>=B) = %6.3f | max F_-9/Lam (b<B) = %8.3f  ratio (b>=B) = %6.3f"%(kap,Lam,w1,r1,w2,r2))
