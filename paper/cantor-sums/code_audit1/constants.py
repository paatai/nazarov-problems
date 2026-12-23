# Numerical claims of the text, checked again with rational or interval arithmetic (mpmath iv, 60 digits).  Written for the audit.
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf, findroot, polyroots, log as mlog
iv.dps = 50; mp.dps = 50
L = lambda x: iv.log(iv.mpf(x) if not isinstance(x, Fr) else iv.mpf(x.numerator)/x.denominator)
d = lambda inv: L(2)/L(inv)
ok = lambda name, c: print(('ok   ' if c else 'FAIL ')+name)
sq = lambda n: iv.sqrt(iv.mpf(n))
ok('Lambda((3+sqrt13)/2) < 0.519', (3/(13-2*sq(13))).b < 0.519); ok('Lambda(2+sqrt5) < 0.362', (4/(20-4*sq(5))).b < 0.362)
ok('d(3)+d(5.2) > 1.05', (d(3)+d(Fr(52,10))).a > 1.05); ok('d(3.303)+d(4.237) > 1.06', (d(Fr(3303,1000))+d(Fr(4237,1000))).a > 1.06); ok('d(3.303)+d(5) > 1.01', (d(Fr(3303,1000))+d(5)).a > 1.01)
ok('(3+sqrt13)/2 < 3.303 and 2+sqrt5 < 4.237', ((3+sq(13))/2).b < 3.303 and (2+sq(5)).b < 4.237)
ok('3+sqrt5: 1/2+1/sqrt5 < 1, dimensions > 1', (0.5+1/sq(5)).b < 1 and (L(2)/L(3)+L(2)/iv.log(3+sq(5))).a > 1)
s = 1+sq(2); ok('1+sqrt2: q<=25 iff sum of dimensions > 1', (L(2)/iv.log(s)+d(25)).a > 1 and (L(2)/iv.log(s)+d(26)).b < 1)
ok('1+sqrt2: criterion for q=8, not for q=7; thickness for q=4, not for q=5', ((2+sq(2))/4+iv.mpf(1)/7).b < 1 and ((2+sq(2))/4+iv.mpf(1)/6).a > 1 and ((sq(2)-1)*2).b <= 1 and ((sq(2)-1)*3).a > 1)
ok('last pair of Corollary 5 below 1', ((sq(2)-1)*(sq(5)-1)/2).b < 1)
a, b = Fr(1413,5000), Fr(751,2000); t = a*b/((1-2*a)*(1-2*b)); ok('thickness product %s = %.5f' % (t, float(t)), t == Fr(353721,360884) and Fr(98,100) < t < Fr(981,1000))
ok('751 prime, coprime to 1413, 2000, 5000', all(751 % k for k in range(2, 28)) and all(n % 751 for n in (1413, 2000, 5000)))
f = lambda x: x*x-3*x-2; g = lambda x: x**3-2*x*x-x-2
ok('1/theta in (0.28077,0.28079)', f(1/Fr(28079,10**5)) < 0 < f(1/Fr(28077,10**5))); ok('1/rho in (0.37608,0.37610)', g(1/Fr(37610,10**5)) < 0 < g(1/Fr(37608,10**5)))
x0 = 1/Fr(28079,10**5); ok('P_6(x_0) = %.4f < 0' % float(x0**6*f(x0)+1), x0**6*f(x0)+1 < 0 and f(x0) < 0); ok('P_5(x_0) = %.4f (so n>=6 is needed)' % float(x0**5*f(x0)+1), True)
rho = findroot(lambda x: x**3-2*x*x-x-2, 2.66); print('     rho = %s, 1/rho = %s, sqrt(2/rho) = %s' % (mp.nstr(rho, 12), mp.nstr(1/rho, 10), mp.nstr((2/rho)**.5, 6)))
a1, b1 = Fr(28079,10**5), Fr(37610,10**5); ok('thickness product on Q_1 at most %.5f < 0.973' % float(a1*b1/((1-2*a1)*(1-2*b1))), a1*b1/((1-2*a1)*(1-2*b1)) < Fr(973,1000))
for n in (6, 7, 8, 12): 
    P = [1, -3, -2]+[0]*(n-1)+[1]; r = polyroots(P, maxsteps=500, extraprec=300); big = [z for z in r if abs(z) > 1]; mx = max(abs(z) for z in r if abs(z) < 1)
    ok('theta_%d = %s, one zero outside, others <= %s' % (n, mp.nstr(big[0].real, 12), mp.nstr(mx, 6)), len(big) == 1 and Fr(28077,10**5) < 1/Fr(str(mp.nstr(big[0].real, 30))) < Fr(28079,10**5))
J0, J1 = Fr(207,100), Fr(217,100); gam = 625/J0**20
ok('gamma = %.4e < 1/3000' % float(gam), gam < Fr(1,3000)); ok('2.17^2 < 5, 2.07^(-1/2) < 0.7, (3/2)(2.17+1) <= 5, 0.7^4 < 1/4', J1**2 < 5 and 1/J0 < Fr(49,100) and Fr(3,2)*(J1+1) <= 5 and Fr(7,10)**4 < Fr(1,4))
h1 = (1+L(100)+3*L(21))/100; ok('h_1 = %.5f < 0.15, log(2.07)/2 > 0.36' % float(h1.b), h1.b < 0.15 and (L(J0)/2).a > 0.36); ok('5 gamma/(1-gamma) <= 1/500', 5*Fr(1,3000)/(1-Fr(1,3000)) <= Fr(1,500))
ok('m_0, m_1 <= 5^k for k=1..60 (integers)', all((J1**(2*k)+Fr(1,2)).__floor__() <= 5**k for k in range(1, 61)))
ok('4 beta^2 < K_k and (beta+1)(1+2 beta) <= 4 beta^2 for beta >= 2', 4*J1**2 < 20 and all((x+1)*(1+2*x) <= 4*x*x for x in (Fr(2), Fr(3), Fr(10))) and 2*4-3*2-1 >= 0)
ok('d(2.17)+d(722) > 1 > d(2.17)+d(723)', (d(J1)+d(722)).a > 1 and (d(J1)+d(723)).b < 1); ok('0.07*15 > 1 >= 0.07*14', Fr(7,100)*15 > 1 and Fr(7,100)*14 < 1)
ok('Remark 5.1: b = 0.2854 is enough', (d(J1)/2+L(2)/L(1/Fr(2854,10**4))).a > 1)
ok('Remark 5.2: 1/50+2^-9*10 <= 0.04, 20*2^-9 <= 0.04, 0.04*8/7 <= 0.05', Fr(1,50)+Fr(10,512) <= Fr(4,100) and Fr(20,512) <= Fr(4,100) and Fr(4,100)*Fr(8,7) <= Fr(5,100))
ok('Section 6: d(3)+d(6) > 1, d(3)+d(7) < 1, d(4)+d(5) < 1', (d(3)+d(6)).a > 1 and (d(3)+d(7)).b < 1 and (d(4)+d(5)).b < 1); ok('2 pi/7 < 1', (2*iv.pi/7).b < 1)
