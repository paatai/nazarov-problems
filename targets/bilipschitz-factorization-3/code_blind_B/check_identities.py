# Curated by Paata Ivanisvili
# checks: identity (12.1); cancellation (11.1)-(11.2); spline of Section 13
import sympy as sp, numpy as np
# --- (12.1): pointwise form (1+|mu|^2) grad u.grad xi - 4Re(mu f_u xi_z) over (1-|mu|^2) = J * (grad U.grad X)(h)
rng=np.random.default_rng(1)
def g(n): return rng.normal(size=n)+1j*rng.normal(size=n)
hz=g(5); mu=0.6*np.exp(1j*rng.uniform(0,6.28,5))*rng.uniform(0,1,5); hzb=mu*hz
F1=g(5); G1=g(5)              # 2U_w, 2X_w at h
fu=F1*hz+np.conj(F1)*np.conj(hzb); gx=G1*hz+np.conj(G1)*np.conj(hzb)   # 2u_z, 2xi_z
J=abs(hz)**2-abs(hzb)**2
lhs=J*np.real(F1*np.conj(G1))
rhs=((1+abs(mu)**2)*np.real(fu*np.conj(gx))-4*np.real(mu*fu*gx/2))/(1-abs(mu)**2)
print("12.1 pointwise:",np.max(abs(lhs-rhs)))
# --- (11.1),(11.2) numerically with finite differences
al=0.4; M=3.0; sgn=1.0; Mk=M; A=1/(Mk*np.cos(al)); y1=0.3
gg=lambda z:0.35*np.exp(1j*z)+0.1j*np.exp(2j*z); dgg=lambda z:0.35j*np.exp(1j*z)-0.2*np.exp(2j*z)
b=lambda z:-1j*Mk*gg(z)
from math import exp
def Hf(s):
    if s<=1: return 0.0
    if s>=2: return 1.0
    f=lambda t: np.exp(-1/t) if t>0 else 0.0
    return f(s-1)/(f(s-1)+f(2-s))
from scipy.integrate import quad
def HH(eta): return quad(lambda s:Hf(s/y1),0,eta,limit=200)[0]
def pk(z): return np.real(np.exp(-1j*al-gg(z)))/np.cos(al)
def p(z): return pk(z)*Hf(z.imag/y1)
def th(z): return -A*HH(z.imag)
def Psi(z):
    f=lambda t: np.exp(b(z+1j*t))-1
    re=quad(lambda t:np.real(f(t)),0,60,limit=400)[0]; im=quad(lambda t:np.imag(f(t)),0,60,limit=400)[0]
    return z-1j*(re+1j*im)
e=1e-3
def dz(fun,z): return 0.5*((fun(z+e)-fun(z-e))/(2*e)-1j*(fun(z+1j*e)-fun(z-1j*e))/(2*e))
for z in [0.7+0.45j,2.1+0.5j,1.0+0.9j]:
    # derivative d/dz of functions of zeta: divide by e^{i al} Psi'
    dPsi=np.exp(b(z))
    D=lambda fun: (lambda w: dz(fun,w)/(np.exp(1j*al)*np.exp(b(w))))
    left=np.exp(gg(z)-b(z))*D(p)(z)-D(D(th))(z)
    Hp=(Hf((z.imag+1e-5)/y1)-Hf((z.imag-1e-5)/y1))/(2e-5)   # = H'(eta/y1)/y1
    fh=np.exp(1j*al+gg(z))
    right=np.exp(-2j*al)*dPsi**(-2)*(-(0.5j)*fh*pk(z)*Hp-0.25*A*Hp)
    print("11.2:",z,left,right, "|f p| vs cos/cos:",abs(fh*pk(z)),np.cos(al+gg(z).imag)/np.cos(al))
    print("   Psi' check",(Psi(z+1e-4)-Psi(z-1e-4))/2e-4,dPsi)
