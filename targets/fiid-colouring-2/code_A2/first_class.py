# Curated by Paata Ivanisvili
# Verification of the numbers in Proposition 3 of constructor_A2.md with interval arithmetic (mpmath).
# For an FIID independent set of density x in T_d the edge-vertex entropy inequality (d/2)H(edge) >= (d-1)H(vertex) gives
#   f_d(x) = (d/2)(-2x log x-(1-2x)log(1-2x)) + (d-1)(x log x+(1-x)log(1-x)) >= 0.
# f_d is concave on (0,1/2), f_d(0)=0, f_d'(0+)=+oo, f_d(1/2)<0 (see the report). So f_d(beta)<0 implies x<beta.
# The average degree of the rest is g(x)=d(1-2x)/(1-x), which is decreasing in x; so it is larger than g(beta).
from mpmath import iv
iv.prec=80
BETA={5:"0.38869",7:"0.33944",8:"0.32002",9:"0.30310",10:"0.28821",11:"0.27497",12:"0.26311",13:"0.25241"}
DEG={5:"1.820",7:"3.402",8:"4.234",9:"5.085",10:"5.950",11:"6.828",12:"7.715",13:"8.610"}
def f(d,x): return iv.mpf(d)/2*(-2*x*iv.log(x)-(1-2*x)*iv.log(1-2*x))+(d-1)*(x*iv.log(x)+(1-x)*iv.log(1-x))
print("Curated by Paata Ivanisvili"); ok=True
for d in BETA:
    b=iv.mpf(BETA[d]); v=f(d,b); g=iv.mpf(d)*(1-2*b)/(1-b); half=(1-iv.mpf(d)/2)*iv.log(iv.mpf(2)); c=v.b<0 and g.a>iv.mpf(DEG[d]).b and half.b<0; ok&=c
    print("d=%2d: f_d(%s) < 0: %s   g(%s) > %s: %s"%(d,BETA[d],v.b<0,BETA[d],DEG[d],g.a>iv.mpf(DEG[d]).b))
print("RESULT:", "verified" if ok else "NOT verified")
