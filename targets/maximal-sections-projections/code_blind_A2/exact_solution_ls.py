# Curated by Paata Ivanisvili
# End-to-end test of Claim 1 (evidence only): Gauss-Newton for kappa-M_K(S) = |S^{d-2}| eps^2/2 on [S0,S1] among bodies of revolution with exactly constant P_K; unknown g = g0+spline.
import numpy as np, sys, time
from scipy.interpolate import CubicSpline, BSpline
from scipy.special import gamma, roots_jacobi
from scipy.optimize import brentq
bump=lambda t: np.where(t>0,np.exp(-1/np.maximum(t,1e-12)),0.); step=lambda t: bump(t)/(bump(t)+bump(1-t))
x=np.linspace(0,1,2401); S0,S1=.4,.8
class Body:                                                          # everything by cubic splines on [0,1]; upper half (+) and lower half (-)
    def __init__(s,d,eps,g):
        s.d,s.eps=d,eps; dg=CubicSpline(x,g).derivative(); I=CubicSpline(x,x*dg(x)).antiderivative()(x); b=-(d-1)*eps*I; s.half=[]
        for sg in (1,-1):
            p=(1+sg*b)**(1/(d-1)); q=np.zeros_like(x); k=x>.02; q[k]=(p[k]-1)/x[k]**2; J=CubicSpline(x,q).antiderivative()(x); h=1+sg*eps*g[0]*x-x*J; dh=eps*g[0]*sg-J; dh[k]-=(p[k]-1)/x[k]      # derivative with respect to |xi|
            X=x*h+(1-x*x)*dh; r2=(1-x*x)*p*p; XS=CubicSpline(x,X); s.half.append((XS,CubicSpline(x,p),XS.derivative()))    # X(+-x) = +- XS
    def A(s,S,tau):
        d=s.d; C=np.sqrt(1-S*S); al=(d-2)/2; tot=0; t,W=roots(al)
        for (XS,PS,R),sg in zip(s.half,(1,-1)):
            E=lambda y: C*XS(y)-S*np.sqrt(1-y*y)*PS(y)-sg*tau; z=S
            for _ in range(6): z-=E(z)/((E(z+1e-5)-E(z-1e-5))/2e-5)
            y=z*(1+t)/2; N=S*S*(1-y*y)*PS(y)**2-(sg*tau-C*XS(y))**2; tot+=(W*(z/2)*(N/(1-t))**al*R(y)).sum()
        return np.pi**al/gamma(al+1)*S**(1-d)*tot
    def M(s,S,T=1.3):
        for hh in (.3,.1,.03):
            a,b,c=(s.A(S,s.eps*(T+q)) for q in (-hh,0,hh)); T,v=T+hh*(a-c)/(2*(a-2*b+c)),b-(a-c)**2/(8*(a-2*b+c))
        return v
_c={}
def roots(al):
    if al not in _c: _c[al]=roots_jacobi(120,al,0)
    return _c[al]
def start():                                                         # Var g(St) = 1/(1-S^2) on [S0,S1] for d=4 (explicit), used as a rough start for d=3
    s=np.linspace(1e-4,.97,6001); W=(1+s**2)/(1-s**2)**2; cut=step((s-.03)/.3); bp=np.exp(-((s-.22)/.07)**2)*step((s-.03)/.1); idx=np.searchsorted(s,S0); f=lambda c: W*(cut+c*bp)**2
    c=brentq(lambda c: np.trapezoid(f(c)[:idx+1],s[:idx+1])-s[idx]/(1-s[idx]**2),0,9); ph=np.sqrt(f(c)); m=np.concatenate([[0],np.cumsum((ph[1:]/s[1:]+ph[:-1]/s[:-1])/2*np.diff(s))]); g=m+ph
    dg=np.gradient(g,s)*(1-step((s-.83)/.12)); g=np.concatenate([[0],np.cumsum((dg[1:]+dg[:-1])/2*np.diff(s))]); return CubicSpline(np.append(s,[.98,.99,1.]),np.append(g,[g[-1]]*3))(x)
kn=np.linspace(.12,.93,46); kn=np.concatenate([[.12]*3,kn,[.93]*3]); B=np.array([np.nan_to_num(BSpline.basis_element(kn[i:i+5],extrapolate=False)(x)) for i in range(4,len(kn)-8)])
Sg=np.linspace(S0,S1,64); St=np.linspace(S0+.0031,S1-.0031,37)
for d,eps,itmax in ((4,.02,6),(4,.05,6),(3,.02,9)):
    sph=2*np.pi**((d-1)/2)/gamma((d-1)/2); kap=np.pi**((d-1)/2)/gamma((d+1)/2); g0=start(); c=np.zeros(len(B)); n=len(c); D2=np.diff(np.eye(n),2,axis=0)
    res=lambda c,pts: (lambda K: np.array([2*(kap-K.M(S))/(sph*eps**2)-1 for S in pts]))(Body(d,eps,g0+c@B)); r=res(c,Sg); hist=[np.abs(r).max()]; t0=time.time()
    for it in range(itmax):
        J=np.array([(res(c+1e-3*e,Sg)-r)/1e-3 for e in np.eye(n)]).T; mu=min(1e-3,1e-2*hist[-1]); dc=np.linalg.lstsq(np.vstack([J,mu*np.eye(n),mu*D2]),np.concatenate([-r,np.zeros(2*n-2)]),rcond=None)[0]; lam=1.
        while True:
            r2=res(c+lam*dc,Sg)
            if np.abs(r2).max()<hist[-1] or lam<.05: break
            lam/=2
        c=c+lam*dc; r=r2; hist.append(np.abs(r).max())
        if hist[-1]<1e-8: break
    rt=res(c,St); print("d=%d eps=%.2f: max |2(kappa-M)/(|S^{d-2}|eps^2)-1| on [%.1f,%.1f]: %s; at 37 other points %.1e; max|g-g0|=%.3f; kappa-M=%.4e, spread of M there %.1e (%.0f s)"%(d,eps,S0,S1," ".join("%.1e"%h for h in hist),np.abs(rt).max(),np.abs(c@B).max(),sph*eps**2/2,np.ptp(rt)*sph*eps**2/2,time.time()-t0),flush=True)
