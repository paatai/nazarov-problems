# Curated by Paata Ivanisvili
# Lemma 4.1 (a), (c) in 400-digit arithmetic; the far range t/b up to about 1e100 is included, where double precision (test_line.py) and 80 digits fail by cancellation
from mpmath import mp,mpf,mpc,log,fabs,exp,sqrt
import random
mp.dps=400; random.seed(11)
def Phi(a,b,x):
    return (b*log(fabs(x+a))+a*log(fabs(x-b)))/(a+b)-log(fabs(x))
def quot(a,b,x):
    t=fabs(x); F=Phi(a,b,x); return F*t*(t+a)/(a*b), F*2*t*t/(a*b)
a,b=mpf('0.00207'),mpf('0.234'); x=b*mpc('22328901955598396545214903419404288','66316631776700745044114563661824')
print('point of the spurious maximum: (a)-quotient',mp.nstr(quot(a,b,x)[0],8))
best=-10**9;bc=-10**9;arg=None;far=0;near=0
for i in range(40000):
    a=exp(mpf(random.uniform(-14,0)));b=exp(mpf(random.uniform(-14,0)))
    r=mpf('0.8')*exp(mpf(random.expovariate(1/random.choice([.05,.5,3,15]))))
    xi=r*b; m=xi/sqrt(1-mpf(1)/40000)/200; eta=random.choice([-1,1,random.uniform(-1,1)])*m
    q=quot(a,b,mpc(xi,eta))[0]
    far+=r>10**6; near+=r<2
    if q>best: best=q;arg=(a,b,xi/b,eta/xi)
    z=exp(mpf(random.uniform(-14,40)))*mpc(mp.cos(random.uniform(0,3.1416)),0); z=exp(mpf(random.uniform(-14,40)))*mp.expj(random.uniform(-3.1416,3.1416)); c=quot(a,b,z)[1]; bc=max(bc,c)
print('(a) sup over 40000 samples:',mp.nstr(best,8),'(bound -0.05), at a,b,xi/b,eta/xi =',[mp.nstr(v,5) for v in arg]); print('(c) sup:',mp.nstr(bc,20),'(bound 1)')
print('samples with xi/b>1e6:',far,' with xi/b<2:',near)
