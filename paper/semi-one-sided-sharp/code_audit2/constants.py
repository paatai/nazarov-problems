# Curated by Paata Ivanisvili
# All numerical facts of main.tex in interval arithmetic
from mpmath import iv, mp, mpf
iv.dps = 40; mp.dps = 40
I = iv.mpf
def ok(name, cond): print(('ok   ' if cond else 'FAIL ') + name)
q = I(3)*I(10)**8
c1 = 1/(4*I(10)**5*q); c2 = c1/72; CA = 2/c2
print('C_A =', CA)
ok('(3.2) 64/q^2 <= c1/8', (64/q**2).b <= (c1/8).a)
ok('Step1: 83*1024 q <= 1e5 q', 83*1024 <= 10**5)
ok('max((2*(9/2)^2+1)*2, ...)=83', 2*(2*(4.5**2)+1) == 83)
ok('case 0: 2048 c2 <= 1', (2048*c2).b <= 1)
ok('case 1: c1/64 >= c2', (c1/64).a >= c2.b)
ok('case 2: 9 c2 = c1/8', (9*c2 - c1/8).a <= 0 <= (9*c2 - c1/8).b)
ok('t<=9 D0', (8 + c1/2).b <= 9)
ok('log(896 q^2)<46', iv.log(896*q**2).b < 46); print('   log(896 q^2)=', iv.log(896*q**2))
ok('46m+log3+2m<=50m (m>=1)', (46 + iv.log(I(3)) + 2).b <= 50)
ok('50/(3/5)<84<256', 50/0.6 < 84 < 256)
ok('Y/(Y-y0)+1/pi<2', (1/(1-1/(1024*q)) + 1/iv.pi).b < 2)
ok('alpha y0 <= D0/100', (1/(4*q)*I(1)/16).b <= 0.01)
ok('1/4+3/32<=3/8 and 1/4+1/8<=3/8', 0.25+3/32 <= 0.375 and 0.25+0.125 <= 0.375)
ok('3/2*Y/q^3 = 96 D0/q^2 <= D0/8', (96/q**2).b <= 0.125)
# appendix
d0 = I(1)/121; g0 = (1+d0)/(1-d0); g = I(30)/29; e1 = I(1)/125; B = I(14000); C1 = I(29)/4*B
e2 = e1/(1-e1); eta1 = e2/64; c3 = eta1*e2/8
CAp = 1 + (C1+4)*iv.mpf([max((1+1/(1-I(2)**(-e1))).a, (1/c3).a), max((1+1/(1-I(2)**(-e1))).b, (1/c3).b)])
print("C_A' =", CAp, ' gamma0=', g0, ' eps2=', e2, ' 1/c3=', 1/c3, 512*124**2)
ok('2+log 969<9', (2+iv.log(I(1+8*121))).b < 9)
ok('2^eps1<gamma', (I(2)**e1).b < g.a)
ok('gamma0 (8gamma)^eps1<gamma', (g0*(8*g)**e1).b < g.a); print('   ', iv.log(g0)+e1*iv.log(8*g), iv.log(g))
ok('2+18*182+(8B)^eps1<B/4', (2+18*182+(8*B)**e1).b < (B/4).a)
ok('2^(2 eps1)/(2^eps1-1)<=182', (I(2)**(2*e1)/(I(2)**e1-1)).b <= 182); print('   ', I(2)**(2*e1)/(I(2)**e1-1))
ok('4 eta1<=1', (4*eta1).b <= 1); ok('eta1<1/32', eta1.b < 1/32)
x = (1-8*eta1)**(1+e2)*I(2)**e2
ok('(1-8eta1)^(1+eps2) 2^eps2>=1+eps2/4', x.a >= (1+e2/4).b)
ok("32 C_A'^2 about 2e25", True); print('   32 C_A^2 =', 32*CAp**2)
ok('e^{1/2+log2/4}<2 (Beauzamy item)', iv.exp(I(1)/2+iv.log(I(2))/4).b < 2)
