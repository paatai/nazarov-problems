# Curated by Paata Ivanisvili
# Tests of Lemma C, Lemma U, Lemma W (one-dimensional inequalities).
# For a given C (union of grid cells of [0,1]) the largest nu(F) is found gap by gap by a linear
# programme: f = density of F in a cell, 0<=f<=1, |F cap [x,y]| <= delta |x-y| for the ends x of the gap in C.
import numpy as np, sys, time
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
T0=time.time(); LIM=float(sys.argv[2]) if len(sys.argv)>2 else 100
M=48; Q=60; s=(np.arange(M*Q)+.5)/(M*Q)   # exact cell masses up to a fine midpoint rule
def cells(d):
    w=d.reshape(M,Q).sum(1); return w/w.sum()
def worst(w,C,delta):
    # w cell masses, C boolean
    tot=0.; i=0
    while i<M:
        if C[i]: i+=1; continue
        j=i
        while j<M and not C[j]: j+=1
        k=j-i; A=[];b=[]
        if i>0:
            for r in range(1,k+1):
                v=np.zeros(k); v[:r]=1; A.append(v); b.append(delta*r)
        if j<M:
            for r in range(1,k+1):
                v=np.zeros(k); v[k-r:]=1; A.append(v); b.append(delta*r)
        res=linprog(-w[i:j],A_ub=np.array(A),b_ub=np.array(b),bounds=(0,1),method='highs')
        tot-=res.fun; i=j
    return tot
def concave():
    k=rng.integers(1,5); f=np.full(M*Q,np.inf)
    for _ in range(k):
        a=rng.normal()*3; c=rng.normal()*2+1; f=np.minimum(f,a*(s-rng.random())+abs(c)+0.05)
    f=f-min(f.min(),0)+rng.choice([0,0.01,0.3])
    return f
def randC():
    C=np.zeros(M,bool)
    for _ in range(rng.integers(1,4)):
        i=rng.integers(0,M); j=min(M,i+1+int(rng.exponential(12))); C[i:j]=True
    if C.all(): C[rng.integers(0,M)]=False
    return C
mC=mU=mW=1e9; cnt=0; ratW=0
while time.time()-T0<LIM:
    delta=rng.uniform(.05,.95); C=randC()
    alpha=rng.choice([1,1.5,2,3,6,20]); f=concave(); w=cells(np.maximum(f,1e-12)**(alpha-1)); r=w[C].sum()
    mC=min(mC,1-(delta*r**(1/alpha)+1-delta)**alpha-worst(w,C,delta))
    w=cells(np.exp(rng.uniform(0,8)*(f-f.max()))); r=w[C].sum(); mC=min(mC,1-r**delta-worst(w,C,delta))
    # Lemma U
    th=.1; L=np.cumsum(np.sign(np.sin(rng.uniform(1,40)*s+rng.uniform(0,6))))
    w=cells(np.exp(th*L/(M*Q))); t=1-w[C].sum(); mU=min(mU,1-(1-t)**delta-worst(w,C,delta))
    # Lemma W: L = concave + theta s^2/2
    g=concave(); L=rng.choice([.3,3,30,200])*(g-g.max())+th*s**2/2; w=cells(np.exp(L-L.max())); t=1-w[C].sum()
    v=worst(w,C,delta); mW=min(mW,delta*t+10*t*t-v); cnt+=1
    if t>1e-5: ratW=max(ratW,(v-delta*t)/t**2)
print('trials',cnt,'min slack: Lemma C %.3e, Lemma U %.3e, Lemma W %.3e; largest (nu(F)-delta t)/t^2 = %.3f'%(mC,mU,mW,ratW))
