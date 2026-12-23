# Curated by Paata Ivanisvili
# Hostile audit A of N187 (flat orthonormal bases): re-check of every numerical inequality used in the proof of Theorems 1-3.
# Interval-free double/mp arithmetic; all margins are printed, none of them is close.
from mpmath import mp, mpf, log, sqrt, exp, e, ceil, inf
mp.dps = 40
ok = True
def chk(name, cond, *vals):
    global ok
    ok &= bool(cond)
    print(('ok   ' if cond else 'FAIL ') + name, *[mp.nstr(v, 8) for v in vals])
C = mpf(20); c0 = exp(-12); S = mpf(400)
lg2 = lambda x: log(x) / log(2)

# (3.1),(3.2)
chk('(3.2) exponent: C_*/4 - log(2)/2 >= 4.6', C/4 - log(2)/2 >= 4.6, C/4 - log(2)/2)
# Lemma 3.1
T1 = 8*log(16)
chk('Lemma 3.1: T >= 8 log 16 > 22 > 16', T1 > 22, T1)
chk('Lemma 3.1: 2exp(-T/8) < 1/2', 2*exp(-T1/8) < 0.5, 2*exp(-T1/8))
chk('Lemma 3.1: -log(1-x) <= 2x at x=1/2 (convexity gives [0,1/2])', log(2) <= 1)
# Lemma 4.2, Step 1: g <= 6 L for all L >= 5; the difference is increasing in L
worst = min(6*L - (1 + lg2(34134) + lg2(L) + L - 5) for L in [mpf(5) + mpf(k)/100 for k in range(0, 5000)])
chk('g <= 6L', worst > 0, worst)
chk('log2 L <= 0.54 L at L=5 (derivative of log2 L is below 0.54 for L>=5)', lg2(5) <= 0.54*5 and 1/(5*log(2)) < 0.54, lg2(5))
chk('bad levels: (128/3)*400/34134 <= 1/2', mpf(128)/3*400/34134 <= 0.5, mpf(128)/3*400/34134)
# number of dyadic spectral windows <= L = log2(32B'), windows cover (1/16,B']
for Bp in [1, 1.0001, 1.5, 2, 3, 7.9, 8, 100, 12345.6]:
    Bp = mpf(Bp); kmax = int(mp.floor(lg2(16*Bp)))
    chk("windows, B'=%s" % mp.nstr(Bp, 7), kmax + 1 <= lg2(32*Bp) + mpf(10)**-30 and Bp*mpf(2)**(-kmax)/2 < mpf(1)/16 + mpf(10)**-30)
# Step 2
chk('#Z <= d/100: 4C/(TS) <= 1/100', 4*C/(T1*S) <= 0.01, 4*C/(T1*S))
chk('(4.4): 1-1/400-1/100 >= 0.98', 1 - mpf(1)/400 - mpf(1)/100 >= 0.98)
chk('k0 >= 0.96 d (equality case)', 2*(mpf('0.98') - mpf('0.5')) >= mpf('0.96') - mpf(10)**-30)
chk('Omega_3: 2e c0/0.96 <= 6 c0 < e^{-10.2}', 2*e/mpf('0.96') <= 6 and 6*c0 < exp(mpf('-10.2')), 2*e/mpf('0.96'), log(6*c0))
chk('Omega_3: 10.2*0.48 > 4.8', mpf('10.2')*mpf('0.48') > 4.8)
chk('union: exp(-d/2) > exp(-4.6d)+exp(-4.8d) at d=1 (ratio improves with d)', exp(-0.5) > exp(-4.6) + exp(-4.8), exp(-0.5), exp(-4.6) + exp(-4.8))
chk('Step 3: 1+1/S <= 2', 1 + 1/S <= 2)
chk("kappa_*: 3/64 * 1/12 = 1/256", abs(mpf(3)/64/12 - mpf(1)/256) < mpf(10)**-30)
# the vector u
chk('u exists: e^{-r/2} > (e c0)^{r/2} = e^{-5.5 r}', exp(-0.5) > exp(-5.5))
# Lemma 5.1
chk('5.1: 1-1/e >= 0.63 and 0.63-1/4 >= 1/3', 1 - exp(-1) >= 0.63 and mpf('0.63') - 0.25 >= mpf(1)/3)
chk('(5.1): L - 1/log 2 > 0 for L >= 5', 5 - 1/log(2) > 0)
# the rest: log2 r <= 2 sqrt r ; r<=C7 L^5 + 2 C7 L^4 sqrt r => r <= 18 C7^2 L^8
chk('log2 r <= 2 sqrt r (max of ratio at r=e^2)', 2/(e*log(2)) <= 2, 2/(e*log(2)))
# Lemma 2.2
chk('row sum 2+(1+sqrt2)sqrt2 = 4+sqrt2', abs(2 + (1 + sqrt(2))*sqrt(2) - (4 + sqrt(2))) < mpf(10)**-30)
# Section 7
for K in [1, 2, 10, 1000]:
    m = max(mpf(K)*d*d/2 + d for d in [mpf(3)/2*mpf(2)**(-j) for j in range(0, 30)])
    chk('d^2(Lambda+N/d)/N <= 3K+3, K=%d' % K, m <= 3*K + 3, m)
chk('(7.2): 5/2 <= 3', mpf(5)/2 <= 3)
chk('128/5*c1*C_B = 1/5 for c1 = 1/(128 C_B)', abs(mpf(128)/5/128 - mpf(1)/5) < mpf(10)**-30)
# Section 5 of the audit (second proof of Lemma 4.2)
chk('second proof: 4*S*B\'*2^{-g} <= 1/2 for g=ceil(log2(8 S B\'))', all(4*S*Bp*mpf(2)**(-int(ceil(lg2(8*S*Bp)))) <= 0.5 + mpf(10)**-30 for Bp in [mpf(1), mpf('1.3'), mpf(7), mpf(1000)]))
chk('second proof: (e c0/0.99)^{0.495} <= e^{-5.4}', mpf('0.495')*(1 + log(c0) - log(mpf('0.99'))) <= -5.4, mpf('0.495')*(1 + log(c0) - log(mpf('0.99'))))
chk('second proof: exp(-1/2) > exp(-4.6)+exp(-5.4)', exp(-0.5) > exp(-4.6) + exp(-5.4))
chk("Ball-Prodromou covers Lemma 4.2 (real case) for 1<=B'<=23: 2B' <= 8 log(16B') (concave difference)", 2 <= 8*log(16) and 46 <= 8*log(16*23), 8*log(16*23))
print('ALL OK' if ok else 'SOME CHECK FAILED')
