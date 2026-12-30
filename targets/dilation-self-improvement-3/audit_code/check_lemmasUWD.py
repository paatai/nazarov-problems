# Curated by Paata Ivanisvili
"""Lemma W: density e^L, L-theta s^2/2 concave, theta=1/10: nu(F)<=delta t+10 t^2.  Lemma U: log q Lipschitz 1/10: nu(F)<=1-(1-t)^delta.
Adversarial choice: one or two gaps with ends in C, steep or flat L, short gaps, delta near 0,1/2,1; LP on each gap (fine cells inside the gap).
Lemma D: for Q with a convex kink the function h is not concave (some x0, sign), for Q concave it is (random tests)."""
import numpy as np, sys, time
from scipy.optimize import linprog
rng=np.random.default_rng(3); T0=time.time(); LIM=float(sys.argv[1])
def gapmax(w,left,right,dl):
    k=len(w); A=[];b=[]
    if left:
        for r in range(1,k+1): v=np.zeros(k); v[:r]=1; A.append(v); b.append(dl*r)
    if right:
        for r in range(1,k+1): v=np.zeros(k); v[k-r:]=1; A.append(v); b.append(dl*r)
    return -linprog(-w,A_ub=np.array(A),b_ub=np.array(b),bounds=(0,1),method='highs').fun
def cells(L,a,b,k,Z,q=40):
    s=a+(b-a)*(np.arange(k*q)+.5)/(k*q); return np.exp(L(s)).reshape(k,q).mean(1)*(b-a)/k/Z
g=np.linspace(0,1,40001); mid=(g[1:]+g[:-1])/2
mU=1e9; ratio=0; n=0; mW=1e9
while time.time()-T0<LIM:
    n+=1; dl=float(rng.choice([.02,.2,.5,.8,.98])); k=30
    # W
    th=.1; p=rng.integers(1,4); sl=rng.normal(size=p)*10**rng.uniform(-1,3); c=rng.random(p)
    L=lambda s:np.min([sl[i]*(s-c[i]) for i in range(p)],axis=0)+th*s*s/2
    M=L(mid).max(); LL=lambda s:L(s)-M; Z=np.exp(LL(mid)).mean()
    m0=mid[np.argmax(L(mid))]; wd=10**rng.uniform(-4,0); a=max(0,m0-wd*rng.random()); b=min(1,a+wd)
    if b-a>1e-6 and (a>0 or b<1):
        w=cells(LL,a,b,k,Z); t=w.sum()
        if 1e-6<t<1: v=gapmax(w,a>0,b<1,dl); mW=min(mW,dl*t+10*t*t-v); ratio=max(ratio,(v-dl*t)/t**2)
    # U
    kn=np.sort(rng.random(rng.integers(0,6))); sg=rng.choice([-1,1])
    L2=lambda s:.1*sg*(s-2*sum(((-1)**i)*np.maximum(s-x,0) for i,x in enumerate(kn)))
    Z=np.exp(L2(mid)).mean(); a=rng.random()*.9*rng.integers(0,2); b=min(1,a+rng.random())
    if (a>0 or b<1) and b>a+1e-3:
        w=cells(L2,a,b,k,Z); t=w.sum(); mU=min(mU,1-(1-t)**dl-gapmax(w,a>0,b<1,dl))
print("cases %d: Lemma W smallest slack %.2e, largest (nu(F)-delta t)/t^2 = %.3f ; Lemma U smallest slack %.2e"%(n,mW,ratio,mU))
def hconc(Q,D,x0,sgn,a,U1): # max of second difference of h on [a,U1], relative
    u=np.geomspace(a,U1,200001); f=(u*Q(x0+sgn/u))**D; W=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(u))]); h=W**(1/(D+1)); s=np.diff(h)/np.diff(u); return np.max(np.diff(s)[50:]/np.abs(s[50:-1]))
for D in (1,1.7,3):
    kink=lambda x:1+.3*np.abs(x); best=max((hconc(kink,D,1/U,-1,5.,50*U),U) for U in (20.,50.,200.))
    conc=lambda x:1-.3*np.abs(x)-.2*x*x; ok=max(hconc(conc,D,x0,sg,5.,2000.) for x0 in (0,.05,-.1,.2) for sg in (1,-1))
    print("Lemma D, D=%s: convex kink: largest relative increase of h' = %.2e at x0=1/%g (positive = not concave); concave Q: %.1e (rounding)"%(D,best[0],best[1],ok))
