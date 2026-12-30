# Curated by Paata Ivanisvili
import sympy as sp
# G2 identities
a,b,h=sp.symbols('a b h'); v,s=sp.Function('v')(a),sp.Function('s')(a); Bf=sp.Function('B')(a); lam=sp.Function('lam')
G1=v-(b-a)*s; G2=-lam(b)*(b-a)
along=sp.diff((G1-G2).subs(b,Bf),a).doit()
l=lam(Bf); lp=sp.Subs(sp.diff(lam(b),b),b,Bf).doit(); lpp=sp.Subs(sp.diff(lam(b),b,2),b,Bf).doit(); Bp=sp.diff(Bf,a)
print('along the curve:',sp.simplify(along-((sp.diff(v,a)+s-(Bf-a)*sp.diff(s,a)-l)-Bp*(s-l-lp*(Bf-a)))))
sig=l+lp*(Bf-a); ph=sp.sqrt(lp)*(Bf-a); e=Bp*(2*lp+lpp*(Bf-a))
print('sigma-prime:',sp.simplify(sp.diff(sig,a).doit()-(e-lp)),' sigma\'+phi\'^2-e^2/(4 lam\'):',sp.simplify(sp.diff(sig,a).doit()+sp.diff(ph,a).doit()**2-e**2/(4*lp)))
# G3(a),(c)
Q,C,bp=sp.symbols('Q C b_p',positive=True); bm=2*b-bp; N=lambda a,b:(1-a/b)*(Q-b/2)
lhs=sp.Rational(1,2)*(Q-bp/2+a/2-a/C+N(a,bm)+a*(Q-1)/bm); print('G3a:',sp.simplify(lhs-(N(a,b)+a*(Q/b-1/(2*C)-1/(2*bm)))))
print('X bound:',sp.simplify(Q-1+(1-a/b)*(1-b/2)-(N(a,b)+a*(Q-1)/b)))
B=sp.symbols('B',positive=True); ell=sp.Rational(1,2)-2*Q/B+Q*b/B**2; P=Q/B**2*(B-a)*(B-b)-(sp.Rational(1,2)-Q/B)*(b-a); print('T:',sp.simplify(P-(Q-b/2+a*ell)))
# G4
ph,q,u,P0,sg=sp.symbols('phi q u P sigma'); print('G4:',sp.expand(P0-(ph**2-u*sg)-u*(sg-2*q*ph+q**2*u)-(P0-(ph-q*u)**2)))
