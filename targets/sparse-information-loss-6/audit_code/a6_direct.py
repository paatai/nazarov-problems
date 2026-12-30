# Curated by Paata Ivanisvili
# Direct test of (3.2) of n028_A6 (n = 3, m = 2) that does not use the matrices Z_k: minimum of I_1/(kappa+c(T^2+|D|^2+|p|^2)) over the
# admissible set K, by random sampling (including extreme points) and local minimisation; then exact rational random points.
import sys, os, numpy as np
from fractions import Fraction as Fr
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'a6_cert_indep.py'),encoding='utf-8').read()
exec(src[:src.index('# ------------- the matrices M_k from the text')])     # builds I1 (symbolic) from the coordinate-free formulas
# I_1 = y(c) kappa + c R(c,s,data): R is computed exactly, so that the quotient is stable for c -> 0, kappa -> 0
yp=red(Phi[1][0]); num=red(I1-yp*kap); assert all(e[0]>=1 for e in num.to_dict())
Rp=R.from_dict({(int(e[0])-1,)+tuple(int(a) for a in e[1:]):v for e,v in num.to_dict().items()})
ex=np.array([[int(a) for a in e] for e in Rp.to_dict()]); cf=np.array([float(Fr(int(v.p),int(v.q))) for v in Rp.to_dict().values()])
yc=np.array([float(Fr(int(v.p),int(v.q))) for e,v in sorted(yp.to_dict().items(),key=lambda t:int(t[0][0]))]); ye=[int(e[0]) for e,v in sorted(yp.to_dict().items(),key=lambda t:int(t[0][0]))]
def Rnum(X):
    """X: array (13,M) of c,s,T,D11,D12,D13,D22,D23,D33,p1,p2,p3,SS"""
    pw=[X[i][None,:]**np.arange(ex[:,i].max()+1)[:,None] for i in range(13)]
    t=cf[:,None]*pw[0][ex[:,0]]
    for i in range(1,13): t=t*pw[i][ex[:,i]]
    return t.sum(0)
def admissible(th):
    """map R^k -> K: th (22,M). z in (0,7), kappa in [0,7-z], |p|^2<=2 kappa z, 2Id-D = p p^T/z + W, tr W = 7-z+kappa-|p|^2/z >= 0, S in [pp/2, z(9-z)]"""
    sg=lambda x:1/(1+np.exp(-np.clip(x,-30,30))); M=th.shape[1]
    z=7*sg(th[0]); ka=(7-z)*sg(th[1]); r=np.sqrt(2*ka*z*sg(th[2])); d=th[3:6]; d=d/np.sqrt((d**2).sum(0)+1e-300); p=r*d
    A=th[6:15].reshape(3,3,M); W=np.einsum('ikm,jkm->ijm',A,A); tr=np.einsum('iim->m',W); W=W/(tr+1e-300)*(7-z+ka-(p**2).sum(0)/z)
    D=2*np.eye(3)[:,:,None]-np.einsum('im,jm->ijm',p,p)/z-W; pp=(p**2).sum(0); SS=pp/2+(z*(9-z)-pp/2)*sg(th[15]); c=sg(th[16]); s=np.sqrt(1-c*c)
    X=np.stack([c,s,1-z,D[0,0],D[0,1],D[0,2],D[1,1],D[1,2],D[2,2],p[0],p[1],p[2],SS])
    nn=(1-z)**2+(D**2).sum((0,1))+pp; return X,nn,ka
def quo(th):
    X,nn,ka=admissible(th); c=X[0]; y=sum(a*c**e for a,e in zip(yc,ye)); r=Rnum(X); return (y*ka+c*r)/(ka+c*nn+1e-300)
rng=np.random.default_rng(0); best=(9e9,None)
for sc in (1,3,8):
    for _ in range(40):
        th=rng.normal(size=(17,10000))*sc
        q=quo(th); i=int(np.nanargmin(q))
        if q[i]<best[0]: best=(q[i],th[:,i].copy())
print('random sampling, 1.2 million points: min quotient %.5f at c=%.3f'%(best[0],1/(1+np.exp(-best[1][16]))))
from scipy.optimize import minimize
f=lambda x:float(quo(x[:,None])[0])
res=[]
for k in range(40):
    x0=best[1] if k==0 else rng.normal(size=17)*rng.choice([1,2,4])
    o=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=1e-9,fatol=1e-12)); o=minimize(f,o.x,method='BFGS',options=dict(maxiter=400)); res.append((o.fun,o.x))
res.sort(key=lambda t:t[0]); m=res[0]; X,nn,ka=admissible(m[1][:,None])
print('local minimisation, 40 starts: min quotient %.6f; c=%.4f z=%.4f kappa=%.4f'%(m[0],X[0,0],1-X[2,0],ka[0])); print('five smallest:',[round(r[0],5) for r in res[:5]])
# exact rational points
import random; random.seed(3); cnt=0; mn=None
def rq(a,b,d=97): return Fr(random.randint(int(a*d),int(b*d)),d)
D_={tuple(int(a) for a in k):Fr(int(v.p),int(v.q)) for k,v in I1.to_dict().items()}
while cnt<400:
    a_,b_=random.randint(1,40),random.randint(2,41)
    if a_>=b_: continue
    c0=Fr(b_*b_-a_*a_,b_*b_+a_*a_); s0=Fr(2*a_*b_,a_*a_+b_*b_); z0=rq(0.02,6.9); p0=[rq(-2,2) for _ in range(3)]; pp=sum(x*x for x in p0)
    W0=[[rq(-1.5,1.5) for _ in range(3)] for _ in range(3)]; W=[[sum(W0[i][k]*W0[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    D0=[[(2 if i==j else 0)-p0[i]*p0[j]/z0-W[i][j] for j in range(3)] for i in range(3)]; T0=1-z0; k0=-T0-D0[0][0]-D0[1][1]-D0[2][2]
    if not (k0>=0 and 6+T0-k0>=0 and k0*z0>=pp/2 and z0*(9-z0)>=pp/2): continue
    S0=pp/2+(z0*(9-z0)-pp/2)*Fr(random.randint(0,8),8); pt=[c0,s0,T0,D0[0][0],D0[0][1],D0[0][2],D0[1][1],D0[1][2],D0[2][2],*p0,S0]; val=Fr(0)
    for e,v in D_.items():
        t=v
        for i in range(13):
            if e[i]: t*=pt[i]**e[i]
        val+=t
    den0=k0+c0*(T0**2+pp+sum(D0[i][j]**2 for i in range(3) for j in range(3))); assert val>0; cnt+=1; mn=val/den0 if mn is None else min(mn,val/den0)
print('exact rational admissible points: %d, all positive, smallest quotient %.4f'%(cnt,float(mn)))
