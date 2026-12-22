# Curated by Paata Ivanisvili
# Paper audit v3_1, new version (exponents below 2/3): all comparisons of powers of kappa, written down from the text of
# targets/sqg-gradient-growth-4/proof_A.tex, Sections 5-7. Exact arithmetic; 0 < eps <= 1/500.
from fractions import Fraction as F
class E:
    def __init__(s,p,q=0): s.p,s.q=F(p),F(q)
    def __mul__(s,o): return E(s.p+o.p,s.q+o.q)
    def __truediv__(s,o): return E(s.p-o.p,s.q-o.q)
    def __pow__(s,n): return E(s.p*F(n),s.q*F(n))
    def at(s,e): return s.p+s.q*e
one=E(0); kap=E(1); ke=E(0,1); b=E(F(1,3),10); Y0=b; Y=b/ke; rho=E(F(1,5)); om=E(F(1,3),1); RT=b/kap; dA=E(F(1,3),-18); e1=F(1,500)
L=[]
def ll(n,x,y): L.append((n,x,y))
for n,x,y in [('k<<b^2',kap,b**2),('Y0<<Y',Y0,Y),('Y<<rho',Y,rho),('b<<om',b,om),('b^3<<k (used in L5.1, P5.4)',b**3,kap),('k<<b^2 (kL^2<=b^2)',kap,b**2)]: ll('5.1 '+n,x,y)
for n,x,y in [('k/b<=k^(1/5)',kap/b,E(F(1,5))),('b<=k^(1/5)',b,E(F(1,5))),('b^3k^2>=k^(7/2)',E(F(7,2)),b**3*kap**2)]: ll('L5.3 '+n,x,y)
for n,x,y in [('b<=k^0.3',b,E(F(3,10)))]: ll('(6.9) '+n,x,y)
for n,x in [('k/Y',kap/Y),('b^3/rho^3',b**3/rho**3),('k/rho',kap/rho),('rho^2',rho**2),('rho b',rho*b),('b',b)]: ll('L6.3(i,ii) '+n+'<<om',x,om)
ll('L6.3(ii) k<<om Y',kap,om*Y)
G=E(F(1,10))*om
for n,x in [('k/Y^2',kap/Y**2),('b^3/rho^4',b**3/rho**4),('k/rho^2',kap/rho**2),('rho',rho),('b',b)]: ll('L6.3(iii) Y*'+n+'<=k^(1/10)om',Y*x,G)
ll('L6.4 rho Y<<b',rho*Y,b); ll('L6.4 a0/d_A<=k^(27eps)',b/dA,ke**27); ll('L6.4 bL/Y<<1',b/Y,one); ll('L6.4 bL^3<<rho',b,rho)
for n,x in [('k/b',kap/b),('k^(3/5)',E(F(3,5))),('b',b),('k^eps om',ke*om),('b^3/rho^3',b**3/rho**3),('k/Y',kap/Y)]: ll('L6.4 '+n+'<<om',x,om)
ll('L6.4(iii) om<<k^eps',om,ke); ll('L6.4(iii) (b/Y)^3<<k^eps',(b/Y)**3,ke); ll('L6.4(iii) kY^2<<b^3',kap*Y**2,b**3)
ll('L7.1 om<<1/L^2',om,one); ll('L7.1 kY<<b^2',kap*Y,b**2); ll('P7.2 k/Y<=k^eps',kap/Y,ke); ll('P7.2 Y<<b/om',Y,b/om); ll('P7.2 om<=k^eps',om,ke)
S=ke**2*b*rho*kap**2
ll('P7.3 term 1',om**2*rho*b*kap*Y/ke,ke**5*S); ll('P7.3 term 2',rho*Y**3*(kap*om)**2/(kap*b)/ke,ke**5*S); ll('P7.3 term 3',om**2*rho*b*kap**2*RT/ke,ke**5*S)
ll('P7.3 feedback<=k^(1/5)',rho*kap*Y0**2/Y**4,E(F(1,5))); ll('P7.3 R_T^(1/2)<<Y^(-7/2)',RT**F(1,2),Y**F(-7,2)); ll('P7.3 alpha_0<=k^-2',Y0**2/kap**2/ke**2,kap**-2)
bad=0
for n,x,y in L:
    d0,d1=x.at(0)-y.at(0),x.at(e1)-y.at(e1); ok=d0>=0 and d1>0; bad+=not ok
    print('ok  ' if ok else 'BAD ',n.ljust(46),'%8.4f %8.4f'%(d0,d1))
print('comparisons',len(L),'bad',bad)
q=lambda x:(x.p,x.q)
assert q(rho*Y**3*(kap*om)**2/(kap*b)/(b*rho*kap**2))==(0,9) and q(om**2*rho*b*kap*Y/ke/(b*rho*kap**2))==(0,10) and q(om**2*rho*b*kap**2*RT**2/ke/(b*rho*kap**2*RT))==(0,11)
assert q(rho*kap*Y0**2/Y**4)==(F(8,15),-16) and q(Y*b**3/rho**4)==(F(8,15),39) and q(Y*rho)==(F(8,15),9) and q(G)==(F(13,30),1) and q(kap/Y)==(F(2,3),-9) and q(b**3/rho**3)==(F(2,5),30)
print('printed exponents of Sections 6, 7: equal')
for i in range(1,1001):
    e=F(i,500000)
    assert F(2,3)+20*e-(F(2,3)-10*e)*(1+e)**2>28*e                                            # x_1(t) <= k^(27 eps)
    assert -(F(1,3)+9*e)+(F(2,3)-10*e)*(1+e)*(1+e/4)<=F(1,3)-18*e                              # (6.15)
    assert F(9,50)*(1+e)**2<=F(19,100) and F(2,3)*F(19,100)<F(127,1000)                        # (5.2)
    assert (1+e)/F(74,100)*(F(2,3)-10*e)<1                                                     # T_1 <= L
    assert F(1,3)+10*e<=F(3534,10000)
# Proposition 5.4, first round (M_*=k^(4/9)e^{0.18at}, k^(4/9)<=M_*<=k^0.317) and second round
ms0,ms1=F(4,9),F(4,9)-F(127,1000); assert ms1>F(317,1000)
bb=F(1,3)
print('round 1: gains',[float(x) for x in (F(1,2)-ms0, bb-ms0/2, ms1/2, bb/2)],'all > 0.04')
assert F(1,2)-ms0>=F(5,100) and bb-ms0/2>=F(1,10) and ms1/2>=F(15,100) and bb/2>=F(16,100)
r2=(F(1,2), bb+ms0/2, F(3,2)*ms0-F(127,2000), bb/2+ms0); print('round 2: exponents',[float(x) for x in r2],'all > 0.49'); assert min(r2)>F(49,100)
print('M <= k^%.4f'%float(F(488,1000)-F(127,1000)),' b >= k^%.4f'%float(F(1,3)+10*e1))
