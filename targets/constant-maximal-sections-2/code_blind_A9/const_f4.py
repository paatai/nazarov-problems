# Curated by Paata Ivanisvili
# F_4 (m=8), slices: moment constants with Borell's inequality, exact rational arithmetic
from fractions import Fraction as R
import math
def up(e):                     # rational upper bound of sqrt(e)
    f=R(math.isqrt(int(e*10**16))+1,10**8); assert f*f>=e; return f
# Lemma 31(a): int z^k eta^(2i+2) <= c(k,i) int z^(k+1) eta^(2i)
c=lambda k,i: R(2,7)*(R(2*i+1,k+1)+R(1,6))
q=[c(10,0),c(9,1),c(8,2),c(7,3)]          # M1<=q0 M0, M2<=q1 M1, M3<=q2 M2, M4<=q3 M3
assert q==[R(17,231),R(2,15),R(13,63),R(25,84)]
S0,S1,S2=R(421),R(11286,5),R(3168)
J0,J1,J2=R(386),R(8712,5),R(2112)
# tau0^2 <= t0 * Z12/Z11 ,  Zp = int z^p dmu
eta2=J0*c(11,0)+J1*c(10,1)*c(11,0)+J2*c(9,2)*c(10,1)*c(11,0)
lam=max(J0/S0,J1/S1,J2/S2)
t0=eta2*lam/(4*S0); print('t0=',float(t0))
f=math.factorial
B1=R(f(24)*f(20),f(22)**2); B2=R(f(24)**2*f(18),f(22)**3); print('Borell constants',float(B1),float(B2))
Z10=t0*B1; Z9=c(9,0)*Z10; assert c(9,0)==R(8,105)
m1,m2=q[0],q[0]*q[1]
e1,e2,e3,e4=up(Z10*m1),up(Z9*m2),up(t0**3*B1*B2*R(8,105)),t0**2*B2
rest2=25344*e1+42240*e2+R(48048,5)*Z10+19712*Z9
rest3=25344*e1+1682560*e2+12936*Z10+1034880*Z9+344960*e3+49280*e4
print('rests',float(rest2),float(rest3))
def lin(cf,K):                 # int (cf0+cf1 r+..) dmu <= K S for all moments with M_{i+1}<=q_i M_i
    cf=[cf[i]-K*[S0,S1,S2,0,0][i] for i in range(5)]
    c3=cf[3]+max(cf[4],0)*q[3]; c2=cf[2]+max(c3,0)*q[2]; c1=cf[1]+max(c2,0)*q[1]; return cf[0]+max(c1,0)*q[0]<=0
def smallest(test,lo,hi):
    for _ in range(60):
        mid=(lo+hi)/2
        if test(mid): hi=mid
        else: lo=mid
    return hi
g2=smallest(lambda K: lin([-315+rest2,26334,36960,0,0],K) and 315+rest2<=K*S0,R(0),R(100))
g3=smallest(lambda K: lin([R(1365,4)+rest3,R(46431,2),0,0,0],K) and rest3+max(R(0),(1419880-K*S2-K*S1/q[1]))*m2<=K*S0,R(0),R(300))
print('g2=',float(g2),' g3=',float(g3))
L=[0,R(1118104,2066715),-R(27952,229635),R(3008,229635),-R(128,229635)]
T0=up(R(272,10))/2
for h0 in (8,):
    T1=up(R(185))/2+g2*T0/2
    tot=h0+L[3]*T1**2-L[4]*((up(R(5900))+g3*T0)*T1+R(315,2)/S0*T1**2)
    print('T0',float(T0),'T1',float(T1),'total',float(tot))
# ---- every number quoted in section A9.1 (6), (7) of the report
from itertools import zip_longest
def mul(a,b):
    r=[R(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def add(a,b): return [x+y for x,y in zip_longest(a,b,fillvalue=R(0))]
D3=mul(mul([R(1),R(3)],[R(1),R(3)]),[R(1),R(3)])           # (1+3r)^3
S=[S0,S1,S2]; sq=lambda p: mul(mul(p,p),[R(1),R(1)])       # p^2(1+r)
dom=lambda maj,num: all(x>=0 for x in add(mul(maj,D3),[-x for x in num]))
p1=[R(107),R(462),R(528)]; p2=[R(4439,100),R(5826,10),R(21915,10),R(26371,10)]; p3=[R(227,2),R(3311),R(3784)]; p4=[R(651,8),-R(14553,4),-R(122430)]
assert dom([R(272,10)*x for x in S],sq(p1))                                              # ||p1||^2 <= 27.2 S
m12=[R(5813),R(25390),R(150810),R(217500),R(257600)]; assert dom(m12,add([R(2,5)*x for x in sq(p1)],[R(5,8)*x for x in sq(p2)])) and lin(m12,16)
m3=[R(12883),R(1299500),R(530400),R(0),R(0)]; assert dom(m3,sq(p3)) and lin(m3,185)
m4=[R(6622),R(0),R(0),R(1764500000),R(0)]; assert dom(m4,sq(p4)) and 6622+max(R(0),1764500000*q[2]-5900*S2-5900*S1/q[1])*q[0]*q[1]<=5900*S0
assert eta2<R(4681,100) and t0<R(2549,100000) and B1==R(92,77) and B1<R(1195,1000) and B2<R(1736,1000)
y1,y2=t0*B1,t0**2*B2; assert y1<R(3046,100000) and y2<R(1128,10**6)
assert rest2<=1740 and rest3<=12636
assert lin([-315+R(1740),26334,36960,0,0],R(603,100)) and 315+1740<=R(603,100)*S0
assert lin([R(1365,4)+12636,R(46431,2),0,0,0],R(43)) and 12636+max(R(0),1419880-43*S2-43*S1/q[1])*m2<=43*S0
assert 50688**2<4*26334*R(288288,10) and 84480**2<4*36960*59136
T0=R(2608,1000); assert T0**2*4>=R(272,10)
T1=R(1467,100); assert up(R(185))/2+R(603,200)*T0<=T1
assert up(R(5900))+43*T0<=189
tot=8+L[3]*T1**2-L[4]*(189*T1+R(315,842)*T1**2); assert tot<R(1242,100)<14; print('all assertions of the report are true; total =',float(tot))
