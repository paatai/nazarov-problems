"""Curated by Paata Ivanisvili
Every number that is used in constructor_A2.md, 30 digits (floating point)."""
from mpmath import *
mp.dps=30
L=log(2); c={2:2*L,3:mpf(3)/2,4:mpf(2)/3*(1+2*L),5:mpf(5)/3}
def ok(name,cond,*v): print(("ok  " if cond else "FAIL"),name,*[nstr(x,8) for x in v])
for n in (2,3,4,5): ok("c_%d"%n, abs(n*quad(lambda t: quad(lambda s: sin(s)**(n-1),[0,t])/sin(t)**(n-1),[mpf(10)**-8,pi/4,pi/2])-c[n])<1e-6, c[n]); ok("c_n<=2log2/3(n+1)",c[n]<=2*L/3*(n+1)+mpf(10)**-25)
# Lemma 4 case 2
eta_n={n:L/(n*c[n]) for n in c}
Y=lambda n,e: mpf(n)**2*(n+1)/4*e/(1-e)*exp(mpf(n+1)/2*e+mpf(n+1)/4*e*e-n*c[n]*e)
k0=lambda n,e: 1/(2*exp(n*c[n]*e)-1)
ok("Y5",Y(5,eta_n[5])>1.44,Y(5,eta_n[5])); ok("Y4",Y(4,eta_n[4])>mpf(25)/16,Y(4,eta_n[4])); ok("(1+1/n)^2",True,(1+mpf(1)/5)**2,(1+mpf(1)/4)**2,(1+mpf(1)/3)**2)
ok("Y3a",(1+k0(3,mpf('.2')))**2*Y(3,eta_n[3])>1.79,(1+k0(3,mpf('.2')))**2,Y(3,eta_n[3])); ok("Y3b",(1+k0(3,mpf('.27')))**2*Y(3,mpf('.2'))>1.95,(1+k0(3,mpf('.27')))**2,Y(3,mpf('.2'))); ok("Y3c",Y(3,mpf('.27'))>1.82,Y(3,mpf('.27')))
m5=min(1/(e*(1-e))+3*e-mpf(16)/3 for e in linspace(mpf('.3'),mpf('.5'),20001)); ok("min log-derivative n=5",m5>0.03,m5); ok("n=4: 4+2.5-nc_n",4+2.5-4*c[4]>0,4+2.5-4*c[4])
s=lambda e:e/(1-e)*(1+k0(2,e)); Y2=lambda e: s(e)*(1+s(e))*(2+s(e))*(3+s(e))*k0(2,e)
ok("Y2(1/4)",Y2(mpf(1)/4)>1.80,Y2(mpf(1)/4)); ok("Y2(.35)",Y2(mpf('.35'))>2.52,Y2(mpf('.35'))); ok("4-log16/3",4-log(16)/3>3.07,4-log(16)/3); br=1+mpf(4)/13+mpf(2)/11+mpf(4)/31; ok("bracket",br>1.61,br); ok("deriv",3.07*1.61-4*log(16)/3>0,3.07*1.61-4*log(16)/3)
ok("(4/9)(31/9)k0(.35)",mpf(124)/81*k0(2,mpf('.35'))>.357,mpf(124)/81*k0(2,mpf('.35'))); ok("P",2*sqrt(mpf('1.80'))+.357>3,2*sqrt(mpf('1.80'))+.357)
# (5.1), n=5
R=lambda e: 6.3*e**3+164.7*e**4+294.5*e**5+180.7*e**6
ok("R(.6)/.6<91",R(mpf('.6'))/mpf('.6')<91,R(mpf('.6'))/mpf('.6')); ok("disc",22.7**2-4*713<0); e=mpf('.6'); ok("R/eta^2",R(e)/e**2<151,R(e)/e**2); ok("second",71.3+421*e**5+1691*e**6>182,71.3+421*e**5+1691*e**6)
ok("derivatives",5*421*e**4+6*1691*e**5>1060 and 6.3+2*164.7*e+3*294.5*e**2+4*180.7*e**3<680,5*421*e**4+6*1691*e**5,6.3+2*164.7*e+3*294.5*e**2+4*180.7*e**3)
for n in (2,3,4,5):
    left=[binomial(n+1,2)]+[binomial(n+j-1,j)+n*binomial(n+j-2,j-1) for j in range(3,60)]; right=[n*(n*c[n])**(j-2)/factorial(j-2) for j in range(2,60)]
    d=[a-b for a,b in zip(left,right)]; ok("coefficients n=%d"%n, all(x>0 for x in d) if n<5 else [i+2 for i,x in enumerate(d) if x<=0]==[5,6,7,8], *d[:9])
