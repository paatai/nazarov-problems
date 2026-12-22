# Curated by Paata Ivanisvili
# row of vertical segments {n}x[-b,b] with density rho(y): p.v. int kappa(y-y') rho(y') dy' = 0
import numpy as np
from scipy.optimize import brentq
pi=np.pi
def kap(y): return -pi/np.tanh(pi*y)+2*pi**2*y/np.sinh(pi*y)**2
def kreg(y):
    y=np.where(np.abs(y)<1e-4,1e-4,y); return kap(y)-1/y
def solve(b,N=60):
    # rho=sqrt(b^2-y^2) sum c_k U_{2k}(y/b);  pv int sqrt(1-t^2)U_{n}(t)/(x-t) dt = pi T_{n+1}(x)
    x=np.cos(pi*(np.arange(1,2*N+2))/(2*N+2)); w=pi/(2*N+2)*np.sin(pi*np.arange(1,2*N+2)/(2*N+2))**2  # Gauss-Cheb 2nd kind for sqrt(1-t^2)
    t=x
    th=np.arccos(x)
    U=np.array([np.sin((2*k+1)*th)/np.sin(th) for k in range(N)])
    xc=np.cos(pi*(np.arange(N)+0.5)/(2*N))  # positive collocation points
    A=np.zeros((N,N))
    for k in range(N):
        A[:,k]=b*pi*np.cos((2*k+1)*np.arccos(xc)) + b*b*(kreg(b*(xc[:,None]-t[None,:]))*(w*U[k])[None,:]).sum(1)
    mass=np.array([b*b*(w*U[k]).sum() for k in range(N)])
    return A,mass,t,w,U
def sing(b):
    A,m,_,_,_=solve(b,30); return np.linalg.svd(A,compute_uv=False)[-1],np.linalg.det(A/np.abs(A).max())
bs=np.linspace(.3,.7,41); d=[sing(b)[1] for b in bs]; s=[sing(b)[0] for b in bs]
i=[j for j in range(40) if d[j]*d[j+1]<0]; print("sign changes at",bs[i], "min sv",min(s),bs[int(np.argmin(s))])
for j in i:
    b=brentq(lambda b:sing(b)[1],bs[j],bs[j+1])
    A,m,t,w,U=solve(b,30); c=np.linalg.svd(A)[2][-1]; c=c/(m@c)
    f=(c[:,None]*U).sum(0)            # rho=sqrt(b^2-y^2) f
    rho=b*np.sqrt(1-t**2)*f
    # int rho^3 dy = b^4 int (1-t^2)^{3/2} f^3 dt
    q=b**4*(w*(1-t**2)*f**3).sum()
    print("b",b,"rho(0) %.4f min f %.3f"%(rho[len(t)//2],f.min()),"mean theta^2 = %.5f"%q)
