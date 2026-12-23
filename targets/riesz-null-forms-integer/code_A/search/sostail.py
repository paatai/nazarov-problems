# Curated by Paata Ivanisvili
# SOS certificate for a fixed rational P(x,e) on x>=x0, e>=0:  P(x0+X,e)=s0+X s1+e s2+X e s3
import sys, json
from fractions import Fraction as Fr
import numpy as np, sympy as sp, cvxpy as cp
from sosjoint import gram_monos
from certs import assemble, symsum, Vx, beta
from cert13 import poly_xe
x,e,X=sp.symbols('x e X')
def getP(H,K,c):
    F,L=assemble(H,K,c); assert symsum(Vx(L,H))=={}
    tot=dict(beta(L)); tot[(H,0)]=tot.get((H,0),Fr(0))+1
    return sp.Poly(poly_xe(H,K,tot).as_expr(),x,e)
def tail(p,x0,scale,tmax=1):
    q=sp.Poly(sp.expand(p.as_expr().subs(x,x0+X)),X,e); mons=set(q.monoms()); keys=sorted(mons); idx={k:i for i,k in enumerate(keys)}
    S=lambda k: scale**(k[0]+2*k[1]); C=np.array([float(q.coeff_monomial(X**k[0]*e**k[1]))*S(k) for k in keys]); nrm=np.abs(C).max(); C=C/nrm
    blocks=[(sh,gram_monos(mons,sh)) for sh in ((0,0),(1,0),(0,1),(1,1))]; t=cp.Variable(); cons=[t<=tmax]; expr=0; Gs=[]
    for sh,g in blocks:
        G=cp.Variable((len(g),len(g)),symmetric=True); Gs.append(G); cons.append(G-t*np.eye(len(g))>>0)
        for a,(i,j) in enumerate(g):
            for b,(k,l) in enumerate(g):
                key=(i+k+sh[0],j+l+sh[1])
                if key not in idx: cons.append(G[a,b]==0); continue
                expr=expr+G[a,b]*np.eye(len(keys))[idx[key]]
    cons.append(expr==C); prob=cp.Problem(cp.Maximize(t),cons); prob.solve(solver=cp.CLARABEL)
    return prob.status,t.value,[G.value for G in Gs],blocks,keys,q,nrm
if __name__=="__main__":
    c=["0","5/2","-57/4","67/2","-124/3","557/20","27","-55","71/3","229/10","-887/30","377/5","-422/5"]
    p=getP(7,1,c)
    for x0 in (2,4,7,10,15):
        for sc in (2.0,4.0,8.0):
            st,t,Gs,bl,keys,q,nrm=tail(p,x0,sc); print("x0=%s scale %s: %s t=%.3g sizes %s"%(x0,sc,st,t,[len(g) for _,g in bl]),flush=True)
