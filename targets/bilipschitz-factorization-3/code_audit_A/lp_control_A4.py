# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): control experiment. Same LP, but psi=0 and right side |rho|<=|f| (problem (A4) of the sheet,
# for which no uniform constant exists), compared with the problem of Theorem 2 for the same F.
import numpy as np, scipy.sparse as sp, sys, time
from scipy.optimize import linprog
from lp_linear_theorem import Grid, worst, poly
def solve0(g,F,Fx,Fy,rho):
    w0=g.L @ rho; N=g.N; nh=g.H.shape[1]; E=g.D.shape[0]
    sc=1/np.maximum(np.hypot(Fx,Fy),1e-9)
    Aeq=sp.diags(sc) @ sp.hstack([-sp.diags(Fx),-sp.diags(Fy),sp.csr_matrix(g.H),sp.csr_matrix((N,1))]); beq=-w0*sc
    O=sp.csr_matrix((E,N)); Oh=sp.csr_matrix((E,nh)); one=-sp.csr_matrix(np.ones((E,1))); rows=[]
    for sg in (1,-1): rows+=[sp.hstack([sg*g.D,O,Oh,one]),sp.hstack([O,sg*g.D,Oh,one])]
    c=np.zeros(2*N+nh+1); c[-1]=1
    r=linprog(c,A_ub=sp.vstack(rows).tocsr(),b_ub=np.zeros(4*E),A_eq=Aeq.tocsr(),b_eq=beq,bounds=[(None,None)]*(2*N+nh)+[(0,None)],method='highs-ipm')
    if r.status!=0: return None,None
    return r.x[-1],g.L.T @ (r.eqlin.marginals*sc)
def worst0(g,F,Fx,Fy,it=5):
    a=np.hypot(Fx,Fy); e=np.ones(g.N); out=[]
    for k in range(it):
        C,chi=solve0(g,F,Fx,Fy,e*a)
        if C is None: break
        out.append(C); en=np.sign(chi); en=en if np.sum(en*a*chi)*np.sign(np.sum(e*a*chi)+1e-300)>=0 else -en
        if np.all(en==e): break
        e=en
    return max(out) if out else np.nan
rng=np.random.default_rng(int(sys.argv[2])); g=Grid(int(sys.argv[1])); t0=time.time(); print('nodes',g.N)
for deg in (2,4,8):
    best=(-1,None)
    for start in range(2):
        c=(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1)); F,Fx,Fy=poly(c,g.z); v=worst0(g,F,Fx,Fy,3); st=0.5
        for k in range(40):
            d=c+st*(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1))*np.abs(c).max()*rng.choice([0.1,0.3,1.0]); F,Fx,Fy=poly(d,g.z); u=worst0(g,F,Fx,Fy,3)
            if u>v: c,v=d,u
            else: st=max(st*0.95,0.05)
        if v>best[0]: best=(v,c)
    F,Fx,Fy=poly(best[1],g.z); m=np.abs(F).max()
    print('deg',deg,'(A4) problem, psi=0: C=%.3f'%best[0],' Theorem 2 problem for the same F: C=%.4f'%max(worst(g,F/m,Fx/m,Fy/m,3)),round(time.time()-t0,1),flush=True)
