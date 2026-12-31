# Curated by Paata Ivanisvili
# FINITE_LEVELS, Remark (c): best cubic field for L levels merging to one point (Jordan block), p = 4, C = 0, sums of squares relaxation; the scale rho replaces u_k by u_k/rho^k (same problem, other conditioning); also min of q in Theorem 2
import numpy as np, cvxpy as cp, itertools, sys, mpmath as mp
from collections import defaultdict
def val(L,rho=1.):
    mon=list(itertools.combinations_with_replacement(range(L),3)); idx={(k,m):i for i,(k,m) in enumerate(itertools.product(range(L),mon))}; g=cp.Variable(len(idx)); c=cp.Variable()
    bi=defaultdict(lambda:defaultdict(float)); qu=defaultdict(lambda:defaultdict(float))       # polynomial coefficient -> {variable: number}, key 'c0' = constant, 'c' = c
    bi[((0,0),(0,0))]['c0']+=3                         # 3 u0^2 e0^2
    for (k,m),i in idx.items():
        for j in range(3):
            rest=tuple(m[:j]+m[j+1:]); bi[(rest,tuple(sorted((k,m[j]))))][i]-=1     # - e_k e_{m_j} u_rest
        qu[tuple(sorted(m+(k,)))][i]+=1
        if k+1<L: qu[tuple(sorted(m+(k+1,)))][i]+=rho
    qu[(0,0,0,0)]['c']-=1
    P=cp.Variable((L*L,L*L),PSD=True); B=list(itertools.combinations_with_replacement(range(L),2)); R=cp.Variable((len(B),len(B)),PSD=True)
    GP=defaultdict(list); GR=defaultdict(list)
    for (a,b),(a2,b2) in itertools.product(itertools.product(range(L),repeat=2),repeat=2): GP[(tuple(sorted((a,a2))),tuple(sorted((b,b2))))].append((a*L+b,a2*L+b2))
    for i,j in itertools.product(range(len(B)),repeat=2): GR[tuple(sorted(B[i]+B[j]))].append((i,j))
    lin=lambda d: sum(v*(1 if k=='c0' else c if k=='c' else g[k]) for k,v in d.items()) if d else 0
    con=[sum(P[i,j] for i,j in GP[k])==lin(bi.get(k,{})) for k in GP]+[sum(R[i,j] for i,j in GR[k])==lin(qu.get(k,{})) for k in GR]
    pr=cp.Problem(cp.Maximize(c),con); pr.solve(solver=cp.CLARABEL,tol_gap_abs=1e-9,tol_gap_rel=1e-9,tol_feas=1e-9,max_iter=300); return pr.status,c.value
s3=mp.sqrt(3); x=(1+s3)/4; y=1-x*x; q=lambda t:y+y*t+(y-2*y*y/(3*x*x))*t**2+(y**3-y*y)/(3*x**4)*t**3+(y**3/(3*x**4)-y**4/(9*x**6))*t**4
t0=mp.findroot(mp.diff_fun(q) if hasattr(mp,'diff_fun') else (lambda t:mp.diff(q,t)),-.62); print("q: min %s at %s; F(.62) = %s"%(mp.nstr(q(t0),8),mp.nstr(t0,6),mp.nstr(q(mp.mpf('-.62')),8)))
for a in sys.argv[1:]:          # use: 2,1 3,1 4,1 5,.5 6,.5 7,.6 8,.6 (one per run)
    L,rho=a.split(","); print("L",L,"scale",rho,*val(int(L),float(rho)),flush=True)
