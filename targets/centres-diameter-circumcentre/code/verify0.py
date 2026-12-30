# Curated by Paata Ivanisvili
"""RIGOROUS verification of a certificate of type M0 (see constructor_A_part2.md).  Independent of the SDP code: reads the Gram matrices and multipliers (binary floating point
numbers = exact rationals), recomputes the identity  M-h = S+G+L-F+r  in Q[u,h,t,s] with exact rational arithmetic, proves that the Gram matrices are positive definite
(Cholesky in ball arithmetic), and returns M + sum |coefficients of r|, an upper bound for |g-o|/R for all convex bodies in R^d with diam^2 <= 2(1+delta)R^2."""
import numpy as np, sys, flint
from flint import fmpq, arb, fmpq_mpoly_ctx, Ordering
flint.ctx.prec=160
ctx=fmpq_mpoly_ctx.get(('u','h','t','s'),Ordering.lex) if hasattr(fmpq_mpoly_ctx,'get') else None
u,h,t,s=ctx.gens(); one=ctx.constant(1)
YY=1-u-h*h; YQ=t-h*s; QQ=1-s*s; DET=YY*QQ-YQ*YQ
def q(x): a,b=float(x).as_integer_ratio(); return fmpq(a,b)
def posdef(Q):
    """proves Q+shift*I > 0; returns the shift (0 if possible)"""
    n=len(Q); lam=np.linalg.eigvalsh(Q)[0]; sh=0.0 if lam>1e-13 else float(-lam*1.5+1e-12)
    for att in range(4):
        L=[[arb(0)]*n for _ in range(n)]; ok=True
        for j in range(n):
            d=arb(q(Q[j,j]))+arb(q(sh))
            for k in range(j): d-=L[j][k]*L[j][k]
            if not (d>0): ok=False; break
            r=d.sqrt(); L[j][j]=r
            for i in range(j+1,n):
                c=arb(q(Q[i,j]))
                for k in range(j): c-=L[i][k]*L[j][k]
                L[i][j]=c/r
        if ok: return sh
        sh=max(sh*4,1e-11)
    raise ValueError("not positive definite")
def poly(D):   # D: dict exps(u,h,t,s) -> coefficient (float)
    return ctx.from_dict({k:q(v) for k,v in D.items() if v!=0})
def quad(items,Q,W,sh):
    """sum_ij (Q+sh I)_ij m_i m_j W[type_i,type_j]"""
    acc={}
    n=len(items)
    for i in range(n):
        ti,mi=items[i]
        for j in range(i,n):
            tj,mj=items[j]; c=q(Q[i,j]) if i==j else 2*q(Q[i,j])
            if i==j: c+=q(sh)
            if c==0: continue
            key=(ti,tj) if (ti,tj) in W else (tj,ti); k=tuple(a+b for a,b in zip(mi,mj)); d=acc.setdefault(key,{}); d[k]=d.get(k,fmpq(0))+c
    P=ctx.constant(0)
    for key,d in acc.items(): P+=ctx.from_dict({k:v for k,v in d.items() if v!=0})*W[key]
    return P
def field(P,d):   # G = d P + <grad_x P, x-p>;  dP/drho = -dP/du, rho = 1-u
    return d*P-2*P.derivative(0)*(1-u-t)+P.derivative(1)*(h-s)+P.derivative(2)*(t-1)
def verify(c):
    """c: dict(d, delta=(num,den), M, blocks=[(role,loc,items,Q)], free=[(name,dict)])"""
    d=c['d']; dl=fmpq(*c['delta']); LT=t+dl+u*fmpq(1,2); loc={'1':one,'u':u,'LT':LT}
    W={('1','1'):one,('Y','Y'):YY,('Y','Q'):YQ,('Q','Q'):QQ,('A','A'):DET}
    WL={('d','d'):dl-s*s,('d','Y'):-s*YQ,('Y','Y'):dl*YY-YQ*YQ}      # delta<u_i,u_j>-(u_i.p)(u_j.p), u in {f v, f x'}
    tot=ctx.constant(0); maxsh=0.0
    for role,lo,items,Q in c['blocks']:
        Q=(Q+Q.T)/2; sh=posdef(Q); maxsh=max(maxsh,sh)
        if role in ('S','P'):
            P=quad(items,Q,W,sh)*loc[lo]; tot+=P if role=='S' else field(P,d)
        elif role=='L': tot+=quad(items,Q,WL,sh)
        elif role=='Li': tot+=quad([('1',m) for _,m in items],Q,{('1','1'):one},sh)*((d-2)*dl*YY-DET)
        elif role=='Lt': tot+=quad([('1',m) for _,m in items],Q,{('1','1'):one},sh)*((d-1)*dl-QQ)
        else: raise ValueError(role)
    F={'t':t,'s':s,'k1':s*(t-s*h),'k2':s*s*(t-s*h),'k3':s*s*s*(t-s*h)}
    for name,D in c['free']: tot-=poly(D)*F[name]
    r=q(c['M'])-h-tot
    err=sum((abs(v) for v in r.to_dict().values()),fmpq(0))
    return q(c['M'])+err, float(err.p)/float(err.q) if hasattr(err,'p') else float(err), maxsh
