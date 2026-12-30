# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): the operator V = calV(mu) of Lemma 1.1.
# mu(zeta) = c * b(|zeta-x|/r), radial bump: the Cauchy transform is explicit (enclosed mass/(pi (z-x))).
# The reflected term is computed from the formula with z^3 by quadrature (independent of the reflection identity).
import numpy as np
rng=np.random.default_rng(1)
def bump(t): return np.where(t<1,(1-np.minimum(t,1)**2)**3,0.0)
def mass(t):  # int_0^t (1-u^2)^3 2 pi u du
    t=np.minimum(t,1.0); return np.pi*(1-(1-t**2)**4)/4
class Src:
    def __init__(s,x,r,c):
        s.x,s.r,s.c=x,r,c
        # quadrature nodes in the disc D(x,r)
        n,m=200,256
        g,w=np.polynomial.legendre.leggauss(n); g=(g+1)/2; w=w/2
        th=2*np.pi*np.arange(m)/m
        R,TH=np.meshgrid(g,th,indexing='ij')
        s.z=x+r*R*np.exp(1j*TH); s.w=(w[:,None]*R*r*r*2*np.pi/m)
        s.mu=c*bump(R)
    def C(s,z):
        d=z-s.x; a=np.abs(d)
        with np.errstate(all='ignore'):
            v=s.c*s.r**2*mass(a/s.r)/(np.pi*d)
        return np.where(a<1e-14,0,v)
    def refl(s,z):
        return (z**3/np.pi)*np.sum(np.conj(s.mu)*s.w/(1-np.conj(s.z)*z))
    def V0(s,z): return s.C(z)-s.refl(z)
    def V(s,z):
        a=s.V0(0j); return s.V0(z)-a+np.conj(a)*z**2
worst=dict(tang=0,zero=0,dbar=0)
for k in range(12):
    r=rng.uniform(0.02,0.3); x=(1-r-rng.uniform(0.01,0.6-r/2))*np.exp(2j*np.pi*rng.random()); c=np.exp(2j*np.pi*rng.random())
    S=Src(x,r,c)
    for t in rng.random(40):
        z=np.exp(2j*np.pi*t); worst['tang']=max(worst['tang'],abs((np.conj(z)*S.V(z)).real))
    worst['zero']=max(worst['zero'],abs(S.V(0j)))
    h=1e-4
    for j in range(20):
        z=x+r*rng.uniform(0,1.5)*np.exp(2j*np.pi*rng.random())
        if abs(z)>0.99: continue
        dx=(S.V(z+h)-S.V(z-h))/(2*h); dy=(S.V(z+1j*h)-S.V(z-1j*h))/(2*h)
        zb=(dx+1j*dy)/2
        worst['dbar']=max(worst['dbar'],abs(zb-c*bump(abs(z-x)/r)))
print('max |Re(conj z V)| on circle, |V(0)|, |V_zbar-mu| :',worst)
# bound of d_z V with the weight s/(s+|z-x|): supports D(x,r), r=s, distance to the circle >= s/N, N=4
best=0
for k in range(60):
    s=10**rng.uniform(-3,-0.7); gap=s/4*10**rng.uniform(0,1.0)
    if s+gap>=1: continue
    x=(1-s-gap)*np.exp(2j*np.pi*rng.random()) if k%2 else rng.uniform(0,1-s-gap)
    S=Src(x,s,np.exp(2j*np.pi*rng.random())); h=1e-3*s
    for j in range(60):
        z=x+s*10**rng.uniform(-1,3.2)*np.exp(2j*np.pi*rng.random()) if j%2 else np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        if abs(z)>1-2*h: continue
        dx=(S.V(z+h)-S.V(z-h))/(2*h); dy=(S.V(z+1j*h)-S.V(z-1j*h))/(2*h)
        dz=(dx-1j*dy)/2
        best=max(best,abs(dz)*(s+abs(z-x))/s)
print('max of |d_z V|*(s+|z-x|)/(A s) over random tests (should be O(1)):',best)