# large Q
om=lambda n: pi**(mpf(n)/2)/gamma(mpf(n)/2+1)
for n,ends in ((2,(9,60)),(3,(64,380)),(4,(625,6000)),(5,(7776,10**5))):
    f=lambda Q: (Q-1-n)*exp(-c[n]*(n-1+mpf(Q)/(n+1)**(n+1))); de=mpf('.62') if n==2 else 2
    ok("f_%d ends"%n,min(f(ends[0]),f(ends[1]))>de,f(ends[0]),f(ends[1]))
    dd=mpf(1)/5 if n<5 else mpf(1)/6
    l=mpf('.84')**(mpf(n)/2)*(2-(mpf(5)/2*dd)**n); r=1+om(n-1)/om(n)*2**(mpf(n-1)/n)*dd; ok("fixed bound n=%d"%n,l>r,l,r); ok("D(Q-1-n)",dd**n*(ends[1]-1-n)>de,dd**n*(ends[1]-1-n))
    ok("(4.1) for large Q",mpf(n+1)**n/2*de>(1+mpf(1)/n)**2)
# Section 6
ok("eta(4.9)",1-1/sqrt(mpf('4.9'))<.549,1-1/sqrt(mpf('4.9'))); ok("k",1/(2*4**mpf('.549')-1)>.304,1/(2*4**mpf('.549')-1)); ok("(3eta-1)/(4eta)",(3*mpf('.549')-1)/(4*mpf('.549'))<=.296,(3*mpf('.549')-1)/(4*mpf('.549')))
I=lambda m: quad(lambda t: t**(-m),[1,2]); D1=lambda e: 1-2*I(2*e)+I(4*e)+e/2*(1-I(4*e))
L1=2*L-1; L2=2*L**2-2*L1; ok("values of D1/eta^2",4*L2+2*L1<1.526 and True,4*L2+2*L1,D1(mpf(2)/3)*9/4); a0,a1=4*L2+2*L1,D1(mpf(2)/3)*9/4
ok("chord",a0<=1.526 and a1<=1.526-1.041*mpf(2)/3,1.526-1.041*mpf(2)/3)
cub=lambda e:.474-2.011*e+1.556*e**2+3.38*e**3; m=min((cub(e),e) for e in linspace(0,1,10001)); ok("cubic",m[0]>.1,m[0],m[1]); ok("5.164*.55+3.052*.55^2",7.145-(5.164*.55+3.052*.55**2)>=3.38,7.145-(5.164*.55+3.052*.55**2))
exact=lambda e:(2-e*e)*(1+e*e)-(1.526-1.041*e)*(1+2*e+e*e-4*e**3+2*e**5); pol=lambda e:.474-2.011*e+1.556*e**2+7.145*e**3-5.164*e**4-3.052*e**5+2.082*e**6
ok("polynomial",max(abs(exact(e)-pol(e)) for e in linspace(0,1,50))<1e-12)
mx=max(a*(2-a)**3*(1+.452*a) for a in linspace(0,1,10001)); ok("max a(2-a)^3(1+.452a)",mx<2.1,mx); ok("27/16*2.21/2.197",mpf(27)/16*2.21/2.197<1.7,mpf(27)/16*2.21/2.197)
