# Curated by Paata Ivanisvili
# Audit of N082 (constructor A), Section 6.1: order of the compositions and the formula for log phi.
# N steps with arbitrary fields V_k (tangential on the circle, V_k(0)=0) and arbitrary factors psi_k:
# G_{k+1} = exp(int psi_k(g_t)dt) * G_k o g_k.  Check F = phi*(G_N o h), h = X_1, log phi = - sum int psi_k(X_t) dt.
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(3)
N=5; tau=1/N
coef=rng.normal(size=(N,6))+1j*rng.normal(size=(N,6))
def V(k,z):
    # V = i z * real + holomorphic tangential part  -conj(a)... : fields i z r(z) with r real, and a z - conj(a) z^3, all vanish at 0
    r=np.real(coef[k,0]*z+coef[k,1]*z**2*np.conj(z)+coef[k,2])
    bump=(1-abs(z)**2)*(coef[k,3]*z+coef[k,4]*np.conj(z))
    a=coef[k,5]
    return 0.25*(1j*z*r+bump+(a*z-np.conj(a)*z**3)*0+ (a*z**2-np.conj(a)*1*z**2*abs(z)**2/ max(abs(z)**2,1e-300)*0))
def psi(k,z): return np.real(np.conj(coef[k,1])*z+coef[k,4]*z*z)+0.3*np.sin(3*abs(z))
def flow(k,z,t,sign=1):
    if t==0: return z,0.0
    def rhs(tt,y):
        w=y[0]+1j*y[1]; v=sign*V(k,w); return [v.real,v.imag,psi(k,w)]
    s=solve_ivp(rhs,(0,t),[z.real,z.imag,0.0],rtol=1e-11,atol=1e-13)
    return s.y[0,-1]+1j*s.y[1,-1],s.y[2,-1]
F=lambda z: np.exp(np.real(z))*np.cos(3*np.imag(z))+0.2*np.real(z**4)
def Gk(k,z):
    if k==0: return F(z)
    w,a=flow(k-1,z,tau)       # g_{k-1}(z), int_0^tau psi_{k-1}(g_t z)dt
    return np.exp(a)*Gk(k-1,w)
err=0
for _ in range(20):
    z=np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
    X=z; I=0.0
    for k in range(N):
        X,a=flow(k,X,tau,sign=-1); I+=a
    phi=np.exp(-I)
    err=max(err,abs(F(z)-phi*Gk(N,X)))
print('max |F - phi*(G_N o h)| =',err)
