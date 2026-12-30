# Curated by Paata Ivanisvili
# arithmetic of the constants in the new Sections 3, 4, 7, 9 (exact or random tests)
from fractions import Fraction as Fr
import math, random, cmath
import numpy as np
random.seed(1); rng=np.random.default_rng(1)
# rows lemma
assert all(Fr(2)**j>=Fr(4,9)*(j+1)**2 for j in range(60))
assert sum(1/(j+1)**2 for j in range(10**5))/8<0.25
# comparable scales: tau, theta, rho, c1 (beta, J arbitrary)
for beta in (Fr(1,7),Fr(1,2),Fr(9,10)):
    for J in (1,4,9):
        for tau in (Fr(1,3),Fr(1,50)):
            th=beta*tau**2/(576*2**J); rho=th*tau**2/(128*2**J); c1=beta*rho*tau**2/128
            assert 16*2**J*rho/(th*tau**2)==Fr(1,8)
            s=Fr(5); sp=s  # sigma' = s, sigma = 2^J s worst case
            k=tau**2*sp/16
            assert 9*th*2**J*sp==beta*k/4
            assert beta*rho*(tau**2*sp/16)/8==c1*sp and beta*k/4>=c1*sp
            assert Fr(1,2)*Fr(3,16)>=Fr(1,16)
            assert 64*sp/(th*tau**2)==Fr(1024)/(th*tau**4)*k
# far scales: beta k/4 with k=tau^2 sigma'/4, tau=2^{-beta j/8}/2
for beta in (.1,.5,.9):
    for j in range(1,60):
        tau=.5*2**(-beta*j/8); k=tau**2*2**j/4
        assert abs(beta*k/4-beta/64*2**(j-beta*j/4))<1e-9*k and beta/64*2**(j-beta*j/4)>=beta/64*2**(.75*j)*(1-1e-12)
        assert abs(16/tau**4-256*2**(beta*j/2))<1e-6*16/tau**4
# Section 6: separation
assert 4*(2+1+1+2)==24 and 2*24+4==52<=64
# Section 7
for M in list(range(1,40))+[100,1000,10**5]:
    for m in (1,.9,.5,.1,.01,1e-4):
        I=math.ceil(8*M/m); R=10*M/m
        assert I<=9*M/m+1e-9 and I+1<=R+1e-9
        assert 2+80*M*M/m<=82*M*M/m+1e-9
        assert math.log(245)+9*M/m*math.log(82*M*M/m)+math.log(4*M/m)<=R*R
# Section 9
q1=lambda b:2+2*b/15
for b in (.01,.3,.5,.99):
    q=4*q1(b)/(q1(b)+2); assert abs(q-(2+2*b/(30+b)))<1e-14 and 2<q<q1(b)<3 and abs(1/q1(b)+(q-2)/q-.5)<1e-14
    p=1-b; assert abs(q-(2+2*(1-p)/(31-p)))<1e-14
assert 2880*128<=640**3 and 16*(1+128**-.5)**2<=20 and 9*(16+64)==720
assert 8+12==20 and Fr(20,640)==Fr(1,32)
# Lipschitz constant of Phi and the product estimate
def Phi(z,l): 
    r=abs(z)/l; return min(1,max(0,2*r-1))*z
worst=0; w2=0
for _ in range(400000):
    z=2.2*random.random()*cmath.exp(2j*math.pi*random.random()); w=z+random.choice([.001,.05,.5])*random.random()*cmath.exp(2j*math.pi*random.random())
    if z==w: continue
    worst=max(worst,abs(Phi(z,1)-Phi(w,1))/abs(z-w)); w2=max(w2,abs(Phi(z,1)*z.conjugate()-Phi(w,1)*w.conjugate())/((abs(z)+abs(w))*abs(z-w)))
print('Lipschitz',worst,'product',w2); assert worst<=3 and w2<=3
# fourth moment of sum (zeta/theta-1)c_a e_a
for th in (.02,.1,.4):
    s=80; c=np.exp(2j*np.pi*rng.random(s)); assert th*s>=1
    Y=((rng.random((200000,s))<th)/th-1) @ c
    print('theta',th,'E|N|^4 / bound',np.mean(abs(Y)**4)/(4*s*s/th**2),'E|N|^2/bound',np.mean(abs(Y)**2)/(s/th))
print('all constants verified')
