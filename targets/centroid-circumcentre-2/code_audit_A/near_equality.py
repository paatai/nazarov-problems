# Tests near the equality cases (floating point; attack, not proof).
import sys, math
import numpy as np
from polytope_tests import *
import polytope_tests as pt
pt.rng=np.random.default_rng(7); rng=pt.rng

def wedge(n,N,shift=0.0):
    """conv({0} x (Z x [0,W]) u {1} x [a',a]) with a random polytope Z in R^{n-1}; equality in Lemma 2 for shift=0 if a' lies over Z"""
    m=n-1
    if m==1: Z=np.array([[-N],[N]],float)
    else: Z=rng.normal(size=(m+4,m)); Z=N*Z/np.abs(Z).max(); Z=Z[ConvexHull(Z).vertices]
    W=N**3; e=N**2*shift
    base=np.vstack([np.hstack([np.zeros((len(Z),1)),np.full((len(Z),1),s*W/2),Z]) for s in (-1,1)])
    z0=(Z*rng.dirichlet(np.ones(len(Z)))[:,None]).sum(0)
    top=np.array([np.concatenate([[1,s*(W/2+e)],z0]) for s in (-1,1)]); return np.vstack([base,top])

# (a) equality in Lemma 2 and perturbations
for n in (1,2,3,4):
    om=np.zeros(n); om[0]=1; mn=9; eq=[]
    for rep in range(6):
        K=wedge(n,1.0) if n>1 else np.array([[0,-1.],[0,1],[1,-1],[1,1]])
        eq.append(ratioL(K,om))
        for i in range(120 if n<4 else 30):
            sc=10.0**(-rng.integers(1,6)); extra=np.hstack([rng.random((3,1)),rng.normal(size=(3,n))])
            Q=np.vstack([K+sc*rng.normal(size=K.shape)*rng.integers(0,2,size=(len(K),1)),K.mean(0)+(extra-K.mean(0))*rng.choice([0.3,1.0])*rng.integers(0,2)])
            Q[:,0]=np.clip(Q[:,0],0,1)
            try: v=ratioL(normalize(Q),om)
            except Exception: continue
            if v is not None: mn=min(mn,v)
    print('Lemma 2, n=%d: wedges give %.9f..%.9f (equality 1); perturbed wedges: min %.9f'%(n,min(eq),max(eq),mn),flush=True)
# (b) the bodies V_N and local search from them: 2(d-1) b_1 >= 1
for d in (3,4):
    n=d-1; om=np.zeros(n); om[0]=1; out=[]
    for N in (3,10,30,100,1000):
        K=wedge(n,float(N),1.0); out.append(ratioB(K,om))
    print('d=%d: 2(d-1) b_1 for wedges, N=3,10,30,100,1000:'%d,[round(x,5) for x in out])
    best=min(climb(ratioB,normalize(wedge(n,30.0,1.0)),om,600)[0] for _ in range(4))
    print('   local search from N=30: min %.6f'%best,flush=True)
# (c) d=3: s_1 <= (1+T)/2, b_1 >= T/4, s_1-b_1 < 3/4
O=dirs(2,60); m1=m2=9; m3=-9
def gap(P,om=None):
    b,c,s=centres(P); return -(s-b)
for i in range(1500):
    try:
        P=randP(3,rng.integers(4,12)); b,c,s=centres(P); T=max(firstpeak(P,o) for o in O)
    except Exception: continue
    m1=min(m1,(1+T)/2-s); m2=min(m2,b-T/4); m3=max(m3,s-b)
print('d=3 random polytopes: min((1+T)/2-s_1)=%.5f, min(b_1-T/4)=%.5f, max(s_1-b_1)=%.5f (bound 0.75)'%(m1,m2,m3),flush=True)
V=[-gap(normalize(wedge(2,float(N),1.0))) for N in (3,10,30,100,300)]
print('d=3 wedges V_N, N=3,10,30,100,300: s_1-b_1 =',[round(x,5) for x in V])
print('d=3 local search for s_1-b_1 from V_10 and V_100: %.6f, %.6f'%tuple(-climb(gap,normalize(wedge(2,N,1.0)),None,1500)[0] for N in (10.0,100.0)),flush=True)
for i in range(4):
    print('d=3 local search from a random polytope: %.5f'%(-climb(gap,randP(3,8),None,2500)[0]),flush=True)
# (c') the cut at the height T: wedge with the ridge at the height T0 and one point at the height 1; 4 b_1/T >= 1 (d=3), 6 b_1/T >= 1 (d=4)
for d in (3,4):
    n=d-1; O=np.vstack([np.eye(n)[:1],dirs(n,40)]); best=9
    def rT(P,om=None):
        T=max(firstpeak(P,o) for o in O); return 9 if T<1e-6 else 2*(d-1)*centres(P)[0]/T
    for T0 in (0.2,0.5,0.8,0.95):
        W=wedge(n,30.0,1.0); W[:,0]*=T0; K=normalize(np.vstack([W,np.concatenate([[1.0],W[W[:,0]>0][:,1:].mean(0)])]))
        v0=rT(K); v=climb(rT,K,None,300)[0]; best=min(best,v0,v)
    print("d=%d bodies with T<1: min of 2(d-1) b_1/T = %.6f (claim >= 1)"%(d,best),flush=True)
# (d) (6.1) and Theorem 2
def f61(P,om=None):
    A,h1,h2=shadow(P); return -abs((h1+h2)/(2*A)-centres(P)[1])
def f2(P,om=None):
    b,c,s=centres(P); return -abs(b-c)
def flat(d,lam,e):
    """K_eps of Section 7 for the affine function l_lam (cube sections in y)"""
    pts=[]
    for t in (0,1):
        l=(1-lam)*(1-t)+lam*t
        for y in np.array(np.meshgrid(*[[-1,1]]*(d-2))).reshape(d-2,-1).T:
            for z in (0,1): pts.append([t]+list(e*l*y)+[e*e*t*z])
    return np.unique(np.array(pts,float),axis=0)
for d in (2,3,4):
    D=Dconst(d); r1=min(f61(randP(d,rng.integers(d+1,d+7))) for i in range(600)); r2=min(f2(randP(d,rng.integers(d+1,d+7))) for i in range(600))
    lam=np.linspace(0,1,201); 
    if d==2: st=[np.array([[0,0],[1,0],[1,0.01]],float)]
    else: st=[flat(d,l,1e-2) for l in (0.0,math.sqrt(1.5)-1,0.3)]
    b1=max(-f61(s) for s in st); b2=max(-f2(s) for s in st)
    c1=max(-climb(f61,s,None,500)[0] for s in st+[randP(d,d+4) for _ in range(3)]); c2=max(-climb(f2,s,None,500)[0] for s in st+[randP(d,d+4) for _ in range(3)])
    print('d=%d, D_d=%.7f: (6.1) random %.5f, flat bodies %.7f, local search %.7f;  |b_1-c_1| random %.5f, flat %.7f, local search %.7f'%(d,D,-r1,b1,c1,-r2,b2,c2),flush=True)
