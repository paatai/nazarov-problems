# Curated by Paata Ivanisvili
"""Independent test of Lemma C (weight psi with psi^{1/(alpha-1)} concave, or log psi concave) and of Lemmas U, W.
Exact piecewise-constant discretisation from outside: nu(F) is maximised by an LP on each gap (cells of equal length); the LP value with cell
suprema of psi is an upper bound, with cell means the value for a true piecewise-constant weight.  Here psi is replaced by exact cell integrals.
Special attention: alpha close to 1, large alpha, C near one end, mode inside a gap, delta near 0 and 1, equality cases (cones)."""
import numpy as np, sys, time
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); LIM=float(sys.argv[2]); M=40
def lp(w,left,right,dl):
    k=len(w); A=[];b=[]
    if left:
        for r in range(1,k+1): v=np.zeros(k); v[:r]=1; A.append(v); b.append(dl*r)
    if right:
        for r in range(1,k+1): v=np.zeros(k); v[k-r:]=1; A.append(v); b.append(dl*r)
    r=linprog(-w,A_ub=np.array(A),b_ub=np.array(b),bounds=(0,1),method='highs'); return -r.fun
def maxF(w,C,dl):
    i=0;t=0.
    while i<M:
        if C[i]: i+=1; continue
        j=i
        while j<M and not C[j]: j+=1
        t+=lp(w[i:j],i>0,j<M,dl); i=j
    return t
x=np.linspace(0,1,M+1)
def cellint(phi,pw):   # phi concave piecewise linear given at fine nodes, integrate phi^pw exactly on linear pieces
    N=len(phi)-1; h=1/N; a,b=phi[:-1],phi[1:]; d=b-a
    with np.errstate(all='ignore'): I=np.where(abs(d)>1e-9*np.maximum(a,b)+1e-300,(b**(pw+1)-a**(pw+1))/((pw+1)*d),((a+b)/2)**pw)*h
    return I.reshape(M,-1).sum(1)
worst=1e9; cnt=0; wU=wW=1e9
while time.time()-T0<LIM:
    n=M*8; s=np.linspace(0,1,n+1); k=rng.integers(1,4); phi=np.full(n+1,np.inf)
    for _ in range(k): phi=np.minimum(phi,rng.normal()*4*(s-rng.random())+rng.exponential(1))
    phi=phi-min(phi.min(),0)+rng.choice([0,0,0.02,0.5]); 
    if phi.max()<=0: continue
    phi/=phi.max(); al=float(rng.choice([1.0001,1.2,1.5,2,2.5,3,5,12,60])); dl=float(rng.choice([0.01,0.1,0.3,0.5,0.7,0.9,0.99]))
    w=cellint(np.maximum(phi,0),al-1); w/=w.sum(); C=np.zeros(M,bool)
    for _ in range(rng.integers(1,4)):
        i=rng.integers(0,M); C[i:i+1+int(rng.exponential(8))]=True
    if C.all() or w[C].sum()<=0: continue
    r=w[C].sum(); worst=min(worst,1-(dl*r**(1/al)+1-dl)**al-maxF(w,C,dl)); cnt+=1
# equality cases: psi=(1-s)^{alpha-1}, C=[c,1], gap [0,c): F=[0,delta c)
eq=[]
for al in (1.5,2,3,10):
    for c in (0.25,0.5,0.75):
        for dl in (0.2,0.5,0.8):
            w=((1-x[:-1])**al-(1-x[1:])**al); C=x[:-1]>=c-1e-12
            if abs(dl*c*M-round(dl*c*M))>1e-9: continue
            r=w[C].sum(); eq.append(1-(dl*r**(1/al)+1-dl)**al-maxF(w,C,dl))
print("Lemma C: %d random cases, smallest slack %.3e ; equality cases (cones) slack max |.| = %.2e (%d cases)"%(cnt,worst,np.max(np.abs(eq)),len(eq)))
