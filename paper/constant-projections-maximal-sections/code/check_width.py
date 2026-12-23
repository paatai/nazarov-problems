# Curated by Paata Ivanisvili
# Proposition 7.2 for m = 1, 2, 4, 8 with the exact multipliers of the cosine transform; the kernel for d = 6. Evidence only; no proof in the paper uses it.
# test of Proposition 7.2: int Lambda Q_{2i}(F) / int Lambda = (c_{6i}/c_0) ell_m(Q_{2i}) for m = 1,2,4,8 (multipliers of the cosine transform: c_k proportional to P_k(0)/(n-k(k+n-1)))
import mpmath as mp
mp.mp.dps=30
def poch(a,k): return mp.rf(a,k)
def Q(j,m,s): return mp.gegenbauer(j,mp.mpf(m)/2,s)/mp.gegenbauer(j,mp.mpf(m)/2,1)
def ell(j,m):
    if m==1:
        w0=Q(j,1,0); return w0-mp.quad(lambda s:(Q(j,1,s)-w0)/s**2,[mp.mpf('1e-8'),.5,1])
    f=lambda s:(1-s*s)**(mp.mpf(m-1)/2)*Q(j,m,s); g=lambda s:(1-s*s)**(mp.mpf(m-1)/2)
    return mp.taylor(f,0,m)[m]/mp.taylor(g,0,m)[m]
for m in (1,2,4,8):
    n=3*m+1; out=[]
    for i in (1,2,3):
        k=6*i; Pk=(-1)**(k//2)*poch(mp.mpf(1)/2,k//2)/poch(mp.mpf(n)/2,k//2); ratio=Pk/(n-k*(k+n-1))*n
        I=lambda h: mp.quad(lambda t: mp.cos(t-mp.pi/6)*h(mp.cos(3*t))*mp.sin(3*t)**m,[0,mp.pi/12,mp.pi/6,mp.pi/4,mp.pi/3])
        lhs=I(lambda s:Q(2*i,m,s))/I(lambda s:1); rhs=ratio*ell(2*i,m); out.append((mp.nstr(lhs,10),mp.nstr(rhs,10)))
    print("m=%d"%m,out)
# symmetrized kernel for d = 6 against the closed form 3/4 (1+2x^2+2y^2-5x^2y^2)
import numpy as np
from scipy.special import roots_legendre, gamma
xs,ws=roots_legendre(60); ps=.5*np.pi*(xs+1); wp=.5*np.pi*ws; c6=2*gamma(2.5)/(np.sqrt(np.pi)*gamma(2)); rho=lambda u:c6*(1-u*u)
K=lambda a,b: np.sum(wp*rho(a*b+np.sqrt((1-a*a)*(1-b*b))*np.cos(ps))*(1-b*np.sqrt(1-a*a)/(a*np.sqrt(1-b*b))*np.cos(ps)))/np.pi
rng=np.random.default_rng(1); print("d=6, symmetrized kernel:",max(abs(.5*(K(a,b)+K(b,a))-.75*(1+2*a*a+2*b*b-5*a*a*b*b)) for a,b in rng.uniform(.05,.95,(200,2))))
