# Curated by Paata Ivanisvili
# Evidence only (N105). Uniform measure on (0,1)^2, core C={x2>=h(x1)}, h=eta*(1-cos(pi x)/2+A sin(2 pi N x)), eta=1/N.
# Density beta = delta+eps*a(xi)*(2 lam-1) in the ray coordinates (xi,lam) of the Knothe boundary rays, a=(1-cos 2 pi N xi)/2.
# Check: (1) for all x in C and all t'<=1: int_0^{t'} beta(gamma_x(t))dt <= delta t' along the Knothe segment gamma_x from x to T(x);
#        (2) int_U beta - delta*eta > 0 of first order in eta.
import numpy as np, sys
delta=float(sys.argv[1]); A=float(sys.argv[2]); N=int(sys.argv[3]); eta=1.0/N; eps=0.5*min(delta,1-delta)
h=lambda x: eta*(1-0.5*np.cos(np.pi*x)+A*np.sin(2*np.pi*N*x))
hp=lambda x: eta*(0.5*np.pi*np.sin(np.pi*x)+2*np.pi*N*A*np.cos(2*np.pi*N*x))
D=lambda x: eta/(1-eta)*(np.sin(np.pi*x)/(2*np.pi)-A*eta/(2*np.pi)*(1-np.cos(2*np.pi*N*x)))
Dp=lambda x: (eta-h(x))/(1-eta)
a=lambda x: 0.5*(1-np.cos(2*np.pi*N*x))
def raycoord(y1,y2):
    # solve xi+lam*D(xi)=y1, (1-lam)h(xi)=y2 by Newton
    xi=y1.copy(); lam=1-y2/h(y1)
    for _ in range(60):
        F1=xi+lam*D(xi)-y1; F2=(1-lam)*h(xi)-y2
        a11=1+lam*Dp(xi); a12=D(xi); a21=(1-lam)*hp(xi); a22=-h(xi)
        det=a11*a22-a12*a21
        dxi=(F1*a22-a12*F2)/det; dl=(a11*F2-a21*F1)/det
        xi=xi-dxi; lam=lam-dl
        if np.max(np.abs(dxi))<1e-15 and np.max(np.abs(dl))<1e-13: break
    return xi,lam
# (2)
q=np.linspace(0,1,400001); r0=h(q)+D(q)*hp(q); r1=(1+Dp(q))*h(q)
gain=eps/6*np.trapezoid(a(q)*(r1-r0),q)
print("delta",delta,"A",A,"N",N,"min r0/eta",(r0/eta).min(),"  gain/eta",gain/eta," predicted eps*A/(12 pi)",eps*A/(12*np.pi)," kappa=1/2 room/eta",delta*(1-delta)*(1-np.sqrt(1-eta))**2/eta)
# (1)
rng=np.random.default_rng(0); worst=-9; M=240; nt=800
x1=np.concatenate([rng.uniform(0.2,0.8,M),rng.uniform(0,1,M//3)])
for off in [0,1e-6,1e-4,1e-3,1e-2,0.03,0.1,0.3,0.6,0.9]:
    o=off*h(x1); x2=h(x1)+o; v=h(x1)*(1-x2)/(1-h(x1)); d=D(x1)
    t=(np.arange(nt)+0.5)/nt
    Y1=x1[:,None]+t[None]*d[:,None]; Y2=x2[:,None]-t[None]*v[:,None]
    inU=Y2<h(Y1)*(1-1e-14); b=np.zeros_like(Y1)
    xi,lam=raycoord(Y1[inU],Y2[inU]); b[inU]=delta+eps*a(xi)*(2*lam-1)
    F=np.cumsum(b,axis=1)/nt; tp=(np.arange(nt)+1)/nt
    e=(F-delta*tp[None]).max(); worst=max(worst,e)
    print("   offset",off,"max(F-delta t') =",e)
print("worst",worst)
