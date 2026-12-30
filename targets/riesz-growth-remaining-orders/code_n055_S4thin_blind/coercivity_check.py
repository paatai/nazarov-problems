# Curated by Paata Ivanisvili
# Check of (4.3): T = int (K_s*q).(K_{s1}*q) q dx >= c I_kappa[q], m=3, s=m+g, s1=m-g+kappa, q>=0 a sum of Gaussians on an axis.
import numpy as np
from scipy.special import hyp1f1, gamma
m=3
Lz,LR,nz,nR=9.0,7.0,280,170
xz,wz=np.polynomial.legendre.leggauss(nz); xr,wr=np.polynomial.legendre.leggauss(nR)
z=Lz*xz; wz=Lz*wz; R=LR*(xr+1)/2; wr=LR*wr/2
Z,RR=np.meshgrid(z,R,indexing='ij'); W=np.outer(wz,wr)*2*np.pi*RR
def field(o,sig,z0):            # K_o * p_sig(.-z0 e), o in (1,m+1)
    r2=(Z-z0)**2+RR**2; a=(o-1)/2; u=-r2/(4*sig)
    c=(4*sig)**((1-o)/2)*gamma((m+1-o)/2)/gamma(m/2)
    d=c*(a/(m/2))*hyp1f1(a+1,m/2+1,u)*(-2/(4*sig))/(1-o)   # (1/(1-o)) * (1/r) d/dr of the potential
    return d*(Z-z0),d*RR
def heat(sig,z0): return (4*np.pi*sig)**(-m/2)*np.exp(-((Z-z0)**2+RR**2)/(4*sig))
def T(q,s,s1):
    f=sum(a*heat(sg,z0) for a,sg,z0 in q); V=[0,0]; Wf=[0,0]
    for a,sg,z0 in q:
        v=field(s,sg,z0); w=field(s1,sg,z0)
        V=[V[i]+a*v[i] for i in (0,1)]; Wf=[Wf[i]+a*w[i] for i in (0,1)]
    return np.sum(W*f*(V[0]*Wf[0]+V[1]*Wf[1]))
def I(q,kap):
    ls=np.linspace(np.log(2e-3),np.log(60),50); tot=[]
    for l in ls:
        S=np.exp(l); gz=sum(-a*heat(sg+S,z0)*(Z-z0)/(2*(sg+S)) for a,sg,z0 in q); gr=sum(-a*heat(sg+S,z0)*RR/(2*(sg+S)) for a,sg,z0 in q)
        tot.append(S**((3-kap)/2)*np.sum(W*(gz**2+gr**2)**1.5))
    return np.trapezoid(tot,ls)
tests={"one":[(1,.2,0)],"two":[(1,.05,-1),(1,.05,1)],"plate":[(1,.3,x) for x in np.arange(-4,4.1,.5)],
 "ripple":[(1+.5*(-1)**i,.1,x) for i,x in enumerate(np.arange(-4,4.1,.5))],"small+large":[(1,1.0,0),(.02,.02,2)]}
for g in (0.2,0.5,0.8):
    for kap in (0.01,0.1):
        if kap>=g: continue
        print("g",g,"kappa",kap,{k:round(float(T(q,m+g,m-g+kap)/I(q,kap)),4) for k,q in tests.items()})
