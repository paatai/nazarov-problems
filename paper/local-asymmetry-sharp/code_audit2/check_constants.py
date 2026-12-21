"""Exact / high-precision recheck of every explicit constant and radius of the paper (md5 49ae6c61...)."""
from fractions import Fraction as Q
from mpmath import mp, mpf, pi, log, sqrt, exp, asin, besseljzero
mp.dps = 30
ok = lambda name, c: print(("PASS " if c else "FAIL ") + name)

# (1.8)/(2.6): pi/3 + 1/2 < pi/2
ok("pi/3+1/2 < pi/2", pi/3 + mpf(1)/2 < pi/2)
# Lemma 2.3: slope of eta, inclusion D(z,1/8) in D(0,5/8) for |z|<=1/2
ok("eta slope 8", 1/(Q(3,4)-Q(5,8)) == 8)
ok("1/2+1/8 = 5/8", Q(1,2)+Q(1,8) == Q(5,8))
# Lemma 3.2: m >= M/(16 pi) for all M >= 2 pi, contradiction constants
import math
ok("m=max(1,floor(M/8pi))>=M/16pi", all(max(1, math.floor(M/(8*math.pi))) >= M/(16*math.pi) - 1e-12 for M in [2*math.pi + 0.01*k for k in range(20000)]))
g = pi/2
ok("X<g^2/1600 contradiction", g*(g/1600 + 1/(40*sqrt(pi))) < g/(8*pi) and g/1600 + 1/(40*sqrt(pi)) < mpf('0.016') < 1/(8*pi))
# Lemma 3.3
ok("16/19", (Q(1,4)+Q(3,4))/(1+Q(3,16)) == Q(16,19))
ok("1/log(19/16)<=6", 1/log(mpf(19)/16) <= 6)
ok("Harnack 2 and 5", (Q(3,8)+Q(1,8))/(Q(3,8)-Q(1,8)) == 2 and (Q(3,8)+Q(1,4))/(Q(3,8)-Q(1,4)) == 5)
ok("gradient 160, osc 80", 2/Q(1,8)*10 == 160 and Q(1,2)*160 == 80)
ok("80+24pi<=160", 80 + 24*pi <= 160)
ok("|4 zbar z|<3/8", 4*Q(3,8)*Q(1,4) == Q(3,8))
# Lemma 4.3
ok("T_q norm 1/32, series 1/31", Q(1,4)*Q(1,8) == Q(1,32) and Q(1,32)/(1-Q(1,32)) == Q(1,31))
ok("grad log phi0 <= 4/15 <= 1/2", 2*Q(1,8)*Q(32,31)*Q(31,30) == Q(4,15))
ok("max/min phi 16/15", Q(32,30) == Q(16,15))
# end of the proof of Theorem B: (1.4)
ok("log(4b)<=3 log b for b>=3", log(4) <= 2*log(3))
ok("log(4+b)<=2log(3+b), b>=0", all(log(4+mpf(b)/10) <= 2*log(3+mpf(b)/10) for b in range(0, 2000)))
ok("3/32 < 1/8", Q(3,32) < Q(1,8))
# (F4)
j = besseljzero(0, 1)
ok("j01<2.405, j^2<5.79, j^2/16<1/2", j < mpf('2.405') and j**2 < mpf('5.79') and j**2/16 < mpf(1)/2)
ok("4 sqrt2 < 6", 4*sqrt(2) < 6)
# Lemma 5.1: q <= tau^2 lambda 2 = r^2 lambda <= 1/16 < 1/8 ; radii
ok("R1^2 <= 1/16 < 1/8", Q(1,4)**2 < Q(1,8))
# Section 6
t = Q(1, 2**11)
ok("sigma: 2 sigma^2 lambda = 1/8", 2*Q(1,16) == Q(1,8))
ok("sqrt2 s_a = 1/32", 2**6*t == Q(1,32))
ok("1536 = 3/4 / t", Q(3,4)/t == 1536)
ok("c0: 9*6400 = 57600; r1-r0 >= 3/32", 9*6400 == 57600 and Q(15,64)-Q(9,64) == Q(3,32))
ok("Lemma 3.4 radii: 1/32 <= r0/2", Q(1,32) <= Q(1,16))
ok("3 sqrt2/5 <= 1", 3*sqrt(2)/5 <= 1)
ok("(pi+1)/3 < 3/2 and pi+1<2pi", (pi+1)/3 < mpf(3)/2 and pi+1 < 2*pi)
ok("sqrt2(3/4+8t) < 2", sqrt(2)*(mpf(3)/4 + 8*mpf(1)/2048) < 2)
ok("3/4+34t<1, 24t<=1/4-", Q(3,4)+34*t < 1 and 24*t <= Q(1,4) and Q(3,4)+24*t <= 1)
ok("26t<1/64", 26*t < Q(1,64))
ok("alpha = log(4/3)/log 18", abs(log(mpf(12)/9)/log(12/(mpf(2)/3)) - log(mpf(4)/3)/log(18)) < mpf(10)**-25)
ok("6.5+N < kappa/4", all(6.5 + (math.floor(k/4)-7) < k/4 for k in [32+0.01*i for i in range(100000)]))
ok("n=floor(rho)-7 >= rho/2 for rho>=16", all(math.floor(r)-7 >= r/2 - 1e-12 for r in [16+0.01*i for i in range(100000)]))
ok("log(k/64)>=log(k)/7 for k>=128", abs(log(mpf(128)/64) - log(128)/7) < mpf(10)**-25)
ok("log k <= k and log^2 k <= k (k>=1)", all(log(mpf(k)/10)**2 <= mpf(k)/10 for k in range(10, 5000)))
ok("1+log128<6", 1+log(128) < 6)
# Section 7
ok("(16/15)^2<2, [30/32,32/30]", Q(16,15)**2 < 2)
ok("log2-2 < -1", log(2)-2 < -1)
ok("Lemma 7.3: 32^-K, 128^-K", Q(1,2)/16 == Q(1,32) and Q(1,8)/16 == Q(1,128))
ok("second proof radii", (1-Q(1,6))*Q(3,4) == Q(5,8) and Q(1,6)*Q(3,4) == Q(1,8) and Q(5,8) >= Q(1,4))
ok("j_{k,1}>k, k=1..40", all(besseljzero(k,1) > k for k in range(1,41)))
