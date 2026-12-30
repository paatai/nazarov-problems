# Curated by Paata Ivanisvili
"""Rigorous check (ball arithmetic) of the inequality (5.6) in constructor_A_part4.md, Lemma 25:
 min(b1*I(3/2,dl)+b2*I(3rho/2,-dl), b2*I(3/2,dl)+b1*I(3rho/2,-dl)) > (4/3)*1.001*eps*w0  for 0<rho<=1, |dl|<=w0,
 eps=0.357rho+0.345rho^2, w0=1.0001(eps/0.34)^(1/2), X=24(1+rho), I(a,d)=int_{w1}^X (1+(x+d)/a)^(-3)(0.3138x^2-eps)dx, w1=(eps/0.3138)^(1/2).
I increases in a and X and decreases in d and eps; so boxes in (rho,dl) are enough."""
from flint import arb,ctx
ctx.prec=80
Q=lambda s:arb(s)
def F(x,A): return (x+A).log()+2*A/(x+A)-A*A/(2*(x+A)**2)
def I(a,d,eps,X): w=(eps/Q("0.3138")).sqrt(); A=a+d; return a**3*(Q("0.3138")*(F(X,A)-F(w,A))-eps/2*(1/(w+A)**2-1/(X+A)**2))
b1,b2=Q("0.3374"),Q("0.5619"); worst=None; n=0
E=lambda r:Q("0.357")*r+Q("0.345")*r*r
W=lambda r:Q("1.0001")*(E(r)/Q("0.34")).sqrt()
# rho<=1/2: only the term with a=3/2, d=w0
e=E(arb(1)/2); assert b1*I(Q("1.5"),W(arb(1)/2),e,arb(24))>Q("4.004")/3*e*W(arb(1)/2)
m=40; k=60
for i in range(m):
    r0=arb(1)/2+arb(i)/(2*m); r1=arb(1)/2+arb(i+1)/(2*m); e=E(r1); w=W(r1); rhs=Q("4.004")/3*e*w
    for j in range(-k,k):
        d0=w*j/k; d1=w*(j+1)/k                      # dl in [d0,d1]
        R=I(Q("1.5"),d1,e,24*(1+r0)); L=I(Q("1.5")*r0,-d0,e,24*(1+r0)); q=min((b1*R+b2*L)/rhs,(b2*R+b1*L)/rhs,key=lambda z:float(z.lower())); n+=1
        assert q>1,(float(r0),float(d0)); worst=float(q.lower()) if worst is None else min(worst,float(q.lower()))
print("Lemma 25, inequality (5.6): verified, %d boxes, smallest quotient %.3f"%(n,worst))
