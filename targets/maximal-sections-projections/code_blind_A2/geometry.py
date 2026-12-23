# Curated by Paata Ivanisvili
# Tests (evidence only) of the formulas used in the reconstruction. Own program.
# K = K(eps,g): b = -(d-1) eps int_0^xi eta g'(|eta|) d eta (odd), p=(1+b)^{1/(d-1)}, h = 1+eps g(0) xi - xi int_0^xi (p-1)/eta^2, meridian X = xi h+(1-xi^2)h', r = sqrt(1-xi^2) p.
import numpy as np
from scipy.special import gamma, roots_jacobi
from scipy.optimize import brentq, minimize_scalar
NQ=80; n=20001; x=np.linspace(-1,1,n); dx=x[1]-x[0]; mid=n//2
def cum(f):                                                         # int_0^x f, Simpson-like (cumulative with parabolic correction)
    F=np.zeros(n); d=np.gradient(f,dx,edge_order=2); inc=(f[1:]+f[:-1])/2*dx-(d[1:]-d[:-1])*dx*dx/12; F[1:]=np.cumsum(inc); return F-F[mid]
bump=lambda t: np.where(t>0,np.exp(-1/np.maximum(t,1e-12)),0.)
def step(t): return bump(t)/(bump(t)+bump(1-t))
def g0(s): return step((np.abs(s)-.1)/.8)*(1+.5*np.abs(s))          # constant near 0
def f0(s): return step((np.abs(s)-.35)/.3)*np.cos(5*np.abs(s))       # vanishes for |s|<=.35
class Body:
    def __init__(s,d,eps,g):
        G=g(x); dG=np.gradient(G,dx,edge_order=2); s.d=d; b=-(d-1)*eps*cum(x*dG); s.p=(1+b)**(1/(d-1)); q=np.where(np.abs(x)>.02,(s.p-1)/np.where(np.abs(x)>.02,x,1)**2,0.)
        I=cum(q); s.h=1+eps*G[mid]*x-x*I; s.dh=eps*G[mid]-I-np.where(np.abs(x)>.02,(s.p-1)/np.where(np.abs(x)>.02,x,1),0.)
        s.X=x*s.h+(1-x*x)*s.dh; s.r=np.sqrt(1-x*x)*s.p; s.b=b; s.rho=np.gradient(s.X,dx,edge_order=2); s.eps=eps
    def ends(s,S,tau):
        C=np.sqrt(1-S*S); e1=C*s.X-S*s.r-tau; e2=C*s.X+S*s.r-tau
        rt=lambda e,lo,hi: brentq(lambda t: np.interp(t,x,e),lo,hi)
        return rt(e1,0.,.999),rt(e2,-.999,0.)
    def A(s,S,tau,w=None):                                          # section volume; with w: int N^{(d-4)/2} p rho w dxi * |S^{d-3}| S^{3-d} (the variation formula)
        d=s.d; C=np.sqrt(1-S*S); zp,zm=s.ends(S,tau); a=(d-2)/2 if w is None else (d-4)/2; t,W=roots_jacobi(NQ,a,a); y=(zp+zm)/2+(zp-zm)/2*t
        N=S*S*np.interp(y,x,s.r)**2-(tau-C*np.interp(y,x,s.X))**2; J=(zp-zm)/2; base=N/((zp-y)*(y-zm))
        val=(W*J**(2*a+1)*base**a*np.interp(y,x,s.rho)*(1 if w is None else np.interp(y,x,s.p)*np.interp(y,x,w))).sum()
        return val*(np.pi**((d-2)/2)/gamma(d/2)*S**(1-d) if w is None else 2*np.pi**((d-2)/2)/gamma((d-2)/2)*S**(3-d))
    def M(s,S):
        o=minimize_scalar(lambda t: -s.A(S,s.eps*t),bounds=(-3,3),method="bounded",options=dict(xatol=1e-11)); return -o.fun,s.eps*o.x
if __name__=="__main__":
    for d in (3,4,5,6):
        t,W=roots_jacobi(400,(d-4)/2,(d-4)/2); W=W/W.sum(); E=lambda g,S: (W*g(S*t)).sum(); sph=2*np.pi**((d-1)/2)/gamma((d-1)/2); kap=np.pi**((d-1)/2)/gamma((d+1)/2)
        for S in (.6,.85):
            for eps in (.04,.02):
                K=Body(d,eps,g0); M,tau=K.M(S); zp,zm=K.ends(S,tau); C2=1-S*S; V=E(lambda s:g0(s)**2,S)-E(g0,S)**2
                lam=1e-3; K2=Body(d,eps,lambda s: g0(s)+lam*f0(s)); K1=Body(d,eps,lambda s: g0(s)-lam*f0(s)); dM=(K2.M(S)[0]-K1.M(S)[0])/(2*lam); dh=(K2.h-K1.h)/(2*lam); lin=K.A(S,tau,dh)
                print("d=%d S=%.2f eps=%.2f: (kappa-M)/(eps^2 |S^{d-2}| C^2 Var/2) = %.4f; (xi_+ - xi_-)/(2 eps C^2 (E g - g)) = %.4f; dM: %.6e, variation formula %.6e; oddness of p^(d-1)-1: %.1e"%(d,S,eps,(kap-M)/(eps**2*sph*C2*V/2),(zp+zm)/(2*eps*C2*(E(g0,S)-g0(S))),dM,lin,np.abs((K.p**(d-1)-1)+(K.p**(d-1)-1)[::-1]).max()))
