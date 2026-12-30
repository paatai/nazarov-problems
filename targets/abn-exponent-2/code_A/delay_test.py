# Curated by Paata Ivanisvili
# Test of (D) for scalar and matrix inner functions, M = 2 (one junction).
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def lam(a1,a2,b,Ofun,N,nt=18,ny=70):
    # J1=[-a1,0], J2=[0,a2], I=[-b/2,b/2]
    t,w=leggauss(nt); t1=-a1/2+a1/2*t; w1=a1/2*w; t2=a2/2+a2/2*t; w2=a2/2*w
    y,v=leggauss(ny); y=b/2*y; v=b/2*v
    E1=np.exp(-2j*np.pi*np.outer(y,t1))*np.sqrt(v)[:,None]*np.sqrt(w1)[None,:]
    E2=np.exp(-2j*np.pi*np.outer(y,t2))*np.sqrt(v)[:,None]*np.sqrt(w2)[None,:]
    B=np.zeros((ny*N,2*nt*N),dtype=complex)
    for k in range(ny):
        O=Ofun(y[k])
        B[k*N:(k+1)*N,:nt*N]=np.kron(E1[k][None,:],np.eye(N))
        B[k*N:(k+1)*N,nt*N:]=np.kron(E2[k][None,:],O)
    return np.linalg.norm(B,2)**2
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def blaschke(N,deg):
    U=np.eye(N,dtype=complex); fac=[]
    for _ in range(deg):
        v=rng.normal(size=N)+1j*rng.normal(size=N); v/=np.linalg.norm(v)
        fac.append((v,rng.normal()*1.0,rng.exponential(.7)+.12))
    Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); Q,_=np.linalg.qr(Z)
    def O(y):
        M=np.eye(N,dtype=complex)
        for v,p,eta in fac:
            b=(y-p+1j*eta)/(y-p-1j*eta)
            M=M @ (np.eye(N)+(b-1)*np.outer(v,v.conj()))
        return M @ Q
    return O,[(np.round(v,2).tolist(),round(p,2),round(e,2)) for v,p,e in fac]
if __name__=="__main__":
    worst=[]
    for tr in range(600):
        N=int(rng.integers(1,4)); deg=int(rng.integers(1,5)); area=rng.uniform(.3,3.)
        f=rng.uniform(.15,.85); O,info=blaschke(N,deg)
        l0=lam(f,1-f,area,lambda y:np.eye(1),1)
        l=lam(f,1-f,area,O,N)
        worst.append((l-l0,l0,N,deg,round(area,2),round(f,2),info if N==1 else ''))
    worst.sort(key=lambda r:-r[0])
    for r in worst[:8]: print(r)
    print("violations",sum(r[0]>1e-9 for r in worst),"of",len(worst))
