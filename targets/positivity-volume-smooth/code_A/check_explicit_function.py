# Curated by Paata Ivanisvili
# explicit function F of the island lemma (n = 3): critical points, values on the boundary of N_F, shape of the island (not part of the proof)
from mpmath import mp, mpf, sqrt, findroot, exp
mp.dps=40
a=mpf('0.05'); R=mpf('0.05'); s1=mpf('0.01')
Lam=1/(a*R*s1); e=(4*Lam)**-2
k=lambda t:2*((t*t+e*e)**mpf('0.25')-1)
kp=lambda t:t*(t*t+e*e)**mpf('-0.75')
kpp=lambda t:(t*t+e*e)**mpf('-1.75')*(e*e-t*t/2)
# bisection for the two roots of k'(t) = Lam
def bis(f,x,y):
    fx=f(x)
    for _ in range(200):
        m=(x+y)/2
        if (f(m)>0)==(fx>0): x=m
        else: y=m
    return (x+y)/2
f=lambda t:kp(t)-Lam
tm=bis(f,mpf(0),sqrt(2)*e); tp=bis(f,sqrt(2)*e,mpf(1))
print('Lambda',mp.nstr(Lam,6),'eps2',mp.nstr(e,6),'t-',mp.nstr(tm,6),'t+',mp.nstr(tp,6),'Lam^-2',mp.nstr(Lam**-2,6))
psi=lambda r:a*R*R*s1*k(r/R)
mu=lambda z: exp(1-1/(1-64*z*z)) if abs(z)<mpf(1)/8 else mpf(0)
F=lambda y1,y2,y3:y1+mu(y3)*psi(sqrt(y1*y1+y2*y2))
Fm=F(-R*tm,0,0); Fp=F(-R*tp,0,0)
print('F(y-) < F(y+):',Fm<Fp, mp.nstr(Fp-Fm,6),' k"(t-)>0>k"(t+):',kpp(tm)>0>kpp(tp),' psi<0:',psi(R*tm)<0,psi(R*tp)<0)
import random
random.seed(1); bad=0
from mpmath import cos,sin,pi
for i in range(4000):
    th=2*pi*mpf(random.random()); z=(mpf(random.random())*2-1)/8*(mpf(random.random())**4)
    if F(R*tp*cos(th),R*tp*sin(th),z)<Fp: bad+=1
print('points of |y1,y2|=R t+ with F<F(y+):',bad)
# extent of the island in y3: min over (y1,y2) of F(.,y3) <= c_F
c=(Fm+Fp)/2
def minF(z):
    m=mu(z); 
    # minimum on the negative y1 axis: 1 = m a R s1 k'(t), smaller root
    g=lambda t:m*kp(t)-Lam
    if g(sqrt(2)*e)<=0: return None
    t=bis(g,mpf(0),sqrt(2)*e); return F(-R*t,0,z)
z=mpf(0); st=mpf(1)/8000
while minF(z) is not None and minF(z)<=c: z+=st
print('island: |y3| <',mp.nstr(z,5),' width in (y1,y2) about',mp.nstr(R*tp,5))
