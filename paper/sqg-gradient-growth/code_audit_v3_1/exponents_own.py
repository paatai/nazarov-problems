# Curated by Paata Ivanisvili
# Paper audit v3_1: every comparison of powers of kappa in Sections 5-7 of main.tex (version 3, draft 1),
# written down from the text of the paper. Exact arithmetic. X << Y means exponent(X) > exponent(Y).
from fractions import Fraction as F
class E:                                   # exponent p + q*eps
    def __init__(s,p,q=0): s.p,s.q=F(p),F(q)
    def __mul__(s,o): return E(s.p+o.p,s.q+o.q)
    def __truediv__(s,o): return E(s.p-o.p,s.q-o.q)
    def __pow__(s,n): return E(s.p*F(n),s.q*F(n))
    def at(s,e): return s.p+s.q*e
one=E(0); kap=E(1); b=E(F(3,7),10); Y0=b; ke=E(0,1); Y=b/ke; rho=E(F(2,9)); l=E(F(4,21)); om=E(F(2,7),1)
RT=b/kap; a2=E(F(1,7),-16); dA=E(F(1,7),-18); e1=F(1,140)
L=[]                                       # (place, small, large)
def ll(place,x,y): L.append((place,x,y))
# (5.2)
for n,x,y in [('Y0<<Y',Y0,Y),('Y<<rho',Y,rho),('rho<<l',rho,l),('l<<1',l,one),('b<<l^2',b,l**2),('rho Y<<b',rho*Y,b)]: ll('(5.2) '+n,x,y)
# Section 5
ll('L5.3 L b^(1/3)<=k^(1/8)',b**F(1,3),E(F(1,8)))
ll('L5.2 kL<<b',kap,b)
# Section 6
ll('L6.3 b^2 l^-3<=k^(1/5)',b**2/l**3,E(F(1,5))); ll('L6.3 b<=k^(1/5)',b,E(F(1,5)))
ll('L6.4 bL^3<<l^2 (a>=bL^3)',b,l**2); ll('C6.5 a2>=bL^3',b,a2); ll('C6.5 a2<<1',a2,one); ll('C6.5 Y0<<l',Y0,l)
for n,x in [('kL/Y',kap/Y),('b^3/rho^3',b**3/rho**3),('k/rho',kap/rho),('rho^2',rho**2),('rho b^2/l^4',rho*b**2/l**4),('rho b^2/l^3',rho*b**2/l**3),
            ('rho k b/l^3',rho*kap*b/l**3),('rho k om/l^2',rho*kap*om/l**2),('rho b',rho*b),('k/Y in (ii)',kap/Y)]: ll('L6.6(i,ii) '+n+'<<om',x,om)
G=ke*0 if False else E(F(1,6))*om
for n,x in [('k/Y^2',kap/Y**2),('b^3/rho^4',b**3/rho**4),('k/rho^2',kap/rho**2),('b^2/l^4',b**2/l**4),('b^3/l^4',b**3/l**4),('k b/l^3',kap*b/l**3),
            ('k om/l^2',kap*om/l**2),('b',b),('rho',rho)]: ll('L6.6(iii) Y*'+n+'<=k^(1/6)om',Y*x,G)
ll('L6.7 l<<d_A',l,dA); ll('L6.7 l<<a2',l,a2); ll('L6.7 a=bL^3<<k^(2eps)d_A',b,ke**2*dA); ll('L6.7 rho Y<<b',rho*Y,b); ll('L6.7 bL/d_A<<1',b,dA)
for n,x in [('k/b',kap/b),('k',kap),('b^2/l^3',b**2/l**3),('b',b)]: ll('L6.7(i) '+n+'<<om',x,om)
for n,x in [('src k^eps om',ke*om),('src b^2/rho^2',b**2/rho**2),('src k^(1/5)b/rho',E(F(1,5))*b/rho),('k/b',kap/b),('b^3/rho^3',b**3/rho**3),('k/Y',kap/Y),
            ('b^2/l^2',b**2/l**2),('k b/l^2',kap*b/l**2),('k om/l',kap*om/l),('b/d_A',b/dA)]: ll('L6.7(ii) '+n+'<<om',x,om)
