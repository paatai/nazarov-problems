# Curated by Paata Ivanisvili
# Remark 8.2: for r > 2 Lemma 3.3 holds with exp(-(r/2) tau N) in place of exp(-(p/2) tau N) (own computation; Janson, Theorem 2)
from sympy import symbols, simplify, factor
r,L=symbols('r L',positive=True); a=r/2
# J' <= r int Q^(r/2-2)|dK|^2 { (1-a) L (r/2 |K|^2+eps) + a (r/2-1)|K|^2 } w    for r >= 2
print('coefficient of |K|^2:',factor(simplify((1-a)*L*r/2+a*(r/2-1))),'   coefficient of eps:',factor((1-a)*L))
# numerical check n = 1, case G and T: J(tau)=int |exp(-a tau N)G|^r w_tau decreasing for a=r/2, and with a=p/2 (p=r') not
import numpy as np, math
rng=np.random.default_rng(2)
from numpy.polynomial import hermite_e as He
def J(c,r,a,tau,m=1601):
    if tau==0:
        x=np.linspace(-12,12,20001); f=He.hermeval(x,c); return np.sum(np.abs(f)**r*np.exp(-x*x/2))/math.sqrt(2*math.pi)*(x[1]-x[0])
    A=(math.exp(2*tau)+1)/2; B=(math.exp(2*tau)-1)/2
    y=np.linspace(-9*math.sqrt(A),9*math.sqrt(A),m); e=np.linspace(-9*math.sqrt(B),9*math.sqrt(B),401); Y,E=np.meshgrid(y,e,indexing='ij'); z=Y+1j*E
    cc=np.array([ck*math.exp(-a*tau*k) for k,ck in enumerate(c)]); f=He.hermeval(z,cc)
    return np.sum(np.abs(f)**r*np.exp(-Y*Y/2/A-E*E/2/B))/(2*math.pi*math.sqrt(A*B))*(y[1]-y[0])*(e[1]-e[0])
for r_ in (2.5,3.,5.):
    p_=r_/(r_-1); worst1=0; worst2=0
    for _ in range(25):
        k=rng.integers(2,6); c=(rng.normal(size=k)+1j*rng.normal(size=k)*rng.integers(0,2))/np.sqrt([math.factorial(i) for i in range(k)])
        j0=J(c,r_,1,0)
        for t in (0.02,0.1,0.4):
            worst1=max(worst1,J(c,r_,r_/2,t)/j0); worst2=max(worst2,J(c,r_,p_/2,t)/j0)
    print('r=%.1f: max J(tau)/J(0) with a=r/2: %.4f, with a=p/2: %.4f'%(r_,worst1,worst2))
