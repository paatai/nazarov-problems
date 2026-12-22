# Curated by Paata Ivanisvili
import json, sympy as sp
from fractions import Fraction as Fr
import flint
from full import Lbasis, nullspace_forms, lp_add, lp_mul, Vx, symsum, beta, PmQ, D as Dpoly
from cert13 import poly_xe
P,Q,R,x,e=sp.symbols('P Q R x e')
DATA={5:(3,0,["-3/2"]),7:(4,0,["1","-23/5"]),9:(5,0,["1","-7/2","1"]),11:(6,0,["2","-7/2","-1","1","-1"]),13:(7,1,["0","5/2","-57/4","67/2","-124/3","557/20","27","-55","71/3","229/10","-887/30","377/5","-422/5"])}
def tosym(L): return sum(sp.Rational(v.numerator,v.denominator)*P**a*Q**b*R**c for (a,b,c),v in L.items())
def decompose(L,H,K):
    """write L (PQR)^H = (P-Q) R sum_k (D/(PQR))^k W_k; find W_k (exact linear solve over the Lbasis spanning set), require W_k(1,0,1)=0"""
    B=Lbasis(H,K); keys=sorted(set(k for _,l,_ in B for k in l)|set(L)); M=flint.fmpq_mat(len(keys)+K+1,len(B)+1)
    for j,(lab,l,g) in enumerate(B):
        for k,v in l.items(): M[keys.index(k),j]=flint.fmpq(v)
        M[len(keys)+lab[0],j]=flint.fmpq(g)
    for k,v in L.items(): M[keys.index(k),len(B)]=flint.fmpq(v.numerator,v.denominator)
    R_,rank=M.rref(); sol=[Fr(0)]*len(B)
    for i in range(rank):
        piv=[j for j in range(len(B)+1) if R_[i,j]!=0][0]
        assert piv<len(B),"no solution"
        sol[piv]=Fr(int(R_[i,len(B)].p),int(R_[i,len(B)].q))
    W=[0]*(K+1)
    for c,(lab,l,g) in zip(sol,B):
        if c==0: continue
        k,i,j,cc=lab; m=(P**i*Q**j+P**j*Q**i)*R**cc if i!=j else P**i*Q**i*R**cc
        W[k]+=sp.Rational(c.numerator,c.denominator)*m
    W=[sp.expand(w) for w in W]
    Dd=P**2+Q**2+R**2-2*P*Q-2*Q*R-2*R*P
    chk=sp.expand((tosym(L)-(P-Q)*R*sum((Dd/(P*Q*R))**k*W[k] for k in range(K+1)))*(P*Q*R)**K)
    assert sp.simplify(chk)==0; assert all(w.subs({P:1,Q:0,R:1})==0 for w in W)
    return W
import sys
if __name__!="__main__": DATA_ITEMS={}
else: DATA_ITEMS=DATA
out={}
for s,(H,K,c) in DATA_ITEMS.items():
    F=nullspace_forms(H,K); L={}
    for cf,f in zip(c,F): L=lp_add(L,{k:Fr(cf)*v for k,v in f.items()})
    assert symsum(Vx(L,H))=={}
    assert all(L.get((b,a,cc),0)==-v for (a,b,cc),v in L.items())
    W=decompose(L,H,K); tot=dict(beta(L)); tot[(H,0)]=tot.get((H,0),Fr(0))+1
    p=sp.Poly(poly_xe(H,K,tot).as_expr(),x,e)
    out[s]={"H":H,"K":K,"L":[[a,b,cc,str(v)] for (a,b,cc),v in sorted(L.items())],"W":[str(sp.factor(w)) for w in W],"beta_total":{"%d,%d"%k:str(v) for k,v in tot.items()},"P":str(p.as_expr())}
    print("s=%d K=%d"%(s,K)); [print("   W_%d ="%k,sp.factor(w)) for k,w in enumerate(W)]; print("   P =",sp.factor(p.as_expr()) if s<13 else str(p.as_expr())[:150]+" ...",flush=True)
if __name__=="__main__": json.dump(out,open("forms.json","w"),indent=1)
