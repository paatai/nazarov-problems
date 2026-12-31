# Curated by Paata Ivanisvili
import random
from mpmath import mp, mpf, sqrt
mp.dps=60
S3=sqrt(mpf(3)); M=lambda a,b:(a+b)/sqrt(4+(b-a)**2)
random.seed(11); m1=m2=mpf(10); n=0
for it in range(60000):
    T=(S3-1)*mpf(10)**(-random.choice([0,0,1,3,6])*random.random()); mode=random.randint(0,3)
    if mode==0: t=[random.random() for _ in range(4)]
    elif mode==1: c=random.random(); e=10**(-6*random.random()); t=[c+e*(random.random()-.5) for _ in range(2)]+[random.random() for _ in range(2)]
    elif mode==2: c,f=random.random(),random.random(); e=10**(-6*random.random()); t=[c+e*random.random(),c+e*random.random(),f+e*random.random(),f+e*random.random()]
    else: c=random.random(); e=10**(-6*random.random()); t=[c+e*random.random() for _ in range(4)]
    t=sorted([min(max(mpf(x),0),1) for x in t],reverse=True); y=[S3-T*x for x in t]
    best=M(M(y[0],y[3]),M(y[1],y[2])); d1=best-M(M(y[0],y[1]),M(y[2],y[3])); d2=best-M(M(y[0],y[2]),M(y[1],y[3]))
    # natural size: T^? * products of distances
    s1=(y[3]-y[0])**3*((y[1]-y[0])+(y[3]-y[2]))*T+mpf(10)**-55; s2=(y[3]-y[0])**2*(y[1]-y[0])*(y[3]-y[2])*T+mpf(10)**-55
    m1=min(m1,d1/s1); m2=min(m2,d2/s2); n+=1
    assert d1>=-mpf(10)**-55 and d2>=-mpf(10)**-55,(y,d1,d2)
print(n,'tests; min normalised difference: pairing 12|34: %.4f, pairing 13|24: %.4f'%(m1,m2))
