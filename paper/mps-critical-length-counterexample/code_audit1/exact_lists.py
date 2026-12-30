# Curated by Paata Ivanisvili
# paper audit 1: exact rational lists of frequencies, real coefficients, direct summation (no product formula).
# g = 1: the construction of the paper. g >= 2: period P_k = L_k+g-b_k and g-1 inserted frequencies (coefficient 0) in each gap between runs.
import itertools, numpy as np
from fractions import Fraction as F
from math import ceil, pi, sqrt, log
def coeff(n):
    c={}
    p=np.ones(n); q=np.convolve(p,p); return np.convolve(q,q)/n**3
def build(alpha,K,g):
    fr=[];co=[];bl=[];R=F(0);ns=[]
    for k in range(1,K+1):
        L=2**k;b=alpha/k;n=ceil(F(k)/alpha**2);P=L+g-b;c=coeff(n);ns.append(n)
        start=len(fr)
        for i in range(4*n-3):
            for l in range(L):
                fr.append(R+i*P+l);co.append((-1)**(i*g+l)*c[i]/n);bl.append(k)
            if i<4*n-4:
                step=(g+1-b)/g
                for s in range(1,g):
                    fr.append(R+i*P+L-1+s*step);co.append(0.0);bl.append(k)
        assert fr[start]==R
        R=R+(4*n-4)*P+L
        assert fr[-1]==R-1
    return fr,np.array(co),np.array(bl),ns
for g in (1,2,3,4):
  for alpha,K in ((F(1,2),2),(F(1,2),3),(F(1,2),4),(F(1,3),3)):
    if g>1 and K==4: continue
    fr,co,bl,ns=build(alpha,K,g)
    gaps=[fr[j+1]-fr[j] for j in range(len(fr)-1)]
    assert min(gaps)==1 and max(gaps)<1+F(1,g) and all(isinstance(x,F) for x in fr)
    N=len(fr);M=sum(1/n for n in ns);al=float(alpha)
    W=float(np.sum(np.abs(co)/np.arange(1,N+1)))
    lam=np.array([float(x) for x in fr]);nz=co!=0
    m=int(12*lam[-1])+1;x,w=np.polynomial.legendre.leggauss(4)
    h=1/m;t=(-.5+h*(np.arange(m)[:,None]+(x+1)/2)).ravel();wt=np.tile(w*h/2,m)
    parts=np.zeros((K,len(t)),complex)
    for s in range(0,len(t),4000):
        E=np.exp(2j*pi*np.outer(t[s:s+4000],lam[nz]))
        for k in range(1,K+1):
            parts[k-1,s:s+4000]=E[:,bl[nz]==k] @ co[nz][bl[nz]==k]
    vals=[float(np.sum(wt*np.abs(sum(sg*p for sg,p in zip(sig,parts))))) for sig in itertools.product([1,-1],repeat=K)]
    lb=min(vals); bound=(16*g/sqrt(M)+128*al)
    print("g=%d alpha=%s K=%d N=%d: gaps in [1,%.4f], W/M=%.3f, int|f| over all signs in [%.4f,%.4f], 2g sqrt(M)+16aM=%.3f, quotient %.4f"%(g,alpha,K,N,float(max(gaps)),W/M,min(vals),max(vals),2*g*sqrt(M)+16*al*M,lb/W))
