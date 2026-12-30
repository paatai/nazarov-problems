# Curated by Paata Ivanisvili
# Appendix A of the paper: bounds for n > 240 used in c2.cpp (ball arithmetic; geometric comparison).
from flint import arb, ctx
ctx.prec = 200
r = arb(9)/10
def tail(weight, n0=240, ratio_pow=3):
    # sum_{n>n0} r^n n^3 * weight: ratio of terms <= r*(1+1/n0)^3
    q = r*(1+arb(1)/n0)**3; assert q < 1
    n = n0+1
    return weight*r**n*arb(n)**3/(1-q)
# |b_n| <= 110 sqrt(n)(5/6)^n <= 0.1*(9/10)^n for n > 240: check at 241 and monotone since (25/27)(1+1/n)^{1/2} < 1
n = 241; assert 110*arb(n).sqrt()*(arb(25)/27)**n < arb(1)/10
# A_s(n) = (s)_n/n! <= n^3 for s <= 7/2 and n >= 4 (ratio (n+s-1)/n <= (n+5/2)/n <= ((n+1)/n)^3 ... checked numerically at n = 4 and by the ratio)
def A(s, n):
    x = arb(1)
    for k in range(1, n+1): x = x*(s+k-1)/k
    return x
assert A(arb(7)/2, 4) < 64
for k in range(5, 1000): assert (k+arb(5)/2)/k <= (arb(k)/(k-1))**3
assert A(arb(5)/2, 4) < 16
for k in range(5, 1000): assert (k+arb(3)/2)/k <= (arb(k)/(k-1))**2      # A_{5/2}(n) <= n^2, n >= 4
# (for all k: 1+5/(2k) <= 1+3/(k-1) <= (k/(k-1))^3 and 1+3/(2k) <= 1+2/(k-1) <= (k/(k-1))^2)
t2 = tail(arb(21)/10*2000); assert t2 < 10
t1 = arb(21)/10*40*tail(arb(1))/240; assert t1 < arb("0.001")
t0 = arb(21)/10*8*tail(arb(1))/arb(240)**2; assert t0 < arb("0.000001")   # A_{3/2}(n) = (2n+1)theta_n <= 2 sqrt(n)
print("n>240: second derivative sums", t2.str(5), "< 10; W_y, W_q sums", t1.str(5), "< 1e-3; W sum", t0.str(5), "< 1e-6")
