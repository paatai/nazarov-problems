# Curated by Paata Ivanisvili
"""Numerical test of (4.3), evidence only.  B = (1/kappa) int int B'(P+a^2,Q+b^2,R+(a-b)^2) da db with the kernel B' of order 15.
Left side: m_n(tau) = int beta_n(w) e^(-i tau w) dw,  beta_n = coefficient of X^n in B(e^w,e^-w,2cosh w-X), by the trapezoidal rule in (w,a,b).
Right side: the series with Pi/D."""
import json,os
from fractions import Fraction as Fr
from math import factorial
import mpmath as mp
mp.mp.dps=60
HERE=os.path.dirname(os.path.abspath(__file__))
r=json.load(open(os.path.join(HERE,'anc','certificates.json')))['positive'][0]; s1=r['s']; T=[(a,b,c,mp.mpf(Fr(x).numerator)/Fr(x).denominator) for a,b,c,x in r['terms']]
lo=min(min(t[:3]) for t in T); hi=max(max(t[:3]) for t in T); K=-lo; s=s1-1
kap=4*(mp.quad(lambda x:(1+x*x)**(-mp.mpf(s1+1)/2),[0,1,mp.inf]))**2
taus=[mp.mpf(1),mp.mpf(3)]
NN=(0,1,2)
def poch(c,n):
    r=mp.mpf(1)
    for i in range(n): r*=(-c+i)
    return r/factorial(n)
co={n:{} for n in NN}
for n in NN:
    for a,b,c,x in T:
        k=poch(c,n)*x/2
        if k!=0:
            co[n].setdefault(c-n,[]).append((a,b,k))
def point(P,Q,R):
    pp={e:P**e for e in range(lo,hi+1)}; qq={e:Q**e for e in range(lo,hi+1)}
    out=[]
    for n in NN:
        t=mp.mpf(0)
        for e,L in co[n].items(): t+=R**e*mp.fsum(k*(pp[a]*qq[b]+pp[b]*qq[a]) for a,b,k in L)
        out.append(t)
    return out
h=mp.mpf(1)/5; hv=mp.mpf(1)/6; W=70; V=20
nodes=[(mp.sinh(v*hv),mp.cosh(v*hv)*hv) for v in range(-V,V+1)]
res={(n,i):mp.mpf(0) for n in NN for i in range(2)}
for j in range(0,W+1):                                             # even in w after (a,b) -> (b,a)
    w=j*h; ew=mp.exp(w); sq=mp.exp(w/2)
    acc=[mp.mpf(0)]*len(NN)
    for ia,(a,ca) in enumerate(nodes):
        if ia<V: continue                                          # (a,b) -> (-a,-b)
        fa=(1 if ia==V else 2)
        for b,cb in nodes:
            A,Bb=sq*a,b/sq
            v=point(ew+A*A,1/ew+Bb*Bb,ew+1/ew+(A-Bb)**2)
            for n in range(len(NN)): acc[n]+=fa*ca*cb*v[n]
    for i,tau in enumerate(taus):
        for n in range(len(NN)): res[(n,i)]+=(1 if j==0 else 2)*h*mp.cos(tau*w)*acc[n]/kap
def Pi(z,t):
    ph={-K:mp.mpc(1)}
    for j in range(-K,hi): ph[j+1]=ph[j]*(z+j+1j*t)
    return sum(x/factorial(-c-1)*mp.re(ph[a]*mp.conj(ph[b])) for a,b,c,x in T if c<0)
def D(z,t):
    r=mp.mpf(1)
    for q in range(1,K+1): r*=(z-q)**2+t*t
    return r
for i,tau in enumerate(taus):
    t=tau/2
    for n in NN:
        z=mp.mpf(n+s1)/2
        tot=mp.mpf(0); wt=mp.mpf(1); part=[]
        for k in range(0,1025):
            tot+=wt*Pi(z+k,t)/D(z+k,t); wt*=mp.mpf(2*k+1)/(2*k+2)
            if k in (255,511,1023): part.append(tot)
        val=mp.pi/(2*kap)*abs(mp.gamma(mp.mpf(n+s)/2+1j*t))**2/factorial(n)*part[-1]
        print("n=%d tau=%s: quadrature %s  series %s  relative difference %s"%(n,mp.nstr(tau,3),mp.nstr(res[(n,i)],10),mp.nstr(val,10),mp.nstr(res[(n,i)]/val-1,2)),flush=True)
