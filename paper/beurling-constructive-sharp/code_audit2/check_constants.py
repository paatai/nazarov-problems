# Curated by Paata Ivanisvili
# Independent recomputation of every numerical constant used in the proofs (mpmath, 30 digits).
from mpmath import mp, mpf, log, exp, e, pi, sqrt, sin, cos, quad, inf, nsum, zeta
mp.dps = 30
ok = True
def chk(name, cond, val=''):
    global ok
    ok = ok and bool(cond)
    print(('OK   ' if cond else 'FAIL '), name, val)

# Section 2
chk('3 sqrt3 pi e < 45', 3*sqrt(3)*pi*e < 45, mp.nstr(3*sqrt(3)*pi*e, 8))
chk('sqrt2 pi <= 5', sqrt(2)*pi <= 5, mp.nstr(sqrt(2)*pi, 8))
# Section 3
chk('log(45/2pi) > 1.9', log(45/(2*pi)) > mpf('1.9'), mp.nstr(log(45/(2*pi)), 8))
chk('log(2/(1-e^-5)) <= 0.71 and 1-e^-5>0.99', log(2/mpf('0.99')) <= mpf('0.71') and 1-exp(-5) > mpf('0.99'))
chk('9 exp(-5/2) < 1', 9*exp(-mpf(5)/2) < 1, mp.nstr(9*exp(-mpf(5)/2), 6))
chk('nu_k >= mu_k/2 at mu=5', 5-log(2) >= mpf(5)/2)
chk('(beta) 9 <= e^5', 9 <= exp(5))
chk('(gamma) 5 sqrt2 + e^{-5/2} <= 9', 5*sqrt(2)+exp(-mpf(5)/2) <= 9)
chk('16e*27 <= 1175', 16*e*27 <= 1175, mp.nstr(16*e*27, 8))
chk('2400 >= 2*1175', 2400 >= 2*1175)
chk('6000 >= 74*81', 6000 >= 74*81, 74*81)
chk('log 12 <= 0.83*3', log(12) <= mpf('0.83')*3, mp.nstr(log(12), 8))
chk('16e*0.83 <= 36.2', 16*e*mpf('0.83') <= mpf('36.2'), mp.nstr(16*e*mpf('0.83'), 8))
chk('36.2/74 <= 1/2', mpf('36.2')/74 <= mpf(1)/2)
chk('16e*27*log12 <= 2920 <= 3000', 16*e*27*log(12) <= 2920 and 2*2920 <= 6000, mp.nstr(16*e*27*log(12), 8))
chk('log(6000/148) > 3.7', log(mpf(6000)/148) > mpf('3.7'), mp.nstr(log(mpf(6000)/148), 6))
chk('1/log(4/3) <= 3.5', 1/log(mpf(4)/3) <= mpf('3.5'), mp.nstr(1/log(mpf(4)/3), 6))
chk('800/74/144 y^2 log y <= y^3 for y>=12', mpf(800)/74/144*log(12) <= 12)
chk('5+6000 pi <= 19000', 5+6000*pi <= 19000, mp.nstr(5+6000*pi, 9))
chk('1/5+log4 < 1.6 = 6.4/4', mpf(1)/5+log(4) < mpf('1.6'))
chk('1+1/2+1/3+1/4 < 3', 1+mpf(1)/2+mpf(1)/3+mpf(1)/4 < 3)
# Section 4
y = mpf(49)
val = e*(mpf(1)/5+(3*log(y)+4)/y)
chk('sigma < 1.42 < pi/2', val < mpf('1.42') < pi/2, mp.nstr(val, 8))
chk('1/pi - eta >= 1/4', 1/pi - exp(-10)/(2*pi*49**2) >= mpf(1)/4)
chk('2 log 13 >= 5', 2*log(13) >= 5, mp.nstr(2*log(13), 6))
chk('exp(-e) <= 1/13', exp(-e) <= mpf(1)/13, mp.nstr(exp(-e), 6))
# Section 5
chk('1+e^-5 <= e^0.01', 1+exp(-5) <= exp(mpf('0.01')))
chk('log2 <= 0.7 => Lam-log2 >= s+1.3', log(2) <= mpf('0.7'))
chk('e^-1+e^-3 < 1', exp(-1)+exp(-3) < 1)
# Section 6
chk('p >= 79/14 > 5', mpf(79)/14 > 5, mp.nstr(mpf(79)/14, 6))
chk('5 zeta(2) < 10', 5*zeta(2) < 10)
chk('1/(8e A1^2) < 1/32 at A1=16', 1/(8*e*256) < mpf(1)/32)
c0 = mpf(1)
t = mpf(80)
for i in range(0, 200):
    c0 *= (1-1/(16*t))/((1+mpf(2)**(-i))*(1+2/t)); t *= 16
chk('c_0 = prod p_i/16 > 0', c0 > mpf('0.19'), mp.nstr(c0, 6))
# Section 7
chk('(39/40)/(2*7/5) >= 1/3', mpf(39)/40/(mpf(14)/5) >= mpf(1)/3, mp.nstr(mpf(39)/40/(mpf(14)/5), 6))
# Section 8
chk('2^{1.05} < 2.1', mpf(2)**mpf('1.05') < mpf('2.1'), mp.nstr(mpf(2)**mpf('1.05'), 6))
chk('log 1.05 < 10/11', log(mpf('1.05')) < mpf(10)/11)
chk('4B L1 - 2 >= 11 L1 for B>=3, L1>=5', 4*3*5-2 >= 55)
print('ALL OK' if ok else 'SOME FAILED')