ll('L6.7(iii) om<<k^eps',om,ke); ll('L6.7(iii) (b/Y)^3<<k^eps',(b/Y)**3,ke); ll('L6.7(iii) kY^2<<bY0^2',kap*Y**2,b**3)
# Section 7
ll('L7.1 om<<1/L^2',om,one); ll('L7.1 kY^2<<b^3',kap*Y**2,b**3); ll('L7.1 kY<<b^2',kap*Y,b**2)
ll('P7.2 k/Y<=k^eps',kap/Y,ke); ll('P7.2 Y<<b/om',Y,b/om)
S=ke**2*b*rho*kap**2                       # Sigma(T); Sigma(t)=S*R(T)/R(t)
ll('P7.3 k^-eps om^2 rho b k Y<=k^(5eps)S',om**2*rho*b*kap*Y/ke,ke**5*S)
ll('P7.3 k^-eps rho Y^3 (k om)^2/(k b)<=k^(5eps)S',rho*Y**3*(kap*om)**2/(kap*b)/ke,ke**5*S)
ll('P7.3 h-term: k^-eps om^2 rho b k^2 R_T<=k^(5eps)S',om**2*rho*b*kap**2*RT/ke,ke**5*S)
ll('P7.3 feedback<=k^(1/5)',rho*kap*Y0**2/Y**4,E(F(1,5))); ll('P7.3 R_T^(1/2)<<Y^(-7/2)',RT**F(1,2),Y**F(-7,2))
ll('P7.3 alpha_0<=k^-2',Y0**2/kap**2/ke**2,kap**-2)
bad=0
for n,x,y in L:
    d0,d1=x.at(0)-y.at(0),x.at(e1)-y.at(e1); ok=d0>=0 and d1>0; bad+=not ok
    print(('ok  ' if ok else 'BAD '),n.ljust(52),'%8.4f %8.4f'%(d0,d1))
print('comparisons:',len(L),' bad:',bad,'   (difference of exponents at eps=0 and eps=1/140)')
# equalities printed in the paper
eq=[('kappa<=b^2 at eps=1/140 (equality)',(b**2).at(e1),F(1)),
 ('b^3k^2 at eps=1/140 = 7/2',(b**3*kap**2).at(e1),F(7,2)),
 ('rho b^2 l^-4 = 20/63+20eps',(rho*b**2/l**4).p,F(20,63)),('Y b^2 l^-4 = 11/21+29eps',(Y*b**2/l**4).p,F(11,21)),('its eps part',(Y*b**2/l**4).q,F(29)),
 ('k/Y = 4/7-9eps',(kap/Y).p,F(4,7)),('k/Y eps',(kap/Y).q,F(-9)),('k^(1/6)om = 19/42+eps',G.p,F(19,42)),
 ('b/d_A = 2/7+28eps',(b/dA).p,F(2,7)),('b/d_A eps',(b/dA).q,F(28)),('b^2/l^3 = 2/7+20eps',(b**2/l**3).p,F(2,7)),
 ('size 1: k^(9eps)',(rho*Y**3*(kap*om)**2/(kap*b)/(b*rho*kap**2)).q,F(9)),('size 1: const',(rho*Y**3*(kap*om)**2/(kap*b)/(b*rho*kap**2)).p,F(0)),
 ('size 2: k^(10eps)',(om**2*rho*b*kap*Y/ke/(b*rho*kap**2)).q,F(10)),('size 2: const',(om**2*rho*b*kap*Y/ke/(b*rho*kap**2)).p,F(0)),
 ('size 3: k^(11eps)R_T',(om**2*rho*b*kap**2*RT**2/ke/(b*rho*kap**2*RT)).q,F(11)),('size 3: const',(om**2*rho*b*kap**2*RT**2/ke/(b*rho*kap**2*RT)).p,F(0)),
 ('feedback 23/63-16eps',(rho*kap*Y0**2/Y**4).p,F(23,63)),('feedback eps',(rho*kap*Y0**2/Y**4).q,F(-16)),
 ('Y^-3 b Y0^2 = k^(3eps)',(b*Y0**2/Y**3).q,F(3)),('k b/Y = k^(1+eps)',(kap*b/Y).q,F(1))]
for n,x,y in eq: print('equality',n.ljust(40),x==y); assert x==y
# the two non-linear inequalities, on a grid and by hand: (4/7-10e)(1+e) <= 4/7-(66/7)e
for i in range(0,1001):
    e=F(i,140000); s=(F(4,7)-10*e)*(1+e)
    assert s<=F(4,7)-F(66,7)*e and s<=F(4,7)-9*e
    assert -F(4,21)+s<=F(8,21)-9*e                             # Cor 6.5(a): d_A >= c k^(8/21-9e)
    assert -F(3,7)-9*e+s<=F(1,7)-9*e-F(66,7)*e                 # Cor 6.5(b)
    assert F(1,7)-9*e-F(66,7)*e<=F(1,7)-18*e                   # >= k^(-2e) a_2 and d_A >= k^(1/7-18e)
print('non-linear inequalities: ok')
# Section 1.6: second front. b=k^beta, e^(lambda T)=b/k. Its fluid is at the height e^(-lambda T)/b above O.
for beta in (F(1,4),F(3,10),F(1,3),F(2,5),F(3,7)):
    height=1-2*beta                        # exponent of e^(-lambda T)/b
    print('beta=%s: gradient exponent %s; second front above the scale b: %s'%(beta,1-beta,height<=beta))
