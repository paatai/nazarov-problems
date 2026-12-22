# Curated by Paata Ivanisvili
# Joint SDP: null form coefficients c and SOS certificate  P_c = s0 + x s1 + e s2 + x e s3 on x>=0,e>=0  and  P_c(-1/2,e) = u0(e)+e u1(e)
import sys, json, time, itertools
from fractions import Fraction as Fr
import numpy as np, sympy as sp, cvxpy as cp
from full import nullspace_forms, beta
from cert13 import poly_xe
x,e=sp.symbols('x e')
def polys(H,K):
    F=nullspace_forms(H,K); base=poly_xe(H,K,{(H,0):Fr(1)}).as_expr()
    # poly_xe uses beta dict; need separate pieces: base alone and each null form alone
    ps=[sp.Poly(poly_xe(H,K,{(H,0):Fr(1)}).as_expr(),x,e)]
    for f in F: ps.append(sp.Poly(poly_xe(H,K,beta(f)).as_expr(),x,e))
    return F,ps
def newton(ps):
    mons=set()
    for p in ps: mons|=set(p.monoms())
    return mons
def gram_monos(mons,shift):
    """monomials m with 2m+shift in the Newton polytope (use weighted bounding: componentwise and weighted degree)"""
    imax=max(i for i,j in mons); jmax=max(j for i,j in mons); wmax=max(i+2*j for i,j in mons)
    out=[]
    for i in range(imax//2+1):
        for j in range(jmax//2+1):
            a,b=2*i+shift[0],2*j+shift[1]
            if a<=imax and b<=jmax and a+2*b<=wmax: out.append((i,j))
    # refine with convex hull of mons
    from scipy.spatial import ConvexHull
    pts=np.array(sorted(mons),float)
    try: hull=ConvexHull(pts)
    except Exception: return out
    res=[]
    for (i,j) in out:
        v=np.array([2*i+shift[0],2*j+shift[1],1.0])
        if np.all(hull.equations@v<=1e-9): res.append((i,j))
    return res
def setup(ps,scale):
    """returns blocks and linear maps, coefficient-scaled variables x=scale*x', e=scale^2 e'"""
    mons=newton(ps); blocks=[]
    for sh in ((0,0),(1,0),(0,1),(1,1)):
        g=gram_monos(mons,sh)
        if g: blocks.append((sh,g))
    # univariate at x=-1/2
    uni=[sp.Poly(p.as_expr().subs(x,-sp.Rational(1,2)),e) for p in ps]
    ud=max(q.degree() for q in uni)
    ub=[(0,list(range(ud//2+1))),(1,list(range((ud-1)//2+1)))]
    return mons,blocks,uni,ub
def solve_sdp(ps,cfix=None,scale=2.0,cbound=1e4,verbose=False):
    mons,blocks,uni,ub=setup(ps,scale); m=len(ps)-1
    keys=sorted(mons); idx={k:i for i,k in enumerate(keys)}
    S=lambda i,j: scale**(i+2*j)
    C=np.array([[float(p.coeff_monomial(x**k[0]*e**k[1]))*S(*k) for k in keys] for p in ps])     # (m+1) x N
    nrm=np.abs(C[0]).max(); C=C/nrm
    c=cp.Variable(m) if cfix is None else np.array([float(v) for v in cfix])
    t=cp.Variable(); cons=[]; expr=0
    Gs=[]
    for sh,g in blocks:
        G=cp.Variable((len(g),len(g)),PSD=False,symmetric=True); Gs.append(G); cons.append(G-t*np.eye(len(g))>>0)
        for a,(i,j) in enumerate(g):
            for b,(k,l) in enumerate(g):
                key=(i+k+sh[0],j+l+sh[1])
                if key not in idx: cons.append(G[a,b]==0); continue
                expr=expr+G[a,b]*np.eye(len(keys))[idx[key]]
    lhs=C[0]+ (c@C[1:] if m else 0)
    cons.append(expr==lhs)
    # univariate block at x=-1/2 (n=0)
    ku=max(q.degree() for q in uni); U=np.array([[float(q.coeff_monomial(e**j))*scale**(2*j) for j in range(ku+1)] for q in uni])
    ue=0
    for sh,g in ub:
        G=cp.Variable((len(g),len(g)),symmetric=True); Gs.append(G); cons.append(G-t*np.eye(len(g))>>0)
        for a,i in enumerate(g):
            for b,k in enumerate(g):
                if i+k+sh>ku: cons.append(G[a,b]==0); continue
                ue=ue+G[a,b]*np.eye(ku+1)[i+k+sh]
    cons.append(ue==U[0]+(c@U[1:] if m else 0))
    if cfix is None: cons+= [cp.abs(c)<=cbound]
    # normalization: total trace bounded so that t is meaningful
    tr=sum(cp.trace(G) for G in Gs)
    prob=cp.Problem(cp.Maximize(t),cons+[t<=1, tr<=1e6])
    prob.solve(solver=cp.CLARABEL,verbose=verbose)
    return prob.status,t.value,(c.value if cfix is None else None),[G.value for G in Gs],(blocks,ub,keys)
if __name__=="__main__":
    H,K=int(sys.argv[1]),int(sys.argv[2]); scale=float(sys.argv[3]); t0=time.time()
    F,ps=polys(H,K); print("H=%d K=%d params %d; monomials %d (%.0fs)"%(H,K,len(F),len(newton(ps)),time.time()-t0),flush=True)
    st,t,c,Gs,info=solve_sdp(ps,scale=scale)
    print("status",st,"t",t); print("c",None if c is None else ['%.5g'%v for v in c]); print("block sizes",[G.shape[0] for G in Gs])
    if c is not None: json.dump({"H":H,"K":K,"c":list(map(float,c)),"t":float(t)},open("sdp_%d_%d.json"%(H,K),"w"))
