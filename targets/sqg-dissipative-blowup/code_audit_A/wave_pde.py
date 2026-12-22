# Curated by Paata Ivanisvili
# Audit A.  W_s+V_lam[W].grad_lam W+d(-Delta_lam)^al W=0 on (R/2piZ) x (long periodic Y), start b+first order wave of amplitude rho.
# Measured: A12, A21 (velocity gradient at 0 in X=x/lam,Y).  Prediction without dissipation: A21=rho e^{hs} lam^2 G(pF)(0).
# Then the same with dissipation d: the relative change must be O(d) (Proposition 5.1: errors are powers of d).
import numpy as np, spectrum as sp
from numpy.fft import rfft2,irfft2,fftfreq,rfftfreq
from scipy.linalg import eigh
from scipy.special import k0
from scipy.optimize import brentq
mu=.05; lf=brentq(lambda k:sp.zz(k)+mu**2,sp.kb,sp.lc,xtol=1e-14); h=lf*mu
DD,KK=sp.forms(lf); v,Q=eigh(KK); R=Q*np.sqrt(v)@Q.T; ww=eigh(R@DD@R)[1][:,0]
qq=R@ww/mu/np.sqrt(2)/sp.q; PP=np.linalg.solve(R,ww)/np.sqrt(2)/sp.q; sg=np.sign(np.sum(qq*sp.f*sp.W)); qq*=sg; PP*=sg   # L^2(E) normalization of [S],(7.9)
val=lf**2*2*np.sum(k0(lf*sp.y)/np.pi*sp.W*sp.f*mu*qq); U1=2/np.pi*np.sum(sp.W*sp.p/sp.y)
print('lambda_f=%.4f h=%.5f  U\'(0)=%.4f  A21/r=lambda^2 G(pF)(0)=%.4f'%(lf,h,U1,val))
nY,nx,Ly=1536,32,12.; Y=(np.arange(nY)-nY//2)*2*Ly/nY; x=2*np.pi*np.arange(nx)/nx
def prof(a): return np.where((a>1)&(a<1+sp.e0),np.exp(-1/np.maximum((a-1)/sp.e0*(1-(a-1)/sp.e0),1e-9)),0.)
p=prof(np.abs(Y))*np.sign(Y); p/=np.sum(p[Y>0])*(Y[1]-Y[0]); b=1-np.cumsum(np.where(Y>0,p,0.))*(Y[1]-Y[0]); b=np.where(Y>0,b,0); b=np.where(Y<=0,np.interp(-Y,Y,b),b); b[nY//2]=1.
f=np.sqrt(np.abs(p)); ip=lambda g:np.interp(np.abs(Y),sp.y,g,left=0,right=0)
pF=f*mu*(ip(qq)+1j*np.sign(Y)*ip(PP))          # p F = phi v_+ , v_+=mu(q+i j P)
kY=2*np.pi*fftfreq(nY,2*Ly/nY)[:,None]; kx=rfftfreq(nx,1/nx)[None,:]*lf; K=np.hypot(kY,kx); K1=np.where(K==0,1,K); al=.05
mask=((np.abs(kY)<np.abs(kY).max()*2/3)&(kx<kx.max()*2/3))*1.0
def rhs(Fh,d):
    g=lambda m:irfft2(m*Fh,s=(nY,nx)); u1=g(-1j*kY/K1); u2=g(1j*kx/K1)
    return -mask*rfft2(u1*g(1j*kx)+u2*g(1j*kY))-d*K**(2*al)*Fh
def A(Fh):
    e=lambda m:irfft2(m*Fh,s=(nY,nx))[nY//2,0]; return e(kY**2/K1),e(-kx**2/K1)     # -d_Y^2 P, d_X^2 P
rho=.004; W0=b[:,None]-rho*np.real(np.exp(1j*x)[None,:]*pF[:,None])
def run(d,T,dt=.04):
    F=rfft2(W0)*mask; out=[A(F)]; n=int(round(T/dt))
    for i in range(n):
        a=rhs(F,d); b_=rhs(F+dt/2*a,d); c=rhs(F+dt/2*b_,d); e=rhs(F+dt*c,d); F=F+dt/6*(a+2*b_+2*c+e)
        if (i+1)%(n//4)==0: out.append(A(F))
    return np.array(out)
T=40.; r0=run(0,T); s=np.linspace(0,T,5)
print('s      ',s); print('A12    ',np.round(r0[:,0],4)); print('A21/(rho e^{hs} pred)',np.round(r0[:,1]/(rho*np.exp(h*s)*val),4))
for d in (1e-3,1e-4,1e-5):
    q=run(d,T); print('d=%.0e  relative change of A21 divided by d:'%d,np.round((q[1:,1]/r0[1:,1]-1)/d,2),' of A12:',np.round((q[1:,0]/r0[1:,0]-1)/d,2))
