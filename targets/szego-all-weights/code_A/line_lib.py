# Curated by Paata Ivanisvili
# Entropy problem of Part II: rho_s, V(s), next pair Psi_A(s), g_A(s), and the local function e(w).
import numpy as np
from numpy.polynomial import polynomial as Po
from numpy.polynomial.legendre import leggauss
GL=leggauss(24)
class Weight:
    def __init__(self,zeros):            # zeros = list of zeros in [-2,2] with multiplicity
        self.A=np.array([1.0])
        for z in zeros: self.A=Po.polymul(self.A,[-z,1.0])
        self.d=len(zeros); self.k=self.d//2; self.zs=sorted(set(zeros))
        # graded quadrature in x on [-2,2], variable x=2cos(theta), graded near the zeros of A
        pts=sorted(set([-2.0,2.0]+self.zs)); th=[np.arccos(np.clip(p/2,-1,1)) for p in pts][::-1]
        X=[];W=[]
        for a,b in zip(th[:-1],th[1:]):
            m=(a+b)/2; h=m-a
            edges=[0]+[h*2.0**(-j) for j in range(45,-1,-1)]
            for l,r in zip(edges[:-1],edges[1:]):
                x=(l+r)/2+(r-l)/2*GL[0]; w=(r-l)/2*GL[1]
                X+=[a+x,b-x]; W+=[w,w]
        t=np.concatenate(X); w=np.concatenate(W)
        self.x=2*np.cos(t); self.Ax=np.ones_like(t)
        for z in zeros:
            tz=np.arccos(np.clip(z/2,-1,1)); self.Ax*= -4*np.sin((t+tz)/2)*np.sin((t-tz)/2)
        self.nu=w*4*np.sin(t)**2/(2*np.pi)*self.Ax      # dnu
        ok=self.Ax>1e-290; self.x=self.x[ok]; self.Ax=self.Ax[ok]; self.nu=self.nu[ok]; self.nubar=self.nu.sum()
        # Phi' = polynomial part of A*sqrt(l^2-4)
        n=self.d+3; c=np.zeros(2*n+2); co=1.0; ser=np.zeros(2*n+2)  # sqrt(l^2-4)=l*sum binom(1/2,j)(-4)^j l^{-2j}
        b=1.0
        for j in range(n):
            ser[2*j]=b*(-4.0)**j; b*=(0.5-j)/(j+1)
        Phi=np.zeros(self.d+2)
        for i,ai in enumerate(self.A):
            for j in range(0,2*n,2):
                e=i+1-j
                if 0<=e<=self.d+1: Phi[e]+=ai*ser[j]
        self.Phi=Phi
        free=np.array([0,1.0]*(self.k+1)); self.chi0=chi(moments(free))
def jac(data):      # data=(q0,p1,q1,p2,...)-> truncated Jacobi matrix
    n=len(data)//2; J=np.zeros((n+1,n+1))
    for i in range(n):
        J[i,i]=data[2*i]; J[i,i+1]=J[i+1,i]=data[2*i+1]
    return J
def moments(data):  # c_0..c_{len}
    J=jac(data); v=np.zeros(len(J)); v[0]=1; u=[v]
    for i in range(len(J)-1): u.append(J @ u[-1])
    n=len(data); c=np.zeros(n+1)
    for i in range(n+1): c[i]=u[i//2] @ u[i-i//2]
    return c
def chi(c):         # log(1+sum c_n x^n)=sum chi_{n-1} x^n
    n=len(c)-1; l=np.zeros(n+1)
    for m in range(1,n+1): l[m]=c[m]-sum(j*l[j]*c[m-j] for j in range(1,m))/m
    return l[1:]
def data_from_moments(c): # inverse of moments, length len(c)-1 even
    n=(len(c)-1)//2; H=np.array([[c[i+j] for j in range(n+1)] for i in range(n+1)])
    L=np.linalg.cholesky(H); d=[]
    for i in range(n):
        q=L[i+1,i]/L[i,i]-(L[i,i-1]/L[i-1,i-1] if i>0 else 0); p=L[i+1,i+1]/L[i,i]; d+=[q,p]
    return np.array(d)
def tlocal(Wt,w):
    c=chi(moments(w)); return -2*Wt.nubar*np.log(w[1])+Wt.Phi @ (c-Wt.chi0)
