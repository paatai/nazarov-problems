# Curated by Paata Ivanisvili
# Exact check of all comparisons of powers of kappa in Sections 5-7 of main.tex (version 3).
# A line "ok" means: difference of the exponents is >= 0 at eps=0 and > 0 at eps=1/140 (for kappa <= b^2: >= 0 at both ends).
# exponents as (const, coefficient of eps); 0<eps<=1/140
from fractions import Fraction as F
def q(a,b=0): return (F(a),F(b))
def add(*c): return (sum(x[0] for x in c),sum(x[1] for x in c))
def mul(m,c): return (F(m)*c[0],F(m)*c[1])
kap=q(1); b=q(F(3,7),10); Y=q(F(3,7),9); rho=q(F(2,9)); l=q(F(4,21)); om=q(F(2,7),1); eps=q(0,1); one=q(0)
R=q(F(-4,7),10)               # R_T
a2=q(F(1,7),-16); d1=q(F(1,7),-18); H=add(kap,om)
m=lambda n,c: mul(-n,c)
T=[('kap<=b^2',kap,mul(2,b)),('Y<<rho',Y,rho),('rho<<l',rho,l),('l<<a2',l,a2),('l<<d1',l,d1),('b<<l^2',b,mul(2,l)),('a2<<1',a2,one),
('b<<d1',b,d1),
('lambda b^2/l^3<<k^1/5',add(mul(2,b),m(3,l)),q(F(1,5))),
('E rho^2',mul(2,rho),om),('E rho b^2/l^4',add(rho,mul(2,b),m(4,l)),om),('E b^3/rho^3',add(mul(3,b),m(3,rho)),om),('E k/Y',add(kap,m(1,Y)),om),('E k/rho',add(kap,m(1,rho)),om),
('E rho b',add(rho,b),om),('E rho b^2/l^3',add(rho,mul(2,b),m(3,l)),om),('E rho k b/l^3',add(rho,kap,b,m(3,l)),om),('E rho k om/l^2',add(rho,H,m(2,l)),om),('k<<om Y',kap,add(om,Y)),
('H k/b',add(kap,m(1,b)),om),('H b^2/l^3',add(mul(2,b),m(3,l)),om),('H b',b,om),('H k/Y',add(kap,m(1,Y)),om),('H b^3/rho^3',add(mul(3,b),m(3,rho)),om),('H b^2/l^2',add(mul(2,b),m(2,l)),om),
('H k b/l^2',add(kap,b,m(2,l)),om),('H k om/l',add(H,m(1,l)),om),('H b/d1',add(b,m(1,d1)),om),('H b om/Y',add(b,om,m(1,Y)),om),('H b^2/rho^2',add(mul(2,b),m(2,rho)),om),('H k^1/5 b/rho',add(q(F(1,5)),b,m(1,rho)),om),
('tail om<<b/Y',om,add(b,m(1,Y))),('tail b^3/Y^3<<b/Y',add(mul(3,b),m(3,Y)),add(b,m(1,Y))),
]
G=add(q(F(1,6)),om,m(1,Y))
T+=[('G k/Y^2',add(kap,m(2,Y)),G),('G b^3/rho^4',add(mul(3,b),m(4,rho)),G),('G k/rho^2',add(kap,m(2,rho)),G),('G b^2/l^4',add(mul(2,b),m(4,l)),G),('G kb/l^3',add(kap,b,m(3,l)),G),('G k om/l^2',add(H,m(2,l)),G),('G b',b,G),('G rho',rho,G)]
S=add(mul(2,eps),b,rho,mul(2,kap))
T+=[('P k^-eps rho Y^3 (k om)^2/(kb) << S',add(m(1,eps),rho,mul(3,Y),mul(2,H),m(1,kap),m(1,b)),S),('P k^-eps om^2 rho b k Y<<S',add(m(1,eps),mul(2,om),rho,b,kap,Y),S),
('P k^-eps om^2 rho b b^2 << S R_T',add(m(1,eps),mul(2,om),rho,b,mul(2,b)),add(S,R)),('P feedback<<k^1/5',add(rho,kap,mul(2,b),m(4,Y)),q(F(1,5))),('P R^1/2<<Y^-7/2',mul(F(1,2),R),mul(F(-7,2),Y)),
('kY<<b^2',add(kap,Y),mul(2,b)),('kY^2<<b^3',add(kap,mul(2,Y)),mul(3,b)),('Zmax: Y<<b/om',Y,add(b,m(1,om))),('b l.. rhoY<<b',add(rho,Y),b)]
e=F(1,140); bad=0
for n,L,Rr in T:
    d=(L[0]-Rr[0],L[1]-Rr[1]); v0=d[0]; v1=d[0]+d[1]*e; s0=d[1]
    ok=(v0>0 or (v0==0 and s0>0)) and v1>0 or ('<=' in n and v0>=0 and v1>=0)
    bad+=not ok
    print('ok ' if ok else 'BAD',n.ljust(38),'%s %+s eps'%(d[0],d[1]),'  at 0: %.4f at 1/140: %.4f'%(v0,v1))
print('bad',bad)
# nonlinear ones: (alpha) 2*4/21 > -4/21+(4/7-10e)(1+e)+2e ; (beta) 1/7-16e > -(3/7+9e)+(4/7-10e)(1+e)+2e ; d1
for i in range(0,1401,7):
    e=F(i,196000); al=F(8,21)-(-F(4,21)+(F(4,7)-10*e)*(1+e)+2*e); be=F(1,7)-16*e-(-(F(3,7)+9*e)+(F(4,7)-10*e)*(1+e)+2*e); dd=F(1,7)-18*e-(-(F(3,7)+9*e)+(F(4,7)-10*e)*(1+e))
    assert al>=0 and be>=0 and dd>=0,(i,al,be,dd)
    if i>0: assert al>0 and be>0 and dd>0
print('nonlinear ok')
