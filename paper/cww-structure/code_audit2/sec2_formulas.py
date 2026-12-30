# Curated by Paata Ivanisvili
# own check of the formulas of Section 2 (high precision numerical differentiation at random points)
from mpmath import mp, mpf, sqrt, log, exp, diff, quad, inf, rand
mp.dps=40
phi=lambda x: exp(-x*x/2)
def M(a,b): return (a+b)/sqrt(4+(b-a)**2)
def par(a,b):
    mu=(a+b)/2;h=(b-a)/2;d=1+h*h;return mu,h,d,mu/sqrt(d),1+b*h,1-a*h
def P(a,b): 
    mu,h,d,m,U,V=par(a,b); return log(U)-mpf(3)/2*log(d)+(a*a-m*m)/2
def R(a,b):
    mu,h,d,m,U,V=par(a,b); return log(V)-mpf(3)/2*log(d)+(b*b-m*m)/2
g=lambda a,b:(b*b-a*a)/2-log((1+b*(b-a)/2)/(1-a*(b-a)/2))
from mpmath import erfc,pi
Phi=lambda x: sqrt(pi/2)*erfc(x/sqrt(2))
psi=lambda a,b:(Phi(a)+Phi(b))/2-Phi(M(a,b))
N=lambda x,k: x*(3-x*x)-5*(x*x-1)*k-4*x*k*k-(2*x*x-4)*k**3-4*x*k**4
import random; random.seed(3)
mx={}
def chk(n,u,v): mx[n]=max(mx.get(n,0),abs(u-v)/(1+abs(u)))
for t in range(60):
    a=mpf(random.uniform(0.6,2.2)); b=a+mpf(random.uniform(0.02,0.9))
    mu,h,d,m,U,V=par(a,b)
    if V<=0.02: continue
    Da=lambda f:diff(lambda x:f(x,b),a); Db=lambda f:diff(lambda y:f(a,y),b)
    chk('M',M(a,b),m); chk('Ma',Da(M),U/(2*d**1.5)); chk('Mb',Db(M),V/(2*d**mpf('1.5')))
    chk('sum',Da(M)+Db(M),1/sqrt(d)); chk('UV',U,d+mu*h); chk('V',V,d-mu*h)
    chk('eP',exp(P(a,b)),2*Da(M)*phi(m)/phi(a)); chk('eR',exp(R(a,b)),2*Db(M)*phi(m)/phi(b)); chk('g',g(a,b),R(a,b)-P(a,b)); chk('sym',P(a,b),R(b,a))
    n=mu*(3-mu*mu+3*h*h)
    chk('Ra',Da(R),-h*h*n/(2*d*d*V)); chk('Pb',Db(P),-h*h*n/(2*d*d*U)); chk('Rb',Db(R),h*h*N(a,h)/(2*d*d*V)); chk('Pa',Da(P),h*h*N(b,-h)/(2*d*d*U))
    chk('gb',Db(g),h*h/(U*V)*(a*(3-a*a)-4*h*(a*a-1)-4*a*h*h))
    J=Da(P)*Db(R)-Db(P)*Da(R); chk('J',J,-h**6*(m*m-1)**2/(U*V)); chk('J2',Da(M)*Db(g)-Db(M)*Da(g),(Da(P)+Db(R))/sqrt(d)); chk('J3',Da(M)*Db(P),Db(M)*Da(R))
    q=mu*mu-d; chk('q',q,d*(m*m-1))
    chk('Rb2',Db(R),h*h/2*(mu*(3-mu*mu+h*h)/(d*V)-h*q/d*(1/V+1/d))); chk('Pa2',Da(P),h*h/2*(mu*(3-mu*mu+h*h)/(d*U)+h*q/d*(1/U+1/d)))
    w=phi(m)*h*h*mu*(3-mu*mu+3*h*h)/(4*d**mpf('3.5')*phi(a)*phi(b))
    chk('psiab',diff(psi,(a,b),(1,1)),-w*phi(a)*phi(b))
    # g_mu,g_h
    G=lambda mu_,h_: g(mu_-h_,mu_+h_)
    chk('gmu',diff(lambda z:G(z,h),mu),-2*h**3*q/(U*V)); chk('gh',diff(lambda z:G(mu,z),h),2*mu*h*h*(3-mu*mu+h*h)/(U*V))
for k,v in mx.items(): print(k, mp.nstr(v,3))
print('corner P,R at (1,sqrt3):',mp.nstr(P(mpf(1),sqrt(3)),12),mp.nstr(R(mpf(1),sqrt(3)),12))
