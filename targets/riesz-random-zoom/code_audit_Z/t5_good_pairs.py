# Curated by Paata Ivanisvili
# T5 (version 2 of the text): Lemma 3(i) for good pairs and ALL kappa in [0,2], s+kappa<=d, also near kappa=0 (needed for (F1)):
#   sign of Xi_l = A(p1+l/2)+A(p2+l/2)-A(s1+l/2)-A(s2+l/2) and of f(kappa); monotonicity of A'(u+l/2)/psi'(u).
import numpy as np
from scipy.special import loggamma, digamma as ps, polygamma
def Aim(u,e): return loggamma(u+1j*e).imag
good=lambda s,d: ps(1.5)+ps((d+1)/2)-ps(s/2)-ps((d-s)/2)
eta=np.exp(np.linspace(np.log(1e-3),np.log(200),160))
def check(s,d):
    m1=np.inf; m2=np.inf
    for k in np.concatenate([[0,1e-3,1e-2],np.linspace(.05,min(2,d-s),25)]):
        p1=1.5+k/4; p2=(d+1)/2-k/4; g1=s/2+k/4; g2=(d-s)/2-k/4
        m2=min(m2,ps(p1)+ps(p2)-ps(g1)-ps(g2))
        for l in list(range(0,12))+[20,40,80]:
            X=Aim(p1+l/2,eta)+Aim(p2+l/2,eta)-Aim(g1+l/2,eta)-Aim(g2+l/2,eta)
            scale=np.minimum(eta,1/eta)/(1+l)**2
            m1=min(m1,(X/scale).min())
    return m1,m2
print("pair, s, gap in (G), min f(kappa), min Xi_l/scale over kappa in [0,2]")
for n,d,ds in ((3,12,.05),(3,25,.01),(4,12,.1),(4,15,.02),(4,15,.08),(5,12,.05),(5,12,.3),(7,12,0.),(8,12,.05),(11,15,0.),(2,40,.4),(4,11,.4),(6,11,.4)):
    s=n+ds; a,b=check(s,d); print((n,d),s,f"{good(s,d):.4f}",f"{b:.4f}",f"{a:.3g}")
print("not good:",[(n,d,round(float(good(n,d)),4),f"{check(n,d)[0]:.3g}") for n,d in ((6,12),(4,16))])
u=np.linspace(.05,30,1500); j=np.arange(0,6000)[:,None]; bad=0
for l in (0,1,2,5,20):
    for e in (.01,.3,1,5,40):
        Ap=(e/((u+l/2+j)**2+e*e)).sum(0)+np.pi/2-np.arctan((u+l/2+5999.5)/e); lam=Ap/polygamma(1,u)
        bad+=int((np.diff(lam)<-1e-12*lam[1:]).sum())
print("violations of the monotonicity of A'(u+l/2)/psi'(u):",bad)
