# Curated by Paata Ivanisvili
# Paper audit 2 (centres-two-distances): own evaluation of (4.4) for general eta: height of b for the wedge K_eps.
import numpy as np
from numpy.polynomial.legendre import leggauss
X,W_=leggauss(120)
def rule(a,b):
    x,w=X,W_; return (b-a)/2*x+(a+b)/2,(b-a)/2*w
def beta(d,eta,eps):
    n=d-1; q=np.sqrt(1-eta**2)
    # on [eta,1] use t = sin s
    s,ws=rule(np.arcsin(eta),np.pi/2); t1,w1=rule(0,eta)
    P,wP=rule(0,eps)
    L=np.sin(eps)**(n-2)
    f1=1-(1-q)*t1/eta
    num=np.cos(eps)*L*(np.sum(w1*t1**(n-1)*f1)+np.sum(ws*np.cos(s)*np.sin(s)**(n-1)*np.cos(s)))
    den=L*(np.sum(w1*t1**(n-2)*f1)+np.sum(ws*np.cos(s)*np.sin(s)**(n-2)*np.cos(s)))
    rt=np.sqrt(1+((1-q)/eta)**2)
    A1=rt*np.sum(w1*t1**n)+np.sum(ws*np.sin(s)**n)     # sqrt(1+f'^2) dt = ds
    A0=rt*np.sum(w1*t1**(n-1))+np.sum(ws*np.sin(s)**(n-1))
    num+=np.sum(wP*np.sin(P)**(n-2)*np.cos(P))*A1; den+=np.sum(wP*np.sin(P)**(n-2))*A0
    return num/den
for d,e,p in ((3,.72,.51),(4,.82,.32),(5,.87,.23),(6,.90,.19)): print(d,e,p,round(beta(d,e,p),6))
# best wedge
from itertools import product
for d in (3,4,5,6):
    best=max((beta(d,e,p),e,p) for e in np.arange(.5,.97,.01) for p in np.arange(.02,1.2,.01)); print('best wedge',d,[round(x,4) for x in best])
# limit eps -> 0 with eta = (n+1)c_n/n: value tends to c_{d-1}
c={2:.4278734,3:.5970825,4:.6896416,5:.7481239}
for d in (3,4,5,6):
    n=d-1; print('eps->0',d,[round(beta(d,(n+1)*c[n]/n,p)-c[n],7) for p in (.05,.02,.01)])
