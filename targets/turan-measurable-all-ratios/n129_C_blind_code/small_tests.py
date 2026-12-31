# Curated by Paata Ivanisvili
# Small numerical tests of the statements (not part of any proof).
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(5)
def lam_list(n,hmax,sym=False):
    mu=hmax*rng.choice([1,rng.random()],size=n-1)*rng.random(n-1)**rng.choice([0,1,3])
    if sym: mu=np.where(np.arange(n-1)<(n-1)/2,mu,mu[::-1]); mu=np.maximum(mu,mu[::-1])
    return np.concatenate([[0],np.cumsum(np.maximum(mu,1e-2*hmax))])
def D(lam,T): return np.linalg.det(np.exp(1j*np.outer(lam,T)))
# --- Proposition M, window L=1
def testM(hL,trials):
    bad=0
    for _ in range(trials):
        n=rng.integers(2,6); lam=lam_list(n,hL); th=list(np.sort(rng.random(n-2))); a,b=np.sort(rng.random(2))
        if b-a<0.02 or (n>2 and min(abs(np.subtract.outer(th,[a,b])).ravel())<1e-3): continue
        s1=np.linspace(a,b,42)[1:-1]; s2=np.linspace(b,1,22)[1:]
        r=lambda s: abs(D(lam,th+[s,b])/D(lam,th+[s,a]))
        v1=np.array([r(s) for s in s1 if n==2 or min(abs(np.array(th)-s))>1e-6]); v2=np.array([r(s) for s in s2 if n==2 or min(abs(np.array(th)-s))>1e-6])
        if (np.diff(v1)>1e-7*v1.max()).any() or (np.diff(v2)<-1e-7*v2.max()).any(): bad+=1
    return bad
for hL in [2.19,2.6,3.1,4.0,5.5]: print("Prop M: hL",hL,"violations",testM(hL,1500),"of 1500")
# --- Theorems G and S: max |p(x)| subject to |p|<=1 on E (LP, 16 directions, modulus error factor 1/cos(pi/16))
def maxratio(lam,E,x,nd=16):
    n=len(lam); A=[]
    for t in E:
        e=np.exp(1j*lam*t)
        for k in range(nd):
            w=np.exp(2j*np.pi*k/nd)*e; A.append(np.concatenate([w.real,-w.imag]))
    e=np.exp(1j*lam*x); r=linprog(-np.concatenate([e.real,-e.imag]),A_ub=np.array(A),b_ub=np.ones(len(A)),bounds=[(None,None)]*(2*n),method="highs")
    return -r.fun
for name,sym,h in [("G",False,2.19),("S",True,np.pi)]:
    worst=0
    for _ in range(120):
        n=rng.integers(2,4); lam=lam_list(n,h,sym); e=rng.choice([0.15,0.3,0.5,0.7]); f=rng.random(); u=rng.random(2)*(1-e); u.sort()
        E=np.concatenate([u[0]+np.linspace(0,f*e,14),u[1]+f*e+np.linspace(0,(1-f)*e,14)])
        m=max(maxratio(lam,E,x) for x in [0,1,rng.random()]); bound=(n if name=="G" else 1)*(49/60)**.5*(4/e)**(n-1); worst=max(worst,m/bound)
    print("Theorem",name,": largest (LP value)/(bound) over 120 cases",round(worst,4))
# --- Lemma Z: integer frequencies, zeros from polynomial roots
bad=0; tight=0
for _ in range(3000):
    n=rng.integers(2,7); lam=np.sort(rng.choice(np.arange(0,16),n,replace=False)); c=(rng.normal(size=n)+1j*rng.normal(size=n))*np.exp(rng.normal(size=n)*rng.choice([0.5,3]))
    P=np.zeros(lam[-1]+1,complex); P[lam]=c; w=np.roots(P[::-1]); w=w[abs(w)>1e-12]; al=rng.uniform(-3,3); l=rng.uniform(0.05,6)
    ph=np.mod(np.angle(w)-al,2*np.pi); N=int((ph<l).sum())
    ang=lambda x: abs(np.angle(c[1:]*c[:-1].conj()*np.exp(1j*np.diff(lam)*x))); B=(np.diff(lam)*l+ang(al)+ang(al+l)).sum()
    bad+= 2*np.pi*N>B+1e-6; tight=max(tight,2*np.pi*N/B)
print("Lemma Z: violations",bad,"of 3000, max ratio",round(tight,4))
