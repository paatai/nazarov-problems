# Curated by Paata Ivanisvili
# Check of the algebra of Section 6 and of the index ranges of Section 5 (numerical evidence only).
import numpy as np
from scipy.special import jv, jn_zeros
rng=np.random.default_rng(5)
# (1) formula 3<Phi> = E[3 E_phi (A-2Y)^2 - 3/4 a0^4 - 9/4 sum R^2] and its reduced form
def direct(e,o,re,ro1,ro2,n=400000):
    S=rng.chisquare(2*(e+o),n)
    a0=np.sqrt(S*(1-re-ro1-ro2))*rng.choice([-1,1],n)
    Re=S*re/2; R1=S*ro1/2; R2=S*ro2/2
    th=rng.uniform(0,2*np.pi,(3,n)); ph=rng.uniform(0,2*np.pi,n)
    U=a0+2*np.sqrt(Re)*np.cos(th[0]); V=2*np.sqrt(R1)*np.cos(th[1])+2*np.sqrt(R2)*np.cos(th[2])
    X=np.cos(ph)*U+np.sin(ph)*V; Y=np.cos(ph)**2*e+np.sin(ph)**2*o
    val=X**4-12*X**2*Y+12*Y**2
    A=np.cos(ph)**2*(a0**2+2*Re)+np.sin(ph)**2*2*(R1+R2)
    f1=3*(A-2*Y)**2-.75*a0**4-2.25*(Re**2+R1**2+R2**2)
    Z=R1+R2
    f2=6*(o-Z)**2-.75*a0**4-2.25*(Re**2+R1**2+R2**2)
    return val.mean(),val.std()/n**.5,f1.mean(),f2.mean()
for p in [(20.5,10,0,0,0),(20.5,10,4/7,0,0),(20.5,10,.3,.2,.05),(40.5,20,4/7,0,0)]:
    print(p,["%.1f"%v for v in direct(*p)])
# (2) worst case of p(Z)=6(o-Z)^2-(9/7)(Y-Z)^2-(9/8)Z^2 for Y=3o, Z in [0,1.05 o]
z=np.linspace(0,1.05,2000); print("max p/o^2:",(6*(1-z)**2-9/7*(3-z)**2-9/8*z**2).max())
# (3) ranges k_e, k_o, ratio e/o, and resonance k_e in {2k_o,2k_o-2,2k_o-4}
from scipy.special import gammaln
j=jn_zeros(0,1)[0]
def lJ(k): # log J_k(j) by series
    s=0.;t=1.
    for i in range(60):
        s+=t; t*=-(j/2)**2/((i+1)*(k+i+1))
    return k*np.log(j/2)-gammaln(k+1)+np.log(s)
J1=np.exp(lJ(1))
def lmu(k):
    Lam=k/j-np.exp(lJ(k+1)-lJ(k))
    return np.log(2*np.pi/j)+np.log(k*k+1+2*j*Lam)+2*(lJ(k)-np.log(J1))
for L in [50,200,1000,1e4,1e5,1e6]:
    k=2
    while lJ(k+1)>=-L: k+=1
    K=k; lK=np.log(K)
    ke=max(k for k in range(2,3*K+20,2) if lJ(k)>=-L-1.9*lK)
    ko=max(k for k in range(3,3*K+20,2) if lmu(k)>=-L-5.9*lK)
    e=(ke+1)/2;o=(ko+1)/2;Y=e+o
    zz=np.linspace(0,1.02*o,500); m=(6*(o-zz)**2-9/7*(Y-zz)**2-9/8*zz**2).max()
    print("log(1/eta)=%g K=%d ke=%d ko=%d 2ko-ke=%d e/o=%.3f  max p/K^2=%.3f"%(L,K,ke,ko,2*ko-ke,e/o,m/K**2))
