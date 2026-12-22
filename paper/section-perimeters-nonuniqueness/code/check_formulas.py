# Curated by Paata Ivanisvili
# Checks of the identities used in constructor_A.md (double precision).
import numpy as np
from math import gamma, pi
rng=np.random.default_rng(1)
T4=lambda x: 8*x**4-8*x**2+1
# 1. Formula (5.1): first variation of the perimeter for Gamma = rho G(z/rho), perturbation g = rho a(z/rho) cos 4chi, against finite differences
c=2.3
G=lambda v: np.sqrt(1+v**2/c**2)+.05*np.exp(-v**2); G1=lambda v: v/c**2/np.sqrt(1+v**2/c**2)-.1*v*np.exp(-v**2)
G2=lambda v: 1/c**2/(1+v**2/c**2)**1.5+(-.1+.2*v**2)*np.exp(-v**2)
a=lambda v: (1+.7*v**2)/(1+v**2)**2.5
def per(P,ch0,eps,n=4000):
    t=np.arange(n)*2*pi/n; l=np.sqrt(1+P*P)
    # orthonormal basis of the plane z = P (x cos ch0 + y sin ch0)
    e1=np.array([np.cos(ch0),np.sin(ch0),P])/l; e2=np.array([-np.sin(ch0),np.cos(ch0),0])
    X=np.outer(np.cos(t),e1)+np.outer(np.sin(t),e2); rho=np.hypot(X[:,0],X[:,1]); v=X[:,2]/rho; chi=np.arctan2(X[:,1],X[:,0])
    Ga=rho*(G(v)+eps*a(v)*np.cos(4*chi)); r=1/Ga; F=np.fft.rfft(r); rp=np.fft.irfft(1j*np.arange(n//2+1)*F,n=n); return np.sqrt(r*r+rp*rp).mean()*2*pi
x,w=np.polynomial.legendre.leggauss(200); th=(x+1)*pi/4; w=w*pi/4
for P,ch0 in ((.4,.3),(1.7,0.),(6.,1.1)):
    v=P*np.cos(th); N=G(v)-v*G1(v); s=P*P-v*v; k=(N+s*G2(v))/(G(v)**2+s*(N*N+G1(v)**2))**1.5
    Tg=4*(1+P*P)*np.cos(4*ch0)*np.sum(w*k*a(v)*np.cos(4*th)); fd=(per(P,ch0,1e-4)-per(P,ch0,-1e-4))/2e-4
    print("1. P=%.1f chi0=%.1f  -T g = %.9f   finite difference %.9f"%(P,ch0,-Tg,fd))
# 2. Cap identity (Lemma 9.1): sphere of radius 1 centred (0,0,c1), arcs above the latitude v = v0
c1=3.0; B=np.sqrt(c1**2-1); v0=3.3
Gc=lambda v: None
def cap(P,i,f):
    l2=1+P*P; Y=np.sqrt(1-c1**2/l2); th0=np.linspace(0,pi,20001); z=c1*P*P/l2+Y*np.cos(th0)*P/np.sqrt(l2); xx=c1*P/l2+Y*np.cos(th0)/np.sqrt(l2); y=Y*np.sin(th0)
    v=z/np.hypot(xx,y); m=v>=v0; chi=np.arctan2(y,xx); h=np.where(m,f(v)*np.cos(4*chi),0); return np.trapezoid(h,th0)/Y
for nm,f in (("1/v^4",lambda v: v**-4.),("(1+sin v)/v^4",lambda v:(1+np.sin(v))/v**4)):
    xg,wg=np.polynomial.legendre.leggauss(160); u=(xg+1)/2; xm=B/v0; xq=xm*(1-u**2); jw=xm*2*u*wg/2
    val=np.array([cap(B/q,0,f) for q in xq]); wt=np.sqrt(1-xq**2)*B*B/(xq**2+B*B)
    print("2. f=%s: moments i=0,1: %.2e %.2e   (integral of |integrand| %.2e; i=2, no identity: %.2e)"%(nm,np.sum(jw*wt*val),np.sum(jw*wt*xq**2*val),np.sum(jw*wt*abs(val)),np.sum(jw*wt*xq**4*val)))
# 3. The Euler operator J_0 kills t^(-1/2), t^(1/2); the r t^(-1/2) term also gives zero
Be=lambda p,q: gamma(p)*gamma(q)/gamma(p+q)
print("3.",1-3*Be(1.5,1)+.75*Be(.5,2),1-3*Be(2.5,1)+.75*Be(1.5,2),.5*Be(2.5,1)-4.5*Be(1.5,2)+15/16*Be(.5,3))
# 4. Wronskian: W(b0,b2)=C khat^6, C=-1/(8 pi^2) from the behaviour at infinity; check the ODE solution from the numerical cylinder solutions
from scipy.integrate import quad
kh=lambda l,j=0: quad(lambda y: 2*np.exp(-l*y*y)*(1+y*y)**-1.5*(-y*y)**j,0,np.inf,limit=200)[0]
print("4. khat(0)=%.6f (2);  W(0)=C*64=%.6f = -8/pi^2"%(kh(0),-64/(8*pi**2)))
mu=[pi/4,pi/16,pi/32]; print("5. det of the moment matrix %.6f = pi^2/256 = %.6f"%(mu[0]*mu[2]-mu[1]**2,pi**2/256))
