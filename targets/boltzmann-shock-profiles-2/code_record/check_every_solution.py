# Curated by Paata Ivanisvili
# Second reader's check (evidence only) of the steps in blind_reconstruction_A.md that carry the statements "for every solution":
# (3.2), (3.5) and (3.6).  Quadrature in sigma (Gauss in the polar variable x, trapezoidal in the azimuth); the last test is Monte Carlo.
import numpy as np
rng=np.random.default_rng(183)
gx,gw=np.polynomial.legendre.leggauss(60); gw=gw/2
def theta(N,z): return N*z/(N+z)
def lam(N,z): return N*z**2/(N+z)**2
def phi(N,z): return z**2/(N+z)
def chi(N,z):
    # z^{3/2}/(N+z)+2*int_0^z y^{1/2}/(N+y)dy, the integral = 2 sqrt z - 2 sqrt N atan(sqrt(z/N))
    return z**1.5/(N+z)+2*(2*np.sqrt(z)-2*np.sqrt(N)*np.arctan(np.sqrt(z/N)))
def pair():
    v=rng.normal(size=3)*10**rng.uniform(-1,2.5); r=10**rng.uniform(-4,0)
    u=rng.normal(size=3); u/=np.linalg.norm(u); w=u*np.linalg.norm(v)*r
    if rng.random()<.3: w=v+u*np.linalg.norm(v)*r; w*=min(1,np.linalg.norm(v)/np.linalg.norm(w))
    return v,w
# (3.2)
worst=np.inf
for _ in range(200000//20):
    v,w=pair(); N=10**rng.uniform(0,5); z=v@v; zs=w@w
    A=(z+zs)/2; B=np.linalg.norm(v+w)*np.linalg.norm(v-w)/2
    J=np.sum(gw*(theta(N,A+B*gx)+theta(N,A-B*gx)))-theta(N,z)-theta(N,zs)
    low=lam(N,z)/3-4*z*zs/(N+z)
    worst=min(worst,(J-low)/(lam(N,z)+z*zs/(N+z)))
print('(3.2): min of (J - lower bound)/scale = %.3e  (must be >= 0)'%worst)
# (3.5)
err=0
for _ in range(300):
    N=10**rng.uniform(0,4); z=10**rng.uniform(-1,6)
    y=z*((gx+1)/2)**2; I=np.sum(gw*2*((gx+1)/2)*y*chi(N,y))*z   # y=z t^2, dy=2 z t dt, dt=(1/2)dgx
    err=max(err,abs(chi(N,z)-2*I/z**2-phi(N,z)/np.sqrt(z))/(phi(N,z)/np.sqrt(z)))
print('(3.5): largest relative error %.1e'%err)
# (3.6), one pair: | |w|E[psi'+psi'_*-psi-psi_*] + xi (phi_N-phi_M)(z) | <= C |v_*| z^2/(N+z),  psi=xi (chi_N-chi_M)(|v|^2)
az=(np.arange(48)+.5)*2*np.pi/48; rat=0
for _ in range(20000):
    v,w=pair(); N=10**rng.uniform(0,4); M=N*10**rng.uniform(0,3)
    g=np.linalg.norm(v-w)
    if g==0: continue
    c=(v+w)/2; e=c/np.linalg.norm(c) if np.linalg.norm(c)>0 else np.array([0,0,1.])
    a=np.cross(e,[1,0,0]); 
    if np.linalg.norm(a)<1e-8: a=np.cross(e,[0,1,0])
    a/=np.linalg.norm(a); b=np.cross(e,a)
    s=gx[:,None,None]*e+np.sqrt(1-gx**2)[:,None,None]*(np.cos(az)[None,:,None]*a+np.sin(az)[None,:,None]*b)
    def psi(u): z=np.sum(u*u,-1); return u[...,0]*(chi(N,z)-chi(M,z))
    m=np.sum(gw*np.mean(psi(c+g/2*s)+psi(c-g/2*s),axis=1))
    z=v@v; val=g*(m-psi(v)-psi(w))+v[0]*(phi(N,z)-phi(M,z))
    rat=max(rat,abs(val)/(np.linalg.norm(w)*z**2/(N+z)))
print('(3.6): largest quotient |error|/(|v_*| z^2/(N+z)) = %.2f  (must stay bounded)'%rat)
# functional D along a mixture: d/ds int xi psi f = int psi Q(f,f)/rho has no sign, only the identity is used; test for a two-Maxwellian mixture
def mix(n):
    k=rng.random(n)<.4
    x=np.where(k[:,None],rng.normal(size=(n,3))*.25+[.9,0,0],rng.normal(size=(n,3))*.55+[.35,0,0]); return x
n=4000000; V=mix(n); W=mix(n); g=np.linalg.norm(V-W,axis=1); sg=rng.normal(size=(n,3)); sg/=np.linalg.norm(sg,axis=1)[:,None]
for N,M in ((4.,64.),(16.,1024.)):
    def psi(u): z=np.sum(u*u,-1); return u[:,0]*(chi(N,z)-chi(M,z))
    c=(V+W)/2; q=.5*g*(psi(c+g[:,None]/2*sg)+psi(c-g[:,None]/2*sg)-psi(V)-psi(W))
    z=np.sum(V*V,1); fl=V[:,0]*(phi(N,z)-phi(M,z)); m52=np.mean(z**1.25)
    print('mixture, N=%g, M=%g: int psi(G-aF)=%.5f, -int xi(phi_N-phi_M)F=%.5f, difference/(N^-1/4 m_5/2)=%.3f'%(N,M,q.mean(),-fl.mean(),abs(q.mean()+fl.mean())/(N**-.25*m52)))
