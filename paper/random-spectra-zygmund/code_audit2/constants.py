# Curated by Paata Ivanisvili
# Relations between the constants in Lemmas 4.2, 4.3, Sections 6.2-6.6, 9 and in (7.1), in exact fractions.
from fractions import Fraction as F
import random, math
random.seed(3)
for _ in range(2000):
    b=F(random.randint(1,99),100); d1=F(random.randint(1,99),100); J=random.randint(1,8); sp=F(random.randint(1,500)); sg=sp*F(2)**random.randint(-J,J); assert F(1,2**J)<=sg/sp<=2**J
    tau=d1/2; th=b*tau**2/(576*2**J); rho=th*tau**2/(128*2**J); eps2=b*rho/144; c1=b*rho*tau**2/128
    assert th<1 and rho<1
    K=tau**2*sp/16; assert b*rho*K/8==c1*sp                         # exceptional rows
    assert tau**2*sp/4-K==F(3,16)*tau**2*sp
    assert 16*sp/tau**2*rho/(th*sg)<=F(1,8)
    k=tau**2*sp/16; assert F(3,32)*tau**2*sp>=k                     # half of B
    assert 16*sp/tau**2*4/th==1024*k/(th*tau**4)
    assert 9*th*sg<=b*k/4 and b*k/4>=c1*sp
    # Lemma 3.3
    # Lemma 4.2
    rho=F(random.randint(1,99),100); e0=b*rho/144
    for j in range(12):
        kj=rho*2**j/(8*(j+1)**2*e0); assert kj>=8/b
    # section 6
    B=random.randint(1,5); q=2+random.random(); m=F(random.randint(1,100),100); cb=m**3/50; Cb=random.randint(1,1000)
    cp=(float(cb)/(2*B*B))**(q/(q-2)); L=int(1/cp)+1 if cp>1e-12 else 10**12; eta=cb/(16*L)
    e1=min((m/(6*L))**2,(cb/(28*L))**2,eta*m/36,F(1,2)); e2=e1/64
    assert 52*e2<=e1 and 24*e2+0<=e1; assert 2*e1+4*e2<=3*e1
    assert 6*math.sqrt(e1)+45*float(e2)<=7*math.sqrt(e1)
    assert 3*(2*e1+e2)<=9*e1 and 9*e1/eta<=m/4
    H2=F(random.randint(2,10**6)); th=1/(20*L*H2*Cb); tau=min(F(1,5),th*eta*m/144)
    assert 6*tau**2+2*math.sqrt(30)*tau<=18*tau
    M=max(int(105*64/(th*(th*eta*m)**2))+1,4*L*Cb); vs=18*tau+F(int(math.sqrt(105/(th*M))*10**30)+1,10**30) if False else None
    assert 105/(th*M)<=(th*eta*m/8)**2 and 18*tau<=th*eta*m/8
    assert 2*eta+eta*m/4<=3*eta and cb/(4*L)==4*eta
    # number of thresholds: t0/(theta eta) <= 1/(theta eta)+2
# section 9
a=1
for al in (1,2,5):
    for b in (F(1,10),F(1,2),F(99,100)):
        C6=640*F(al)/b; assert (b/640)**2*C6**5>=640**3>=2880*128
        q1=2+2*b/15; q=4*q1/(q1+2); assert q==2+2*b/(30+b); assert F(1,2)==1/q1+(q-2)/q and 2<q<q1<3
# Prop 7.1
for M in (1,2,3,5,20,1000):
    for m in (1,.5,.1,.001):
        r=10*M/m; I=math.ceil(8*M/m); assert I<=9*M/m
        for lam in (1,.1,1e-6): assert 2+80*M*M/(lam*m)<=82*M*M/(lam*m)
        assert math.log(245)+9*M/m*math.log(82*M*M/m)+math.log(4*M/m)<=r*r
print('all relations confirmed')
