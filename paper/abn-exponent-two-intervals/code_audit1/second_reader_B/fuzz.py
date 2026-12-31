# Curated by Paata Ivanisvili
# (a) soundness fuzz test of boxA, boxB, p0-test of cert_FI.py: whenever a random box with random D is accepted, (FI) with underline H and n' must hold at random points of it.
# (b) symbolic identities of Lemma 6.1, 6.2, Prop 5.5, Prop 6.5.
import numpy as np, sympy as sp
import cert_FI as C
from truth import U,a,Hlow
rng=np.random.default_rng(11)
def FIlow(q,k,D,t):
    l=1+2*D; aD=a(D); H=Hlow(q,k); n=q/(2*a(k))
    if t>=1:
        s=np.geomspace(1/(2*t+1),1,400); Us=np.sqrt(q*(1-q+k)); n=min(n,(U(q,k,s*(q+k/2))-Us/(2*np.arcsinh(np.sqrt(2*t+1)))*np.arccosh(1/s)).max())
    if H<l*n*(1-1e-13): return False
    d=np.array([0,min(max(H-q,0)/(1-q),k/(1+k)),k/(1+k)]); Z=np.maximum(H,q+(1-q)*d); return bool(((aD*np.minimum(2*Z,4*(Z-l*n))-(1+k)*d)>=-1e-13*k).all())
acc=rej=bad=badrej=0
for _ in range(30000):
    k0=rng.uniform(0,.5)*rng.choice([1,.1,0]);k1=min(.5,k0+np.exp(rng.uniform(-9,-1)));t0=rng.uniform(0,1)*rng.choice([1,.1,0]);t1=min(1,t0+np.exp(rng.uniform(-9,-1)));D=float(rng.uniform(.01,.6))
    r=C.boxA(k0,k1,t0,t1,repr(D)); P=[(rng.uniform(k0,k1),rng.uniform(t0,t1)) for _ in range(4)]+[(k1,t1),(max(k0,1e-12),t1),(k1,max(t0,1e-12))]
    v=[FIlow(k*t,k,D,min(t,.999999999)) for k,t in P if k>0 and t>0]
    if r: acc+=1; bad+=not all(v)
    else: rej+=1; badrej+=not all(v)
print('boxA accepted',acc,'violations inside accepted boxes',bad,'; rejected',rej,'of them with a true violation',badrej)
acc=rej=bad=badrej=0
for _ in range(12000):
    q0=rng.uniform(0,.5)*rng.choice([1,.1,0]);q1=min(.5,q0+np.exp(rng.uniform(-9,-1.5)));t0=np.exp(rng.uniform(0,np.log(1000)));t1=min(1000.,t0*(1+np.exp(rng.uniform(-9,-1))));D=float(np.exp(rng.uniform(np.log(.005),np.log(.4))))
    r=C.boxB(q0,q1,t0,t1,repr(D)); P=[(rng.uniform(q0,q1),rng.uniform(t0,t1)) for _ in range(3)]+[(q1,t0),(q1,t1),(max(q0,1e-12),t0),(max(q0,1e-12),t1)]
    v=[FIlow(q,q/t,D,t) for q,t in P if q>0]
    if r: acc+=1; bad+=not all(v)
    else: rej+=1; badrej+=not all(v)
print('boxB accepted',acc,'violations inside accepted boxes',bad,'; rejected',rej,'of them with a true violation',badrej)
q,s,k,x,R,D=sp.symbols('q s k x R D',positive=True)
y=(1+s)/(1-s)
print('HN2 numerator:',sp.simplify(1+(1-q)/q*2*s**2/(1+s**2)-(1-q)*y-((q-s)**2+s**2*(1-2*q-2*s)+q**2*s*(1+s+s**2))/(q*(1-s)*(1+s**2))))
print('Hstar numerator:',sp.simplify(sp.Rational(1,2)-(1-q)*y/(1+y**2)-(q/2+(1-q)*s**2/(1+s**2))))
a1=sp.Symbol('a1',positive=True); U2=lambda x:(a1+x)*(R-x)
print('U(R/4)^2-U(R/2)^2:',sp.simplify(U2(R/4)-U2(R/2)-(a1*R/4-R**2/16)),' a1R:',sp.expand((1-q+k/2)*(q+k/2)-(q*(1-q)+k/2+k**2/4)))
V2=(1-q+k/2+x)*(q+k/2-x); print('U^2 centre form:',sp.expand(V2-((1+k)**2/4-(x-q+sp.Rational(1,2))**2)),' U(-k/2)^2-U*^2:',sp.expand(V2.subs(x,-k/2)-q*(1-q+k)-k*(1-2*q)),' (1+k)^2/4-U*^2:',sp.expand((1+k)**2/4-q*(1-q+k)-((1+k)/2-q)**2))
print('rho^2:',sp.simplify(q+(1-q)*k/(1+k)-(q+k)/(1+k)))
