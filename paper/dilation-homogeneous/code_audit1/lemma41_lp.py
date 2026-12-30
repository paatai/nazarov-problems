# Curated by Paata Ivanisvili
# Paper audit 1 of dilation-homogeneous: Lemma 4.1 (general alpha >= 1), Lemmas 8.1, 8.2, as linear programs.
# The constraint (4.2) decouples: in each gap it is |F cap [c,y]| <= delta(y-c) from every end point c in C.
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(104)
def maxF(psi_cells, Cmask, delta):
    """largest nu(F) for densities f in [0,1] of F on the cells of the gaps; psi_cells = nu(cell), equal cells"""
    n=len(psi_cells); tot=0.; i=0
    while i<n:
        if Cmask[i]: i+=1; continue
        j=i
        while j<n and not Cmask[j]: j+=1
        m=j-i; w=psi_cells[i:j]; A=[]; b=[]
        L=np.tril(np.ones((m,m)))
        if i>0: A.append(L); b.append(delta*np.arange(1,m+1))
        if j<n: A.append(L.T); b.append(delta*np.arange(m,0,-1))
        r=linprog(-w,A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=[(0,1)]*m,method='highs'); tot-=r.fun; i=j
    return tot
def randC(n):
    k=rng.integers(1,4); mask=np.zeros(n,bool)
    for _ in range(k):
        a=rng.integers(0,n); l=max(1,int(n*rng.random()**2*0.4)); mask[a:a+l]=True
    if rng.random()<.3: mask[:max(1,int(n*rng.random()*0.3))]=True
    if rng.random()<.3: mask[n-max(1,int(n*rng.random()*0.3)):]=True
    return mask
n=120; s=(np.arange(n)+.5)/n; worst=9; cnt=0; tight=0
for it in range(4000):
    al=1+rng.choice([rng.random()*3,rng.random()*.2,10*rng.random()]); d=rng.uniform(.03,.97)
    k=rng.integers(1,5); sl=rng.normal(size=k)*3; ic=rng.random(k)*2; ph=np.min(sl[:,None]*s[None,:]+ic[:,None],axis=0); ph=ph-min(ph.min(),0)+ (rng.random()*.5 if rng.random()<.5 else 0)
    if ph.max()<=0: continue
    w=ph**(al-1); w/=w.sum(); C=randC(n)
    if C.all(): continue
    X=w[C].sum()
    if X<=0: continue
    b=1-(d*X**(1/al)+1-d)**al; v=maxF(w,C,d); cnt+=1; worst=min(worst,b-v); tight+=(b-v<0.01)
print('Lemma 4.1: %d cases, smallest (bound - max nu(F)) = %.2e, cases within 0.01: %d (cells 1/%d)'%(cnt,worst,tight,n))
worst=9;cnt=0
for it in range(3000):                                  # Lemma 8.1: log psi Lipschitz 1/10
    d=rng.uniform(.03,.97); g=np.cumsum(rng.choice([-1,1],size=n)*(rng.random(n)<rng.random())); g=g/n
    if rng.random()<.5: g=np.abs(s-rng.random())*rng.choice([-1,1])
    w=np.exp(.1*g); w/=w.sum(); C=randC(n)
    if C.all(): continue
    t=1-w[C].sum(); worst=min(worst,1-(1-t)**d-maxF(w,C,d)); cnt+=1
print('Lemma 8.1: %d cases, smallest slack %.2e'%(cnt,worst))
worst=9;cnt=0;best=0
for it in range(3000):                                  # Lemma 8.2: f - theta s^2/2 concave, theta = 1/10
    d=rng.uniform(.03,.97); k=rng.integers(1,5); A=rng.normal(size=k)*rng.choice([.1,3,30,200]); B=rng.random(k)*2*rng.choice([.01,1,10]); f=np.min(A[:,None]*(s[None,:]-rng.random())+B[:,None],axis=0)+.05*s*s
    f-=f.max(); w=np.exp(f); w/=w.sum(); C=randC(n)
    if C.all(): continue
    t=1-w[C].sum()
    if t>.32 or t<1e-6: continue
    v=maxF(w,C,d); worst=min(worst,d*t+10*t*t-v); best=max(best,(v-d*t)/t**2/d if t>.02 else 0); cnt+=1
print('Lemma 8.2: %d cases, smallest slack %.2e, largest (nu(F)-delta t)/(delta t^2) = %.2f (proof: 10)'%(cnt,worst,best))
