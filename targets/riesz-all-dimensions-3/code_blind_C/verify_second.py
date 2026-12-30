# Curated by Paata Ivanisvili
# Second, independent check of (V1)-(V3): exact expansion f = sum c * y^a * exp(-b y) with rational c,b;
# Taylor polynomial at 0 with explicit remainder on [0,1/4], mpmath interval arithmetic on [1/4,93/100].
from fractions import Fraction as Fr
from collections import defaultdict
from math import factorial
from mpmath import iv, mpf
iv.dps=30
class S:  # sums of c*y^a*Y^b, Y=exp(-y)
    def __init__(s,d=None): s.d=defaultdict(Fr); [s.d.__setitem__(k,v) for k,v in (d or {}).items()]
    def __add__(s,o): r=S(s.d); [r.d.__setitem__(k,r.d[k]+v) for k,v in o.d.items()]; return r
    def __sub__(s,o): r=S(s.d); [r.d.__setitem__(k,r.d[k]-v) for k,v in o.d.items()]; return r
    def __mul__(s,o):
        r=S()
        for (a,b),v in s.d.items():
            for (A,B),w in o.d.items(): r.d[(a+A,b+B)]+=v*w
        return r
def c(x): return S({(0,Fr(0)):Fr(x)})
y=S({(1,Fr(0)):Fr(1)}); Y=S({(0,Fr(1)):Fr(1)}); Y35=S({(0,Fr(7,2)):Fr(1)})
P0=c(2)-c(Fr(12,5))*Y+c(2)*Y*Y; D1=c(1)-c(Fr(2,5))*Y+Y*Y; D2=D1*D1
f={1:c(Fr(4,5))*(c(1)+Y35*(c(1)+c(Fr(1,2))*y))*(P0+c(Fr(4,3))*Y*y*(Y-c(Fr(2,5)))*(c(1)+c(Fr(1,6))*y))-D2,
   2:c(Fr(4,5))*(c(1)+Y35)*(P0+c(2)*Y*y*(Y-c(Fr(2,5)))*(c(1)+c(Fr(1,6))*y))-D2,
   3:c(Fr(4,5))*(c(1)+Y35*(c(1)-c(Fr(1,2))*y))*(P0+c(2)*Y*y*(Y-c(Fr(1,5))))-D2}
def taylor(g,K):
    co=[Fr(0)]*(K+1)
    for (a,b),v in g.d.items():
        for k in range(a,K+1): co[k]+=v*(-b)**(k-a)/factorial(k-a)
    return co
def rem(g,K,h): # sum over terms of |c| y^a (b y)^(K+1-a)/(K+1-a)! on [0,h], divided by y^2 (Lagrange, exp(-by)<=1)
    return sum(abs(v)*b**(K+1-a)*h**(K-1)/factorial(K+1-a) for (a,b),v in g.d.items())
for j in (1,2,3):
    g=f[j]; K=24; h=Fr(1,4)
    co=taylor(g,K); assert co[0]==0 and co[1]==0
    R=rem(g,K,h)
    # lower bound of p(y)=sum_{k>=2} co_k y^{k-2} on [0,1/4] by subdivision with exact rational bounds
    n=50; lo=None
    for i in range(n):
        a=h*i/n; b=h*(i+1)/n
        v=sum((co[k]*(a**(k-2)) if co[k]>0 else co[k]*(b**(k-2))) for k in range(2,K+1))
        lo=v if lo is None or v<lo else lo
    print("V%d: f(0)=f'(0)=0 exactly; min of f/y^2 on [0,1/4] >= %.5f (remainder %.1e)"%(j,float(lo-R),float(R)))
    n=6000; mn=None
    A=Fr(1,4); Bf=Fr(93,100)
    for i in range(n):
        a=A+(Bf-A)*i/n; b=A+(Bf-A)*(i+1)/n
        yy=iv.mpf([a.numerator,a.numerator])/a.denominator; y2=iv.mpf([b.numerator,b.numerator])/b.denominator
        I=iv.mpf([yy.a,y2.b])
        YY=iv.exp(-I); Y3=iv.exp(-I*7/2)
        P=2-YY*12/5+2*YY**2; D=1-YY*2/5+YY**2
        if j==1: v=(1+Y3*(1+I/2))*(P+YY*I*(YY-iv.mpf(2)/5)*(1+I/6)*4/3)*4/5-D**2
        if j==2: v=(1+Y3)*(P+YY*I*(YY-iv.mpf(2)/5)*(1+I/6)*2)*4/5-D**2
        if j==3: v=(1+Y3*(1-I/2))*(P+YY*I*(YY-iv.mpf(1)/5)*2)*4/5-D**2
        mn=v.a if mn is None or v.a<mn else mn
    print("    f on [1/4,0.93] >=",float(mpf(mn)))
