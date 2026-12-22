# Curated by Paata Ivanisvili
# Evidence only; no proof in the paper uses this program.
# Theorem 7(b) for x=0, d=3 and rho(y)=f(|y|)Y_l(y/|y|), f(r)=r^l exp(-r^2):
# columns s, kappa, l, left side (quadrature of the definition of Q_0), right side (multiplier formula).
import numpy as np
from scipy.special import loggamma, eval_legendre
from scipy.integrate import quad
import sys
def run(s,kap,l,d=3):
    sp=s+kap; sig=s+kap/2
    f=lambda r: r**l*np.exp(-r*r)          # rho = f(r) Y_l, int Y_l^2=1
    e=1-sp
    # A_l(r,t)=2pi int_{-1}^1 (r^2+t^2-2rtc)^{e/2} P_l(c) dc
    # substitution c=1-2u^4 clusters nodes near c=1
    ug,wg=np.polynomial.legendre.leggauss(400)
    u=(ug+1)/2; wu=wg/2
    c=1-2*u**4; dc=8*u**3*wu
    P=eval_legendre(l,c)
    def A(r,t): return 2*np.pi*np.sum(((r-t)**2+2*r*t*(1-c))**(e/2)*P*dc)
    def pot(r):
        g=lambda t: f(t)*t*t*A(r,t)
        a=quad(g,0,r,limit=200,epsabs=1e-11)[0]+quad(g,r,2*r+1,limit=200,epsabs=1e-11)[0]+quad(g,2*r+1,9,limit=200,epsabs=1e-11)[0] if 2*r+1<9 else quad(g,0,r,limit=200)[0]+quad(g,r,9,limit=200)[0]
        return a/e
    # radial grid in t=log r, p(r)-p(0)
    p0=0.0
    if l==0: p0=4*np.pi*quad(lambda t: t*t*t**e*f(t),0,9)[0]/e
    a=1-kap/2
    T=np.linspace(-9,1.8,1081); h=T[1]-T[0]
    pr=np.array([pot(np.exp(x)) for x in T])-p0
    dp=np.gradient(pr,h,edge_order=2)   # r p'(r)
    integrand=(dp-a*pr)*np.exp(-(s+1)*T)*f(np.exp(T))*np.exp(3*T)
    lhs=np.sum((integrand[1:]+integrand[:-1])/2)*h
    # right side
    def k(xi):
        return np.exp(loggamma((l+sig+1j*xi)/2)+loggamma((l-1+kap/2-1j*xi)/2)-loggamma((l+d-sig-1j*xi)/2)-loggamma((l+d+1-kap/2+1j*xi)/2))
    from scipy.special import gamma
    con=np.pi**(d/2-1)*gamma((d+1-sp)/2)/(2*(sp-1)*gamma((sp-1)/2))
    def beta(xi): return con*xi*k(xi).imag
    # int |y|^{-sig-i xi} Y_l rho dy = int r^{2-sig-i xi} f(r) dr = Gamma((3+l-sig-i xi)/2)/2
    def m2(xi): return abs(np.exp(loggamma((3+l-sig-1j*xi)/2))/2)**2
    rhs=2*quad(lambda xi: beta(xi)*m2(xi),1e-12,40,limit=400)[0]
    return lhs,rhs
for s,kap,l in [(1.3,0.5,0),(1.3,0.5,1),(1.3,0.5,2),(1.6,0.7,0),(1.6,0.7,3)]:
    print(s,kap,l,*run(s,kap,l)); sys.stdout.flush()
