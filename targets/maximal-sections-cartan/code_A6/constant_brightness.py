# Curated by Paata Ivanisvili
# R^5 (m = 1), numerical: invariant bodies of constant brightness with surface area density 1+lam*f(F), f odd. V = M_K-A_K.
# Printed: (P_K-A_K)(q), int_0^1 V s^-2 ds and their quotient (it has to be 1 for a counterexample); -a_tt/n at the maximum (1 for the ball); position t of the largest section.
import numpy as np, sys
from numpy.polynomial import chebyshev as Ch
src = open('../code_A/check_identity.py').read().split("poly = lambda")[0]; exec(src)
from scipy.special import gammaln
m,n=1,4; kapn=np.pi**2/2; r6=np.sqrt(6)
D=60; X=np.cos(np.pi*np.arange(D+1)/D); Vm=Ch.chebvander(X,D)
def dmat(k):
    M=np.zeros((D+1,D+1))
    for j in range(D+1):
        e=np.zeros(D+1); e[j]=1; M[:,j]=Ch.chebval(X,Ch.chebder(e,k)) if j>=k else 0
    return M
V1,V2=dmat(1),dmat(2)
def solveH(S,H0=None):
    a=np.zeros(D+1); a[0]=1.0
    if H0 is not None: a=H0.copy()
    for it in range(60):
        H,Hx,Hxx=Vm@a,V1@a,V2@a; q=1-X*X
        r0=H+9*q*Hxx-9*X*Hx; p=H**3-27*q*H*Hx**2-9*X*H*H*Hx+27*q*X*Hx**3
        R=r0*p**m-S; dr0=Vm+(9*q)[:,None]*V2-(9*X)[:,None]*V1
        dp=(3*H*H-27*q*Hx**2-18*X*H*Hx)[:,None]*Vm+(-54*q*H*Hx-9*X*H*H+81*q*X*Hx**2)[:,None]*V1
        J=(p**m)[:,None]*dr0+(m*r0*p**(m-1))[:,None]*dp; d=np.linalg.solve(J,-R); a=a+d
        if np.abs(d).max()<1e-12: break
    return a,np.abs(R).max(),r0.min(),p.min()
data=setup(1,28)
class Sect:
    def __init__(s,a):
        s.a=a; a1=Ch.chebder(a); a2=Ch.chebder(a,2)
        hh=lambda t:Ch.chebval(np.cos(3*t),a); h1=lambda t:-3*np.sin(3*t)*Ch.chebval(np.cos(3*t),a1); h2=lambda t:-9*np.cos(3*t)*Ch.chebval(np.cos(3*t),a1)+9*np.sin(3*t)**2*Ch.chebval(np.cos(3*t),a2)
        D2=64; nd=np.cos(np.pi*(np.arange(D2)+.5)/D2); an=np.arccos(nd)/3; t=an.copy()
        for _ in range(200): t=t-np.clip((t+np.arctan2(h1(t),hh(t))-an)/(1+(h2(t)*hh(t)-h1(t)**2)/(hh(t)**2+h1(t)**2)),-.03,.03)
        s.co=Ch.chebfit(nd,np.hypot(hh(t),h1(t)),D2-1); s.cd=Ch.chebder(s.co); s.res=np.abs(t+np.arctan2(h1(t),hh(t))-an).max(); s.rng=(np.hypot(hh(t),h1(t)).min(),np.hypot(hh(t),h1(t)).max())
    def A(s,tau,t):
        Y,r2,prod,W=data; u=dirs(tau); ev=dirs(tau+np.pi/2)
        b0=np.cos(3*tau)/r6; b1=Y*(u*u*ev).sum(); b2=Y**2*(u*ev*ev).sum()-(u[0]*r2[0]+u[1]*r2[1]+u[2]*r2[2])
        b3=(Y**3*np.sin(3*tau)-c*Y*(ev[0]*r2[0]+ev[1]*r2[1]+ev[2]*r2[2])+2*c*prod)/r6; r=np.ones_like(Y)
        for _ in range(12):
            R=np.sqrt(t*t+r*r); T=t**3*b0+3*t*t*r*b1+3*t*r*r*b2+r**3*b3; z=np.clip(r6*T/R**3,-1,1)
            Tr=3*t*t*b1+6*t*r*b2+3*r*r*b3; zr=r6*(Tr/R**3-3*T*r/R**5); st=(R-Ch.chebval(z,s.co))/(r/R-Ch.chebval(z,s.cd)*zr); r=r-np.clip(st,-.3,.3)
        return (W*r**n).sum()
def analyse(a,Ns=12):
    B=Sect(a); xs,wx=np.polynomial.legendre.leggauss(Ns); ss=(xs+1)/2; wx=wx/2; Vv=[];Av=[];T=[];Att=[]
    for s in ss:
        tau=np.arccos(s)/3; f=lambda t:B.A(tau,t); ts=np.linspace(-.3,.3,13); v=[f(t) for t in ts]; k=int(np.argmax(v)); t=ts[k]; h=.02
        for _ in range(8):
            f0,fp,fm=f(t),f(t+h),f(t-h); d2=(fp+fm-2*f0)/h**2; dt=-((fp-fm)/(2*h))/d2; t+=np.clip(dt,-.1,.1)
            if abs(dt)<1e-9: break
        A0=f(0.0); Vv.append(f(t)-A0); Av.append(A0); T.append(t); Att.append(-d2/n)     # ball: a_tt=-n (units kappa_n)
    Vv,Av,T,Att=map(np.array,(Vv,Av,T,Att)); A0=B.A(np.pi/6,0.0); d0=1-A0
    I2=(wx*Vv/ss**2).sum(); IV=(wx*Vv).sum(); mPA=(wx*(1-Av)).sum()
    return d0,I2,IV,mPA,T,Att,B.rng,B.res,ss,Vv,Av
if __name__=='__main__':
    for nm, f, lam in (('F', lambda x: x, .1), ('F', lambda x: x, .9), ('4F^3-3F', lambda x: 4*x**3-3*x, .9), ('tanh(3F)/tanh(3)', lambda x: np.tanh(3*x)/np.tanh(3), .9)):
        H = None
        for l in np.linspace(.1, 1, 10): H, res, r0, p = solveH(1+l*lam*f(X), H)
        d0, I2, IV, mPA, T, Att, rng, rs, ss, Vv, Av = analyse(H)
        print('%-17s lam=%.1f |x| in %.3f..%.3f, smallest radius of curvature %.3f | (P-A)(q) %.6f  int V/s^2 %.6f  quotient %.4f | -a_tt/n %.3f..%.3f | t %.3f..%.3f' % (nm, lam, rng[0], rng[1], r0, d0, I2, I2/d0, Att.min(), Att.max(), T.min(), T.max()), flush=True)
