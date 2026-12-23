# Curated by Paata Ivanisvili
import sys, json
from fractions import Fraction as Fr
import sympy as sp
from full import nullspace_forms, beta, lp_add, lp_mul, Vx, symsum, PmQ
from cert13 import poly_xe
x,e,X=sp.symbols('x e X')
def assemble(H,K,c):
    F=nullspace_forms(H,K); L={}
    for cf,f in zip(c,F): L=lp_add(L,{k:Fr(cf)*v for k,v in f.items()})
    return F,L
def W_of(Lt):
    """Lt = (P-Q) W R  -> W as Laurent polynomial (exact division)"""
    P,Q,R=sp.symbols('P Q R')
    expr=sum(sp.Rational(v.numerator,v.denominator)*P**a*Q**b*R**c for (a,b,c),v in Lt.items())
    return sp.factor(sp.cancel(expr/((P-Q)*R))),(P,Q,R)
def analyze(H,K,c,verbose=True):
    F,L=assemble(H,K,c)
    assert symsum(Vx(L,H))=={}, "vertex sum"
    W,(P,Q,R)=W_of(L); assert sp.simplify(W-W.subs({P:Q,Q:P},simultaneous=True))==0
    b=beta(L); tot={k:v for k,v in b.items()}; tot[(H,0)]=tot.get((H,0),Fr(0))+1
    p=poly_xe(H,K,tot).as_expr()
    # normalize to integer coefficients
    pp=sp.Poly(p,x,e); den=sp.ilcm(*[sp.Rational(v).q for v in pp.coeffs()]); g=sp.igcd(*[sp.Rational(v*den) for v in pp.coeffs()])
    p=sp.expand(p*den/g)
    print("s=%d: W ="%(2*H-1),W)
    print("  P(x,e)*%s ="%sp.Rational(den,g),sp.Poly(p,x,e).as_expr())
    # shift
    for x0n in range(0,200):
        x0=sp.Rational(x0n-1,2); q=sp.Poly(sp.expand(p.subs(x,x0+X)),X,e)
        if all(v>=0 for v in q.coeffs()) and q.eval({X:0,e:0})>0: break
    print("  all coefficients of P(%s+X,e) >= 0; so positive for n >= %d"%(x0,x0n))
    for n in range(x0n):
        q=sp.Poly(p.subs(x,sp.Rational(n-1,2)),e); cnt=sp.count_roots(q,0,None) if q.degree()>0 else 0
        assert cnt==0 and q.eval(0)>0,(n,q)
        print("   n=%d: %s"%(n,q.as_expr()))
    return p
if __name__=="__main__":
    data={3:(0,None),4:(0,["1","-23/5"]),5:(0,["1","-7/2","1"]),6:(0,["2","-7/2","-1","1","-1"])}
    for H,(K,c) in data.items():
        if c is None:
            F=nullspace_forms(3,0); print("H=3 basis",[{k:str(v) for k,v in f.items()} for f in F]); continue
        analyze(H,K,c)
