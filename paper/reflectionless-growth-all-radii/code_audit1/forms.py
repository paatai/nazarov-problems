# Curated by Paata Ivanisvili
# Numerical checks for the audit of the N055 paper, version 2 (no proof).
import numpy as np
from scipy.special import loggamma
def G(x,e): return np.imag(loggamma(x+1j*e))
eta=np.concatenate([np.geomspace(1e-7,1e-2,400),np.linspace(1e-2,60,12000)])
def S(d,s,l):
    g0=G(1.0,eta)-np.pi/2 if l==0 else G(l/2,eta)
    return G((l+s-1)/2,eta)+G((l+d+1-s)/2,eta)-g0-G((l+d)/2,eta)
print("A. intervals of s with max S_0 > pi, and l with the maximum")
for d in (20,21,24,30):
    ss=np.linspace(5.01,d-3.01,4*400+1); bad=[s for s in ss if S(d,s,0).max()>np.pi]
    m=max((S(d,d/2+1,l).max(),l) for l in range(0,6))
    print(d,round(min(bad),2),round(max(bad),2),"max/pi at d/2+1:",round(m[0]/np.pi,5),"l =",m[1])
print("B. Lemma 4.5(ii): max over l,eta of Theta_l/pi for s_- = s-2+2e")
def Th(d,s,e,l):
    a=(l-e)/2; M1=(s-1)/2+e; M2=(d+1-s)/2
    A=(lambda x: G(x,eta) if x>0 else G(x+1,eta)-(np.pi-np.arctan(eta/(-x)) if x<0 else np.pi/2))
    return A(a+M1)+A(a+M2)-A(a)-A(a+M1+M2)
for d,s in ((19,10.5),(19,8.0),(14,7.5),(12,6.5),(30,4.5),(60,4.9),(40,37.5)):
    out=[]
    for e in (0.1,0.03,0.01,0.003):
        T=[Th(d,s,e,l) for l in range(0,12)]
        out.append((round(max(t.max() for t in T)/np.pi,5), float('%.2e'%min(((np.pi-T[0])/eta)[:400].min(),1e9)), bool(min(t.min() for t in T)>0)))
    print(d,s,out)
print("C. Lemma 4.10: min of the quotient of the multipliers, gamma -> 0")
def quot(d,s,g):
    tau=(s-1)/2; sig=(d+1-s)/2
    z=np.exp(loggamma(1+g/2+1j*eta)+loggamma(tau-g/2-1j*eta)-loggamma(g/2+sig+1j*eta)-loggamma(d/2-g/2-1j*eta)+2*np.real(loggamma((d-tau)/2+1j*eta)-loggamma(tau/2+1j*eta)))
    return np.real(z)
for d,s in ((19,10.5),(19,8.0),(14,7.5),(12,6.5),(30,4.5),(60,4.9),(40,37.5)):
    b=(s-1)/2; lim=(b*0+2*b*(d+1-s)/2)/b/2*1.0
    print(d,s,[ (float('%.4g'%quot(d,s,g).min()), float('%.4g'%quot(d,s,g)[-1])) for g in (0.2,0.05,0.0)],"limit (tau-b+2 b sigma)/2 with b=tau:",(s-1)/2*(d+1-s)/2)
