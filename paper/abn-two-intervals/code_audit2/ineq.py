# Curated by Paata Ivanisvili
"""N131 paper audit 2: Theorem 1.1 tested directly: norms of P_Sigma P_E for random two intervals of equal length and random unions Sigma, and the identity (6.2)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from ident import *
rng=np.random.default_rng(4)
def nodes(iv,n):
    x,w=leggauss(n); return np.concatenate([(a+b)/2+(b-a)/2*x for a,b in iv]),np.concatenate([(b-a)/2*w for a,b in iv])
def norm2(E,S):
    R=max(b for a,b in E)-min(a for a,b in E); Y=max(b for a,b in S)-min(a for a,b in S); m=.5*(S[0][0]+S[-1][1]); S=[(a-m,b-m) for a,b in S]; m=.5*(E[0][0]+E[-1][1]); E=[(a-m,b-m) for a,b in E]      # translations do not change the norm
    t,wt=nodes(E,30+int(2.5*Y*max(b-a for a,b in E))); y,wy=nodes(S,30+int(2.5*R*max(b-a for a,b in S))); return np.linalg.norm(np.sqrt(wy)[:,None]*np.exp(-2j*pi*np.outer(y,t))*np.sqrt(wt)[None,:],2)**2
if __name__=="__main__":
    worst=-9
    for k in range(1500):
        c=rng.uniform(.1,1.); gap=rng.exponential(1.)*rng.choice([0,.05,1,4]); N=rng.integers(1,5); L=rng.dirichlet(np.ones(N))*rng.uniform(.1,2.5); g=rng.exponential(rng.choice([.05,.5,3]),N); S=[]; p=rng.uniform(-2,2)
        for l,h in zip(L,g): S.append((p,p+l)); p+=l+h
        E=[(-c,0.),(gap,gap+c)]; v=norm2(E,S); l0=norm2([(-c,c)],[(-L.sum()/2,L.sum()/2)]); worst=max(worst,(v-l0)/(1-l0)); 
    print("Theorem 1.1, 1500 random pairs: largest (norm^2-lambda_0)/(1-lambda_0) = %.2e"%worst)
    # optimized Sigma for given E: alternate between the best f and the level set of |f^|^2
    worst=-9
    for k in range(24):
        c=.5; gap=rng.choice([.02,.1,.3,1.,2.5]); s=rng.uniform(.3,2.2); E=[(-c,0.),(gap,gap+c)]; t,wt=nodes(E,40); xi=np.linspace(-9,9,18001); h=xi[1]-xi[0]; F=np.exp(-2j*pi*np.outer(xi,t))*np.sqrt(wt); n=int(round(s/h)); ph=rng.uniform(0,6.28); u=np.exp(1j*ph*(t>0))*np.exp(-rng.uniform(0,4)*abs(t-gap/2))
        for it in range(80):
            a=abs(F @ u)**2; idx=np.argsort(-a)[:n]; A=F[idx]; val,vec=np.linalg.eigh(h*A.conj().T @ A); u=vec[:,-1]
        l0=norm2([(-c,c)],[(-n*h/2,n*h/2)]); worst=max(worst,(val[-1]-l0)/(1-l0))
    print("best Sigma by iteration, 24 starts: largest (norm^2-lambda_0)/(1-lambda_0) = %.2e"%worst)
