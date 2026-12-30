# Curated by Paata Ivanisvili
# Own checks for paper/reflectionless-growth-small-order.
# (1) Lemma 3.6 for radial rho in R^3: Q_0(rho) by direct quadrature of (3.4) against (1/2pi) int m_0 |gamma_00^|^2
# (2) Lemma 3.7: 0<A<pi, (3.14), (3.16) and m_0(xi) >= c1 min(xi^2,|xi|^-d) at the end points s->1, s=3 and for s=2
import numpy as np, mpmath as mp
from scipy import integrate,special as sp
mp.mp.dps=25
def N(l,y,s,d,th):
    a=(s+1)/2;p=(l-1-th)/2;q=(l+d-s+th)/2
    return mp.gamma(p+a+1j*y)*mp.gamma(p-1j*y)/(mp.gamma(q+a+1j*y)*mp.gamma(q-1j*y))
def C0(s,d,th):
    s1=s-2*th; return mp.pi**(mp.mpf(d)/2)*mp.gamma((d+1-s1)/2)/((s1-1)*mp.gamma((s1-1)/2))
def test1(s,th,d=3):
    s1=s-2*th
    f=lambda t: np.exp(-1/np.maximum(1e-300,(t-.3)*(2-t)))*(1+.7*np.sin(5*t))*((t>.3)&(t<2))
    # w(r)=int E(x-y)rho(y)dy, E=-|v|^{1-s1}/(s1-1); mean of |x-tw|^{-b}, b=s1-1, over the sphere in R^3
    b=s1-1; X,Wt=np.polynomial.legendre.leggauss(400); T=.3+1.7*(X+1)/2; Wt=Wt*.85
    def mean(r,t): 
        r=np.asarray(r,float)[...,None]
        return np.where(r>1e-9,((r+t)**(2-b)-np.abs(r-t)**(2-b))/(2*np.maximum(r,1e-12)*t*(2-b)),t**(-b))
    w=lambda r: -4*np.pi/(s1-1)*np.sum(mean(r,T)*f(T)*T**2*Wt,axis=-1)
    def dmean(r,t):
        r=np.asarray(r,float)[...,None]
        return (((r+t)**(1-b)-np.sign(r-t)*np.abs(r-t)**(1-b))/(2*r*t)-((r+t)**(2-b)-np.abs(r-t)**(2-b))/(2*r*r*t*(2-b)))
    # singular quadrature: use fine composite rule in t for each r
    r=T; n=len(r)
    def wdw(r0):
        g=lambda t: float(mean(np.array([r0]),np.array([t]))[0,0])*f(np.array([t]))[0]*t*t
        h=lambda t: float(dmean(np.array([r0]),np.array([t]))[0,0])*f(np.array([t]))[0]*t*t
        a=integrate.quad(g,.3,r0,limit=200)[0]+integrate.quad(g,r0,2,limit=200)[0]
        e=integrate.quad(h,.3,r0,limit=200)[0]+integrate.quad(h,r0,2,limit=200)[0]
        return -4*np.pi/(s1-1)*a,-4*np.pi/(s1-1)*e
    w0=-4*np.pi/(s1-1)*integrate.quad(lambda t:t**(-b)*f(np.array([t]))[0]*t*t,.3,2)[0]
    X2,W2=np.polynomial.legendre.leggauss(60); R=.3+1.7*(X2+1)/2; W2=W2*.85
    Q=0
    for r0,wt in zip(R,W2):
        a,e=wdw(r0); Q+=wt*4*np.pi*r0**2*(r0*e-(1+th)*(a-w0))*f(np.array([r0]))[0]*r0**(-s-1)
    # Fourier side
    u=np.linspace(np.log(.3),np.log(2),4001); g=np.sqrt(4*np.pi)*f(np.exp(u))*np.exp((d-s+th)*u)
    xi=np.linspace(1e-6,120,6001); G=np.array([np.abs(np.trapezoid(g*np.exp(-1j*x*u),u))**2 for x in xi])
    m=np.array([float(C0(s,d,th)*x*mp.im(N(0,x/2,s,d,th))) for x in xi])
    return Q,2*np.trapezoid(m*G,xi)/(2*np.pi)
for s,th in ((2.0,.02),(2.0,.1),(1.3,.05),(2.8,.05)):
    q,f=test1(s,th); print('d=3 s=%.1f theta=%.2f: Q_0 direct %.8f, multiplier side %.8f'%(s,th,q,f),flush=True)
