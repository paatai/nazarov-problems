# Curated by Paata Ivanisvili
# Evidence only (N105). Uniform measure on the unit disc; explicit quadratic-cost optimal (Brenier) plan:
# eta=1/N, sigma=1+eta, W(m)=conj(2 eta A m^(N-1)); for |y|<=1 let m=m(y) solve m=y/sigma+W(m)/2; S(y)=y/sigma+W(m) (gradient of a convex function,
# constant Jacobian sigma^-2); C=S(closed disc), T=S^{-1}. Boundary rays Phi(th,lam)=e^{i th}-(1-lam)v(th), v=e^{i th}-S(e^{i th}).
# beta=delta+eps*a(th)*(2 lam-1), a=(1+cos N th)/2.
import numpy as np, sys
delta=float(sys.argv[1]); A=float(sys.argv[2]); N=int(sys.argv[3]); eta=1.0/N; sg=1+eta; eps=0.5*min(delta,1-delta)
W=lambda m: np.conj(2*eta*A*m**(N-1))
def mid(y):
    m=y/sg
    for _ in range(16): m=y/sg+0.5*W(m)
    return m
S=lambda y: y/sg+W(mid(y))
# Jacobian test of S and symmetry
rng=np.random.default_rng(0); y=np.sqrt(rng.uniform(0.9,1,5))*np.exp(2j*np.pi*rng.uniform(size=5)); d=1e-6
Sx=(S(y+d)-S(y-d))/(2*d); Sy=(S(y+1j*d)-S(y-1j*d))/(2*d)
print("Jacobian*sigma^2",(Sx.real*Sy.imag-Sx.imag*Sy.real)*sg**2," asym",np.abs(Sx.imag-Sy.real).max()," min eig>0:",(Sx.real>0).all())
v=lambda th: np.exp(1j*th)-S(np.exp(1j*th))
def dv(th,dd=1e-6/N): return (v(th+dd)-v(th-dd))/(2*dd)
a=lambda th: 0.5*(1+np.cos(N*th))
th=2*np.pi*(np.arange(200*N)+0.5)/(200*N); vv=v(th); dvv=dv(th); ne=np.exp(-1j*th)*vv; nu=ne.real
dl=(np.conj(vv)*dvv).imag; r1=nu; r0=nu-dl
s=sg**-2
gain=eps/6*np.mean(a(th)*(r1-r0))*2*np.pi/np.pi
area=np.mean((r0+r1)/2)*2
print("1-s",1-s,"area U/pi",area,"min r0/eta",(r0/eta).min(),"gain/(1-s)",gain/(1-s),"room/(1-s)",delta*(1-delta)*(1-np.sqrt(s))**2/(1-s))
def raycoord(p):
    t=np.angle(p); lam=np.zeros_like(t); lam=1-(1-np.abs(p))/np.maximum(v(t).real*np.cos(t)+v(t).imag*np.sin(t),1e-9)
    for _ in range(8):
        vt=v(t); F=np.exp(1j*t)-(1-lam)*vt-p; J1=1j*np.exp(1j*t)-(1-lam)*dv(t); J2=vt
        det=(np.conj(J1)*J2).imag; dt=(np.conj(F)*J2).imag/det; dlam=(np.conj(J1)*F).imag/det
        t=t-dt; lam=lam-dlam
    return t,lam
M=80; nt=400; worst=-9
for off in [0,1e-3,1e-2,0.05,0.2,0.5,0.9]:
    y=(1-off*eta)*np.exp(1j*rng.uniform(0,2*np.pi,M)); x=S(y); V=y-x; t=(np.arange(nt)+0.5)/nt
    P=x[:,None]+t[None]*V[:,None]; tt,lam=raycoord(P.ravel()); b=np.where(lam>0,delta+eps*a(tt)*(2*lam-1),0).reshape(P.shape)
    F=np.cumsum(b,axis=1)/nt; tp=(np.arange(nt)+1)/nt; e=(F-delta*tp[None]).max(); worst=max(worst,e); print("  off",off,"max(F-delta t')",e)
print("worst",worst)
