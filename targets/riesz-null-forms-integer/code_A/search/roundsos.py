# Curated by Paata Ivanisvili
# exact rational SOS certificate for P(x0+X,e) on X>=0,e>=0
import sys, json
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from sostail import getP, tail, x, e, X
def ldl_ok(M):
    n=len(M); A=[r[:] for r in M]; piv=[]
    for i in range(n):
        if A[i][i]<=0: return False,piv
        piv.append(A[i][i])
        for j in range(i+1,n):
            f=A[j][i]/A[i][i]
            for k in range(i,n): A[j][k]-=f*A[i][k]
    return True,piv
def certify(p,x0,scale,D=10**8):
    st,t,Gs,blocks,keys,q,nrm=tail(p,x0,scale); print("sdp",st,"t",t)
    sc=Fr(scale).limit_denominator(1000)
    # exact normalization: use nrm rational = max |coeff*scale^w| computed exactly
    exact={k:Fr(sp.Rational(q.coeff_monomial(X**k[0]*e**k[1])).p,sp.Rational(q.coeff_monomial(X**k[0]*e**k[1])).q) for k in keys}
    nr=max(abs(v)*sc**(k[0]+2*k[1]) for k,v in exact.items())
    # rounded scaled Gram matrices
    R=[]
    for (sh,g),G in zip(blocks,Gs): R.append([[Fr(int(round(float(G[a][b])*D)),D) for b in range(len(g))] for a in range(len(g))])
    for M in R:
        n=len(M)
        for a in range(n):
            for b in range(a): M[b][a]=M[a][b]
    # exact correction per monomial key, in scaled coordinates: sum over blocks of entries (i+k+sh0,j+l+sh1) = coeff*scale^w/nr
    groups={}
    for bi,((sh,g),M) in enumerate(zip(blocks,R)):
        for a,(i,j) in enumerate(g):
            for b,(k,l) in enumerate(g):
                groups.setdefault((i+k+sh[0],j+l+sh[1]),[]).append((bi,a,b))
    for key,ent in groups.items():
        tgt=exact.get(key,Fr(0))*sc**(key[0]+2*key[1])/nr
        cur=sum(R[bi][a][b] for bi,a,b in ent); r=(tgt-cur)/len(ent)
        for bi,a,b in ent: R[bi][a][b]+=r
    for M in R:
        n=len(M)
        for a in range(n):
            for b in range(a): assert M[a][b]==M[b][a]
    ok=[ldl_ok(M) for M in R]; print("PD:",[o[0] for o in ok],"min pivots",[float(min(o[1])) if o[1] else None for o in ok])
    return R,blocks,sc,nr,all(o[0] for o in ok)
def verify(p,x0,R,blocks,sc,nr):
    """exact identity P(x0+X,e) = nr * sum_sh X^sh0 e^sh1 v^T R v with v = scaled monomials (X/sc)^i (e/sc^2)^j"""
    tot=0
    for (sh,g),M in zip(blocks,R):
        for a,(i,j) in enumerate(g):
            for b,(k,l) in enumerate(g):
                if M[a][b]==0: continue
                pw=(i+k+sh[0])+2*(j+l+sh[1])
                tot+=sp.Rational(M[a][b].numerator,M[a][b].denominator)/sp.Rational(sc.numerator,sc.denominator)**pw*X**(i+k+sh[0])*e**(j+l+sh[1])
    lhs=sp.expand(p.as_expr().subs(x,x0+X)); return sp.expand(lhs-sp.Rational(nr.numerator,nr.denominator)*tot)==0
if __name__=="__main__":
    c=["0","5/2","-57/4","67/2","-124/3","557/20","27","-55","71/3","229/10","-887/30","377/5","-422/5"]
    p=getP(7,1,c)
    for x0,scale in ((2,4.0),(4,4.0),(7,8.0)):
        R,bl,sc,nr,ok=certify(p,sp.Rational(x0),scale); print("x0",x0,"PD",ok,"identity",verify(p,sp.Rational(x0),R,bl,sc,nr),flush=True)
        if ok: break
    for n in range(0,2*x0+1):
        q=sp.Poly(p.as_expr().subs(x,sp.Rational(n-1,2)),e); print(" n=%d roots on [0,inf): %d, value at 0: %s"%(n,sp.count_roots(q,0,None),q.eval(0)))
    json.dump({"H":7,"K":1,"c":c,"x0":x0,"scale":str(sc),"nr":str(nr),"blocks":[[list(sh),[list(m) for m in g]] for sh,g in bl],"G":[[[str(v) for v in r] for r in M] for M in R]},open("sos13.json","w"))
