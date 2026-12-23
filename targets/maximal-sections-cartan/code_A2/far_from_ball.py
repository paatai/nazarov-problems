# Curated by Paata Ivanisvili
# m = 2 (R^8): invariant bodies of constant brightness, S(F)+S(-F) = 2: solve the invariant Minkowski problem, compute M_K and A_K by planar boundary integrals.
# Printed: ratio of N''(0) = -l_2(M_K-A_K) (from A_ts^2/|A_tt|) and the mean value of P_K-M_K; it would have to be 1 for a solution. Units: volume of the unit ball of R^7 = 1.
import numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.optimize import brentq
m=2; n=7
D=80; X=np.cos(np.pi*np.arange(D+1)/D)
V=Ch.chebvander(X,D)
def dmat(k):
    M=np.zeros((D+1,D+1))
    for j in range(D+1):
        e=np.zeros(D+1); e[j]=1; M[:,j]=Ch.chebval(X,Ch.chebder(e,k)) if j>=k else 0
    return M
V1,V2=dmat(1),dmat(2)
def solveH(S,H0=None):          # S values at X
    a=np.zeros(D+1); a[0]=1.0
    if H0 is not None: a=H0.copy()
    for it in range(60):
        H,Hx,Hxx=V@a,V1@a,V2@a; q=1-X*X
        r0=H+9*q*Hxx-9*X*Hx; p=H**3-27*q*H*Hx**2-9*X*H*H*Hx+27*q*X*Hx**3
        R=r0*p**m-S
        dr0=V+(9*q)[:,None]*V2-(9*X)[:,None]*V1
        dp=(3*H*H-27*q*Hx**2-18*X*H*Hx)[:,None]*V+(-54*q*H*Hx-9*X*H*H+81*q*X*Hx**2)[:,None]*V1
        J=(p**m)[:,None]*dr0+(m*r0*p**(m-1))[:,None]*dp
        d=np.linalg.solve(J,-R); st=1.0
        a=a+st*d
        if np.abs(d).max()<1e-12: break
    return a,np.abs(R).max(),r0.min(),p.min()
G,WG=np.polynomial.legendre.leggauss(24)
class Body:
    def __init__(s,a):
        s.a=a; s.a1=Ch.chebder(a); s.a2=Ch.chebder(a,2)
    def h(s,t): return Ch.chebval(np.cos(3*t),s.a)
    def hp(s,t): return -3*np.sin(3*t)*Ch.chebval(np.cos(3*t),s.a1)
    def r0(s,t):
        x=np.cos(3*t); return Ch.chebval(x,s.a)+9*(1-x*x)*Ch.chebval(x,s.a2)-9*x*Ch.chebval(x,s.a1)
    def pt(s,t,tau):             # coordinates a=<x,u>, b=<x,u'> , u=u_tau, u'=u_{tau+pi/2}; x=h e_t+h' e_t'
        h,hp=s.h(t),s.hp(t); c,sn=np.cos(t-tau),np.sin(t-tau); return h*c-hp*sn, h*sn+hp*c
    def Pi(s,a,b,tau):           # antiderivative in b of pi(a u+b u') = Im((a+ib)^3 e^{3 i tau})
        # (a+ib)^4/(4i) derivative in b is (a+ib)^3
        return ((a+1j*b)**4/(4j)*np.exp(3j*tau)).imag
    def moments(s,tau,t,npan=36): # Xi=int_L pi (t-a)_+^2, Xi_t=2 int pi (t-a)_+, Xi_tt=2 int_{a<t} pi ; arc of normals where a<t
        f=lambda th: s.pt(th,tau)[0]-t
        # a(theta) decreasing from theta=tau to tau+pi, increasing after
        th1=brentq(f,tau,tau+np.pi,xtol=1e-14); th2=brentq(f,tau+np.pi,tau+2*np.pi,xtol=1e-14)
        ed=np.linspace(th1,th2,npan+1); mid=(ed[1:]+ed[:-1])/2; hw=(ed[1:]-ed[:-1])/2
        th=(mid[:,None]+hw[:,None]*G).ravel(); w=(hw[:,None]*WG).ravel()
        a,b=s.pt(th,tau); da=-s.r0(th)*np.sin(th-tau)      # dx/dtheta = r0 e', <e'_theta,u> = -sin(theta-tau)
        P=s.Pi(a,b,tau)*da*w                                # orientation: region a<t, int da [Pi(b+)-Pi(b-)] = -oint
        z=t-a; return -(P*z*z).sum(), -2*(P*z).sum(), -2*P.sum()
def analyse(a,Ns=24,verbose=False):
    B=Body(a)
    # normalization: ball
    B0=Body(np.array([1.0,0,0,0])); 
    tau=np.pi/9; k0=B0.moments(tau,0.0)[0]/np.sin(3*tau)      # Xi/pi(u) for the ball -> corresponds to A=1 (kappa_7)
    xs,wx=np.polynomial.legendre.leggauss(2*Ns); xs,wx=xs[Ns:],wx[Ns:]
    ss=np.sin(np.pi/2*(xs)) if False else xs
    M=[];A=[];T=[]
    for s in ss:
        tau=np.arccos(s)/3; f=lambda t: B.moments(tau,t)[1]
        t=0.0
        for _ in range(30):
            x0,x1,x2=B.moments(tau,t); dt=-x1/x2; t+=np.clip(dt,-.1,.1)
            if abs(dt)<1e-13: break
        M.append(B.moments(tau,t)[0]/np.sin(3*tau)/k0); A.append(B.moments(tau,0.0)[0]/np.sin(3*tau)/k0); T.append(t)
    M,A,T=map(np.array,(M,A,T))
    # at s=0: tau=pi/6: N''(0)=A_ts^2/|A_tt| via finite differences of Xi_t in tau
    e=1e-4; tau=np.pi/6
    At=lambda ta: B.moments(ta,0.0)[1]/np.sin(3*ta)/k0
    Ats=(At(tau+e)-At(tau-e))/(2*e)/(-3.0); Att=B.moments(tau,0.0)[2]/k0; A0=B.moments(tau,0.0)[0]/k0
    N2=Ats**2/abs(Att)
    wt=wx*np.sqrt(1-ss**2); wt/=wt.sum()
    mean=(wt*(1-M)).sum()
    return ss,M,A,T,N2,mean,A0
if __name__=='__main__':
    for A in (0.05,0.2,0.4,0.6,0.8,0.9,0.97):
        S=1+A*X; a,res,r0,p=solveH(S)
        ss,M,Ak,T,N2,mean,A0=analyse(a)
        print('omega=%.2f F: res %.1e min r0 %.3f min p %.3f | 1-M: mean %.5f min %.5f max %.5f (s=0: %.5f) | N\'\'(0) %.5f ratio %.4f'%(A,res,r0,p,mean,(1-M).min(),(1-M).max(),1-A0,N2,N2/mean))
