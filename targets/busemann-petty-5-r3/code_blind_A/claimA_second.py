# Curated by Paata Ivanisvili
# Second evaluation of the bounds of Sections 6.2-6.3 from the text of the report (mpmath), at random points
from mpmath import mp,mpf,sqrt,cosh,acosh,exp,sinh
import random; mp.dps=30
def ev(a,b,c):
    a,b,c=map(mpf,(a,b,c)); z=sqrt(a)/8+sqrt(13*b)/64+mpf('0.04511')*sqrt(c); be=3*sqrt(a)/64+5*sqrt(13*b)/1024+mpf('0.01128')*sqrt(c)
    v=a/576+b/4096+c/16384; vb=a/576*9/64+b/4096*25/256+c/16384*(mpf(35)/128)**2; e=b/64+7*c/1536-a/24
    if e<0: return None
    c3=(6-8*z+3*z*z)/(1-z)**3; J=(1+e)**4*(1+c3*v); d=a+b+c
    if 1+d>mpf(3)/2*J*(1+4*e+(6+4*z+z*z)*(v+z*sqrt(v*d))): return None
    S1=J*(1+be)**2*(1+z); d1=(J*J-1)/2+sqrt(4*v+J**4*((1+be)**4-1)**2/be**2*vb); A2=2*(1+z)*J*e/(1+e)+v*(3-2*z)/(1-z)**2; m=(1+J*J)/2
    k=mpf(4)/15*(4*sqrt(3)-6)
    def rhs(D):
        w=2*D/3; n1=sqrt(mpf(2)/3)*D*(exp(2*w)-1)/w; n2=mpf(4)/3*D*D*exp(2*w); d2=exp(1.5*w)*(exp(2*w)*d1+m*sqrt((2*n1**2+n2**2)/15))
        return k*D*(1-w*A2-mpf(2)/9*D*D*exp(2*w)*J*J*(1+be)**4-mpf(15)/4*mpf('0.3456')*d2)
    D=mpf('1e-4')
    while rhs(D)<=A2:
        D+=mpf('1e-4')
        if D>1: return 'no Delta'
    w=2*D/3; Sp=cosh(acosh(S1)+D); s4=sqrt(90)*mpf(3)/8*(exp(w/2)*d1+4*m*sinh(w)**2)*exp(w)*J*(1+be)**2; t0=sqrt(mpf('1.185')**2-1)
    return [S1,J,D,Sp,s4,mpf('1.185')+max(Sp-mpf('1.185'),0)/(1-s4/t0)**2]
random.seed(3); mx=None; n=0
for _ in range(6000):
    a=random.uniform(0,.1786); c=random.choice([0,random.uniform(0,.2),random.uniform(0,.65)]); b=random.uniform(8*a/3*.9,.66)
    r=ev(a,b,c)
    if r is None: continue
    if r=='no Delta': print('no Delta at',a,b,c); break
    n+=1; mx=r if mx is None else [max(x,y) for x,y in zip(mx,r)]
print(n,'feasible points; maxima S1,J,Delta,S\',s4,left side of (6.2):',[mp.nstr(x,6) for x in mx])
