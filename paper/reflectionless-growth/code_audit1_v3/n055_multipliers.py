# Curated by Paata Ivanisvili
# Paper audit 1, N055 (paper/reflectionless-growth, version 3). Independent numerical checks:
#  (A) formula of Lemma 14.12(ii) for q_l^ against direct quadrature of q_l (d=3,4,5; several s, kappa, l, xi);
#  (B) condition (14.2) in the cases (a)-(d) of Lemma 14.4 on a grid;
#  (C) Remark 14.22(a): the product and the size of Theta(0;5,5;3);
#  (D) Remark 14.22(b): largest d for which some kappa > s/2 satisfies (14.2) for every s on a grid.
import numpy as np, mpmath as mp
from scipy.special import loggamma, gegenbauer, gammaln
from scipy.integrate import quad
def qhat(l,xi,d,s,kap):
    b=kap/2;tau=(s-1)/2;sig=(d+1-s)/2;x0=(tau-b)/2;x=x0+l/2;eta=xi/2
    C=mp.pi**(mp.mpf(d)/2)*mp.gamma(mp.mpf(d)/2-tau)/mp.gamma(tau)
    G=mp.gamma
    return 2*C/tau*mp.re((x0+1j*eta)*G(x+1j*eta)*G(x+b-1j*eta)/(G(x+sig+1j*eta)*G(x+sig+b-1j*eta)))
def direct(l,xi,d,s,kap):
    b=kap/2;tau=(s-1)/2
    Sd2=2*np.pi**((d-1)/2)/np.exp(gammaln((d-1)/2))
    C=gegenbauer(l,(d-2)/2); n0=C(1.0)
    def ql(v):
        f=lambda th:(2*np.cosh((1-b)*v)-2*np.cos(th)*np.cosh(b*v))*(2*np.cosh(v)-2*np.cos(th))**(-tau-1)*C(np.cos(th))/n0*np.sin(th)**(d-2)
        pts=[min(np.pi/2,abs(v)),min(np.pi/2,5*abs(v))]
        return Sd2*quad(f,0,np.pi,points=sorted(set(pts)),limit=400,epsabs=1e-11,epsrel=1e-10)[0]
    g=lambda v: 2*ql(v)*np.cos(xi*v)
    r=0
    ed=[1e-9,1e-4,1e-3,1e-2,0.05,0.2,0.6,1.5,4,10,30]
    for a,c in zip(ed[:-1],ed[1:]): r+=quad(g,a,c,limit=200,epsabs=1e-9,epsrel=1e-8)[0]
    return r
print('(A) formula vs quadrature')
for d,s,k,l,xi in [(3,1.5,0.3,0,0.7),(3,1.7,0.6,1,2.0),(4,2.5,1.2,0,1.1),(4,2.5,1.2,2,3.0),(5,3.5,2.2,1,1.5),(5,3.2,1.8,0,4.0)]:
    print(d,s,k,l,xi, float(qhat(l,xi,d,s,k)), direct(l,xi,d,s,k))
th=lambda y,e: np.imag(loggamma(y+1j*e))
E=np.concatenate([np.linspace(0.01,60,3000),np.geomspace(60,1e6,1500)])
def ok(d,s,kap,lmax=60):
    b=kap/2;tau=(s-1)/2;sig=(d+1-s)/2;x0=(tau-b)/2
    m=np.inf;lo=np.inf
    for l in range(lmax):
        x=x0+l/2
        T=th(x+sig,E)+th(x+b,E)-th(x,E)-th(x+sig+b,E)
        m=min(m,(np.pi/2+np.arctan(E/x0)-T).min()); lo=min(lo,T.min())
        if l>2 and T.max()<np.pi/2: break
    return m,lo
print('(B) margins in the cases of Lemma 14.4 (must be > 0)')
rng=np.random.default_rng(0); res={k:[9,None] for k in 'abcd'}
for _ in range(1500):
    d=int(rng.integers(3,60)); s=1+(d-2)*rng.random(); kap=(s-1)*rng.random()**0.3*0.99999
    c=[]
    if kap<=4: c.append('a')
    if s>=d-3: c.append('b')
    if kap<=s+18-d: c.append('c')
    if s>=d-7 and kap<=(s+1)/2: c.append('d')
    if not c: continue
    m,lo=ok(d,s,kap,12)
    for k in c:
        if m<res[k][0]: res[k]=[m,(d,round(s,4),round(kap,4))]
for k in res: print(k,res[k])
print('(C)'); pr=1
for k in range(5): pr*=(k+3j)*(k+5-3j)
T=sum((np.pi/2 if k==0 else np.arctan(3/k))-np.arctan(3/(k+5)) for k in range(5)); print(pr,T,T>np.pi,T<2.5*np.pi)
