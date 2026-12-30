# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): the runs of lp_families.py (random, degree 12) and lp_lacunary.py in which the interior point
# solver failed, repeated with column scaling of H, a basis orthogonalised on the grid and a fallback to other solvers.
import numpy as np, scipy.sparse as sp, sys, time
from scipy.optimize import linprog
from lp_linear_theorem import Grid, poly
def solve(g,F,Fx,Fy,e):
    Hq,_=np.linalg.qr(g.H); Hq=Hq*np.sqrt(g.N)
    w0=g.L @ (e*F); N=g.N; nh=Hq.shape[1]; sc=1/np.maximum(np.abs(F)+g.h*np.hypot(Fx,Fy),1e-14)
    B=sp.diags(sc) @ sp.hstack([-sp.diags(Fx),-sp.diags(Fy),sp.csr_matrix(Hq)]); a=-sp.csr_matrix((sc*np.abs(F))[:,None])
    E=g.D.shape[0]; O=sp.csr_matrix((E,N)); Oh=sp.csr_matrix((E,nh)); one=-sp.csr_matrix(np.ones((E,1)))
    rows=[sp.hstack([B,a]),sp.hstack([-B,a])]
    for sg in (1,-1): rows+=[sp.hstack([sg*g.D,O,Oh,one]),sp.hstack([O,sg*g.D,Oh,one])]
    b=np.concatenate([-w0*sc,w0*sc,np.zeros(4*E)]); c=np.zeros(2*N+nh+1); c[-1]=1; A=sp.vstack(rows).tocsr()
    for m in ('highs-ipm','highs-ds','highs'):
        r=linprog(c,A_ub=A,b_ub=b,bounds=[(None,None)]*(2*N+nh)+[(0,None)],method=m,options=dict(time_limit=400))
        if r.status==0:
            l=-r.ineqlin.marginals; return r.x[-1],g.L.T @ ((l[:N]-l[N:2*N])*sc),m
    return None,None,'all failed: '+r.message[:60]
def worst(g,F,Fx,Fy,it=3):
    e=np.ones(g.N); out=[]
    for k in range(it):
        C,chi,m=solve(g,F,Fx,Fy,e); out.append((None if C is None else round(C,4),m))
        if C is None: break
        en=np.sign(F*chi); en=en if np.sum(en*F*chi)*np.sign(np.sum(e*F*chi)+1e-300)>=0 else -en
        if np.all(en==e): break
        e=en
    return out
t0=time.time()
# (1) random, degree 12: same random stream as in lp_families.py 24 0 random
rng=np.random.default_rng(0); g=Grid(24)
for deg in (3,5,8,12):
    for k in range(12):
        c=(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1))*rng.choice([1.0,0.7,1.4])**np.arange(deg+1)
        if deg==12:
            F,Fx,Fy=poly(np.array(c,complex),g.z); m=np.abs(F).max(); print('random deg 12, no.',k,worst(g,F/m,Fx/m,Fy/m,2),round(time.time()-t0,1),flush=True)
# (2) lacunary, seed 1, cases 0 and 2 on a grid with n=40
rng=np.random.default_rng(1); g=Grid(40,K=60)
def expser(c,D):
    e=np.zeros(D+1,complex); e[0]=1
    for m in range(1,D+1): e[m]=sum(k*c[k]*e[m-k] for k in range(1,m+1) if c[k]!=0)/m
    return e
D=44
for k in range(4):
    if k%2==0:
        c=np.zeros(D+1,complex); amp=rng.choice([0.7,1.2,1.8])
        for n in (2,6,18): c[n]=amp*np.exp(2j*np.pi*rng.random())
        e=expser(c,D)*np.exp(2j*np.pi*rng.random()); p=np.zeros(D+2,complex); p[1:]=e/np.arange(1,D+2); p[0]=rng.choice([0,0.05,-0.2,0.5])
        F,Fx,Fy=poly(p,g.z); m=np.abs(F).max(); print('lacunary seed 1 case',k,'amp',amp,'const',p[0].real,worst(g,F/m,Fx/m,Fy/m,2),round(time.time()-t0,1),flush=True)
    else:
        for j in range(5): rng.choice([0.3,1.0,3.0]); rng.random()
