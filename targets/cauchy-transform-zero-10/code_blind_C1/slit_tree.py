# Curated by Paata Ivanisvili
# Two real slits: own slit K_p=[1,2] of a node (atom at 0) and the slit of one child at -rho (length delta, delta=c1*rho^1.5).
# Real symmetric maps f with prescribed ellipses: f = z + h_1 + h_2, solved by collocation in the exterior coordinates.
# Checks: signs, D = C0*a balance, and independence of rho.
import numpy as np
def ext(z,k,r):                       # exterior coordinate of slit [k-2r,k+2r]
    w=(z-k)/r; s=np.sqrt(w-2+0j)*np.sqrt(w+2+0j); return (w+s)/2
def solve(slits,lams,N=12,M=64):
    # f=z+sum_j sum_n c_jn om_j^{-n}, c real; image of slit j = shift + scale*(e^{it}+(1-lam)e^{-it}) (ellipse)
    J=len(slits); t=(np.arange(M)+.5)*np.pi/M
    # unknown: c_jn (J*N), shift_j, scale_j
    nun=J*N+2*J; A=[];b=[]
    for j,(k,r) in enumerate(slits):
        e=np.exp(1j*t); z=k+r*(e+1/e)
        cols=np.zeros((M,nun),complex)
        for i,(k2,r2) in enumerate(slits):
            om=e if i==j else ext(z.real+0j,k2,r2)
            for n in range(N): cols[:,i*N+n]=r2*om**(-(n+1))
        cols[:,J*N+2*j]=-1; cols[:,J*N+2*j+1]=-r*(e+(1-lams[j])/e)
        A.append(cols.real);A.append(cols.imag);b.append(-z.real);b.append(-z.imag)
    A=np.vstack(A);b=np.concatenate(b); x,res,rk,sv=np.linalg.lstsq(A,b,rcond=None)
    err=np.max(np.abs(A @ x-b)); c=x[:J*N].reshape(J,N); return c,err
def P(z0,slits,c,h=1e-4):
    f=lambda z:z+sum(r*c[i,n]*ext(z,k,r)**(-(n+1)) for i,(k,r) in enumerate(slits) for n in range(c.shape[1]))
    zz=z0+h*np.exp(2j*np.pi*np.arange(16)/16); v=np.array([f(z) for z in zz])
    a1=np.mean(v*np.exp(-2j*np.pi*np.arange(16)/16))/h; a2=np.mean(v*np.exp(-4j*np.pi*np.arange(16)/16))/h**2
    return (2*a2/a1).real
own=(1.5,.25)
c,e=solve([own],[1.0]); D1=P(0j,[own],c)
print("single slit: D(1) =",D1," a(1) =",-c[0,0]*own[1]**2," collocation error",e)
a1=-c[0,0]*own[1]**2; C0=D1/a1; c1=np.sqrt(C0/2); print("C0 =",C0," c1 =",c1)
for rho in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
    d=c1*rho**1.5; ch=(-rho+1.5*d,.25*d)
    for lam in ((0,0),(1,0),(0,1),(1,1)):
        c,e=solve([own,ch],lam); print(f"rho={rho:7} open(own,child)={lam}: P(0)={P(0j,[own,ch],c,h=rho/20):+.6f}  err {e:.1e}")
