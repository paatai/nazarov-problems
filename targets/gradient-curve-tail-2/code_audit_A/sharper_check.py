# Curated by Paata Ivanisvili
# Hostile audit B of N064: numerical tests of Lemmas 1-4 of the sharper proof (evidence only).
#  (a) H = |f|^4 J/2, J = det(grad U, grad |grad U|^2), against finite differences; H(0) = sqrt2 Im(z1^2 conj(z0) conj(z2))
#  (b) Lemma 4: P{|H(0)| <= t} <= 4 t^{1/4}
#  (c) Lemma 3: length of {H=0} in D(0,2s) against 10 s (log(M*/|H(c1)|)+log(M*/|H(c2)|)), s = 1/80
#  (d) Lemma 2: longest arc of a gradient curve in D(0,2s) against H^1(Sigma)+4 pi s
#  (e) Lemma 1: sup over D(0,2s) of a polynomial of degree n that is small on a segment of length s: factor 16^n
import numpy as np, math
from contourpy import contour_generator
rng=np.random.default_rng(5); K=60
fac=np.array([math.sqrt(math.factorial(k)) for k in range(K+1)])
def draw(): return (rng.normal(size=K+1)+1j*rng.normal(size=K+1))/np.sqrt(2)
def ders(z,c):
    a=c/fac; P=np.polynomial.polynomial
    return P.polyval(z,a),P.polyval(z,P.polyder(a)),P.polyval(z,P.polyder(a,2))
def H(z,c):
    f,f1,f2=ders(z,c); return np.imag((f1-np.conj(z)*f)**2*np.conj(f2*f-f1**2))
def U(z,c): return np.log(np.abs(ders(z,c)[0]))-0.5*np.abs(z)**2
def gradU(z,c):
    f,f1,_=ders(z,c); return np.conj(f1/f)-z
# (a)
err=0
for _ in range(200):
    c=draw(); z=complex(rng.normal(),rng.normal())*0.7; h=1e-4
    q=lambda w: abs(gradU(w,c))**2
    gx=(q(z+h)-q(z-h))/(2*h); gy=(q(z+1j*h)-q(z-1j*h))/(2*h); g=gradU(z,c)
    J=g.real*gy-g.imag*gx; e=abs(H(z,c)-0.5*abs(ders(z,c)[0])**4*J)/(1e-9+abs(H(z,c))); err=max(err,e if abs(H(z,c))>1e-3 else 0)
c=draw(); print("(a) max relative error of H=|f|^4 J/2: %.1e;"%err,"H(0)=%.6f, formula %.6f"%(H(0j,c),math.sqrt(2)*(c[1]**2*np.conj(c[0])*np.conj(c[2])).imag))
# (b)
n=4_000_000; z=(rng.normal(size=(3,n))+1j*rng.normal(size=(3,n)))/np.sqrt(2)
h0=np.abs(math.sqrt(2)*np.imag(z[1]**2*np.conj(z[0])*np.conj(z[2])))
print("(b)", "; ".join(f"t={t:.0e}: P={np.mean(h0<=t):.4f} <= {4*t**0.25:.4f}" for t in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6)))
# (c),(d)
s=1/80; worst=0; worst2=0; rows=[]
circ=np.exp(2j*np.pi*np.arange(720)/720)
for it in range(40):
    c=draw(); m=401; x=np.linspace(-2.02*s,2.02*s,m); X,Y=np.meshgrid(x,x); Z=X+1j*Y
    h=H(Z,c); L=0.0
    for a in contour_generator(x,x,h).lines(0.0):
        mid=(a[1:]+a[:-1])/2; seg=np.hypot(*(a[1:]-a[:-1]).T); L+=seg[np.hypot(mid[:,0],mid[:,1])<=2*s].sum()
    M=[np.abs(v).max() for v in ders(circ,c)]          # maximum on the unit circle
    Ms=(M[1]+M[0])**2*(M[2]*M[0]+M[1]**2)
    bd=10*s*(math.log(Ms/abs(H(20*s+0j,c)))+math.log(Ms/abs(H(20j*s,c))))
    # longest arc
    best=0
    for z0 in 2*s*np.concatenate([0.98*circ[::60],0.5*circ[::90],[0.0]]):
        tot=0
        for sg in (1,-1):
            zz=z0; hh=s/50
            for _ in range(4000):
                g=gradU(zz,c); k=sg*g/abs(g); g2=gradU(zz+0.5*hh*k,c); zn=zz+hh*sg*g2/abs(g2)
                if abs(zn)>2*s or sg*(U(zn,c)-U(zz,c))<=0: break
                zz=zn; tot+=hh
        best=max(best,tot)
    worst=max(worst,L/bd); worst2=max(worst2,best/(L+4*math.pi*s))
print("(c) 40 samples, s=1/80: max of H^1(Sigma)/bound = %.3f"%worst); print("(d) max of longest arc/(H^1(Sigma)+4 pi s) = %.3f"%worst2)
# (e)
r=0
for n in (3,6,10,15):
    # Chebyshev polynomial of a segment of length s through a point of the disc, extreme position: from 2s*(1/2) to the boundary
    a,b=1.0,2.0   # segment [s,2s] in units of s; maximum over |z|<=2 (units of s) is at z=-2
    t=abs((2*(-2)-a-b)/(b-a)); T=np.cosh(n*np.arccosh(t)); r=max(r,T**(1/n))
print("(e) extremal growth per degree for a segment of length s in D(0,2s): %.2f <= 16"%r)
