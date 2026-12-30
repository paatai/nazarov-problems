# Curated by Paata Ivanisvili
# (D) with two junctions (M = 3), scalar and matrix inner functions, arbitrary piece lengths.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
from delay_test import blaschke, rng
def lamM(a,b,Os,N,nt=14,ny=60):
    x,w=leggauss(nt); y,v=leggauss(ny); y=b/2*y; v=b/2*v
    e=np.concatenate([[0],np.cumsum(a)])-sum(a)/2; Bl=[]
    E=[]
    for i in range(len(a)):
        t=(e[i]+e[i+1])/2+a[i]/2*x; ww=a[i]/2*w
        E.append(np.exp(-2j*np.pi*np.outer(y,t))*np.sqrt(v)[:,None]*np.sqrt(ww)[None,:])
    B=np.zeros((ny*N,len(a)*nt*N),dtype=complex)
    for k in range(ny):
        O=np.eye(N,dtype=complex)
        for i in range(len(a)):
            if i>0: O=O @ Os[i-1](y[k])
            B[k*N:(k+1)*N,i*nt*N:(i+1)*nt*N]=np.kron(E[i][k][None,:],O)
    return np.linalg.norm(B,2)**2
if __name__=="__main__":
    out=[]
    for tr in range(300):
        N=int(rng.integers(1,3)); M=int(rng.integers(3,5)); area=rng.uniform(.4,2.5)
        a=rng.random(M)+.1; a=a/a.sum()
        Os=[blaschke(N,int(rng.integers(1,4)))[0] for _ in range(M-1)]
        l0=lamM([1.0],area,[],1,nt=30); l=lamM(a,area,Os,N); out.append((l-l0,l0,N,M))
    out.sort(key=lambda r:-r[0]); print(out[:5]); print("violations",sum(o[0]>1e-9 for o in out),"of",len(out))
