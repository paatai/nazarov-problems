# Curated by Paata Ivanisvili
# Check of formula (2.3): det(f_i(x_j)) prod j!/Delta(x) is an eigenvalue of C(X)=int_{U(2)} e^{i tr M U X U*} tensor_s (U X U* - t_s) dU  (k=2, d=2,3), and the eigenvector does not depend on X.
import numpy as np
from numpy.polynomial import polynomial as Pl
from functools import reduce
rng=np.random.default_rng(5)
def Cmat(x,mu,t):
    n=60; g,w=np.polynomial.legendre.leggauss(n); s=(g+1)/2; w=w/2; ph=np.arange(48)*2*np.pi/48; d=len(t); out=np.zeros((2**d,2**d),complex); I=np.eye(2)
    for si,wi in zip(s,w):
        for p in ph:
            psi=np.array([np.sqrt(si),np.sqrt(1-si)*np.exp(1j*p)]); R=np.outer(psi,psi.conj()); A=x[1]*I+(x[0]-x[1])*R
            out+=wi/48*np.exp(1j*np.trace(np.diag(mu) @ A))*reduce(np.kron,[A-ts*I for ts in t])
    return out
for d1,d2 in ((1,1),(2,1),(0,2)):
    mu=np.array([0.7,-1.9]); P=[Pl.polyfromroots(rng.standard_normal(d1)+1j*rng.standard_normal(d1)) if d1 else np.array([1.+0j]),Pl.polyfromroots(rng.standard_normal(d2)+1j*rng.standard_normal(d2)) if d2 else np.array([1.+0j])]
    dP=[Pl.polyadd(Pl.polyder(p) if len(p)>1 else [0j],1j*m*p) for p,m in zip(P,mu)]; N=Pl.polysub(Pl.polymul(P[0],dP[1]),Pl.polymul(P[1],dP[0])); t=Pl.polyroots(N); c=N[-1]
    f=lambda x: np.array([Pl.polyval(x,P[j])*np.exp(1j*mu[j]*x) for j in range(2)])
    for x in ((0.3,1.4),(-0.8,0.5)):
        val=np.linalg.det(np.array([f(x[0]),f(x[1])]))/c/(x[1]-x[0]); C=Cmat(x,mu,t); ev,V=np.linalg.eig(C); j=int(np.argmin(np.abs(ev-val))); print("deg",(d1,d2),"x",x,"value %.8f%+.8fi"%(val.real,val.imag),"nearest eigenvalue error %.1e"%abs(ev[j]-val),"norm C %.4f"%np.linalg.norm(C,2),"bound %.4f"%np.prod([max(abs(x[0]-s),abs(x[1]-s)) for s in t]))
        if x==(0.3,1.4): v=V[:,j]
        else: print("   same eigenvector: residual %.1e"%np.linalg.norm(C @ v-val*v))
