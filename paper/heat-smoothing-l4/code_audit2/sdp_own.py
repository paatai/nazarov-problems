# Curated by Paata Ivanisvili
"""Numerical only (Section 1.8): largest lambda of the program of Theorem 1, from the dual side, and the best constant for one variable.
Dual: minimise sum_G y_G |G|/2 over y (one number per isomorphism class) with sum y_G = 1 and sum_G y_G M_G^{l,j} >= 0 for all blocks."""
import sys, numpy as np, scipy.sparse as sp, clarabel, time
from itertools import permutations
from math import comb, factorial, sqrt
from verify_own import graphs
from numpy.polynomial import hermite_e as H
from scipy.optimize import minimize
PR = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def kap(j, a, b, c, d):  # k13,k14,k23,k24, scaled to keep numbers moderate
    s = 0
    for r in range(j+1): q=j-r; s += (-1)**q*factorial(r)*factorial(q)*comb(a,r)*comb(d,r)*comb(b,q)*comb(c,q)
    return s
def solve(d, D):
    t0 = time.time(); seen = {}; reps = []
    perms = list(permutations(range(4)))
    for g in graphs(d, D):
        K = [[0]*4 for _ in range(4)]
        for (i,j),v in g.items(): K[i][j]=K[j][i]=v
        c = min(tuple(K[t[i]][t[j]] for i,j in PR) for t in perms)
        if c not in seen: seen[c]=len(reps); reps.append(c)
    n = len(reps)
    blocks = {}
    def idx(l,j,I):
        B = blocks.setdefault((l,j),{}); return B.setdefault(I,len(B))
    ent = {}
    for gi, c in enumerate(reps):
        K = [[0]*4 for _ in range(4)]
        for (i,j),v in zip(PR,c): K[i][j]=K[j][i]=v
        deg=[sum(r) for r in K]
        for (p,q,r,s) in ((0,1,2,3),(0,2,1,3),(0,3,2,1)):
            l=K[p][r]+K[p][s]+K[q][r]+K[q][s]; I=(deg[p],deg[q],K[p][q]); J=(deg[r],deg[s],K[r][s])
            for j in range(l//2+1):
                k=kap(j,K[p][r],K[p][s],K[q][r],K[q][s])
                if k==0: continue
                I2,J2,sg=I,J,1
                if I[0]<I[1]: I2,sg=(I[1],I[0],I[2]),sg*(-1)**j
                if J[0]<J[1]: J2,sg=(J[1],J[0],J[2]),sg*(-1)**j
                if j%2 and (I2[0]==I2[1] or J2[0]==J2[1]): continue
                x,y=idx(l,j,I2),idx(l,j,J2); x,y=min(x,y),max(x,y)
                ent[(l,j,x,y,gi)]=ent.get((l,j,x,y,gi),0)+sg*k
    # diagonal scaling of each block by the size of its diagonal entries
    rows,cols,vals,b,cones=[],[],[],[],[]
    A=[]; rows+= [0]*n; cols+=list(range(n)); vals+=[1.]*n; b=[1.]; off=1; cones.append(clarabel.ZeroConeT(1))
    offs={}
    for key,B in blocks.items():
        N=len(B); offs[key]=(off,N); off+=N*(N+1)//2; cones.append(clarabel.PSDTriangleConeT(N))
    diag={}
    for (l,j,x,y,gi),v in ent.items():
        if x==y: diag[(l,j,x)]=max(diag.get((l,j,x),0),abs(v))
    colscale=np.zeros(n)
    for (l,j,x,y,gi),v in ent.items():
        s=1/sqrt(diag.get((l,j,x),1)*diag.get((l,j,y),1)); o,N=offs[(l,j)]
        rows.append(o+y*(y+1)//2+x); cols.append(gi); vals.append(-v*s*(1 if x==y else sqrt(2)/2))
    # <M,A> with symmetric A: off-diagonal entry of the form is v/2 on both sides -> svec entry v*sqrt2/2
    b=np.concatenate([[1.],np.zeros(off-1)])
    A=sp.csc_matrix((vals,(rows,cols)),shape=(off,n)); q=np.array([sum(c)/2 for c in reps])
    st=clarabel.DefaultSettings(); st.verbose=False; st.max_iter=200; st.max_threads=1
    sol=clarabel.DefaultSolver(sp.csc_matrix((n,n)),q,A,b,cones,st).solve()
    print("window (%d,%d): classes %d, blocks %d, largest %d; status %s; largest lambda = %.6f (dual %.6f)  [%.0f s]"%(d,D,n,len(blocks),max(len(B) for B in blocks.values()),sol.status,sol.obj_val,sol.obj_val_dual,time.time()-t0),flush=True)
def onedim(d,D):
    x,w=H.hermegauss(60); w=w/w.sum(); ns=np.arange(d,D+1)
    V=np.array([H.hermeval(x,[0]*n+[1])/sqrt(float(factorial(n))) for n in ns]); LV=V*ns[:,None]
    f=lambda c:(lambda g,Lg:(w@(g**3*Lg))/(w@g**4))(c@V,c@LV)
    rng=np.random.default_rng(1); best=(9e9,None)
    for k in range(60):
        c0=rng.normal(size=len(ns))*np.exp(-0.5*np.arange(len(ns))*rng.uniform(0,2)); c0[0]=1
        r=minimize(f,c0/np.linalg.norm(c0),method='BFGS',options={'gtol':1e-11,'maxiter':5000})
        if r.fun<best[0]: best=(r.fun,r.x)
    print("   one variable: best constant found %.6f"%best[0],flush=True)
for a in sys.argv[1:]:
    d,D=map(int,a.split(',')); solve(d,D); onedim(d,D)
