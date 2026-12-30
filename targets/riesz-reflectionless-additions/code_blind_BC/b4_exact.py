# Curated by Paata Ivanisvili
# Exact arithmetic for B4 and for the positivity condition used in B1 (d <= 19).
# W(x,eta) = prod_{k=1}^4 (x+k+i eta) * prod_{k=0}^4 (x+19/4+k - i eta);  claim: Re W > 0 for all real x >= 0, eta real.
import sympy as sp
x,u,h=sp.symbols('x u h')
I=sp.I
W=1
for k in range(1,5): W=sp.expand(W*(x+k+I*h))
for k in range(0,5): W=sp.expand(W*(4*x+19+4*k-4*I*h))      # 4^5 times the factor
W=sp.expand(W)
re=sp.expand((W+W.subs(I,-I))/2)
re=sp.expand(sp.re(sp.expand(W.subs({x:sp.Symbol('X',real=True),h:sp.Symbol('H',real=True)}))))
X=sp.Symbol('X',real=True);H=sp.Symbol('H',real=True)
P=sp.Poly(re,H)
assert all(m[0]%2==0 for m in P.monoms())
R=sum(c*u**(m[0]//2) for m,c in zip(P.monoms(),P.coeffs()))
R=sp.Poly(sp.expand(R),X,u)
print("4^5 Re W as polynomial in X, u=eta^2:")
for j in range(sp.degree(R.as_expr(),X),-1,-1):
    print("  X^%d:"%j, sp.Poly(R.as_expr(),X).coeff_monomial(X**j))
q0=sp.Poly(R.as_expr().subs(X,0),u)
print("q0(u) =",q0.as_expr())
print("disc sign/ number of real roots of q0 in [0,oo):",sp.Poly(q0,u).count_roots(0,None)," total real roots:",q0.count_roots())
for j in range(1,sp.degree(R.as_expr(),X)+1):
    c=sp.Poly(sp.Poly(R.as_expr(),X).coeff_monomial(X**j),u)
    print("coefficient of X^%d: degree %d, real roots in [0,oo): %s, value at 0: %s, leading: %s"%(j,c.degree(),c.count_roots(0,None) if c.degree()>0 else 0,c.eval(0),c.LC()))
# d=20, s=11 (sigma=tau=5), l=0, eta=3
Z=1
for k in range(0,5): Z=sp.expand(Z*(k+3*I)*(5+k-3*I))
print("d=20,s=11,l=0,eta=3: exp(i Theta)*positive =",Z)
