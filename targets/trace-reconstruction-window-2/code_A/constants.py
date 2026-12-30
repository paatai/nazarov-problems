# Curated by Paata Ivanisvili
# N203, constructor A (window 2): interval-arithmetic check of the numerical facts of Lemma 5.3 and Section 7.
from mpmath import iv, mp
mp.dps = 30; iv.dps = 30
pi = iv.pi
def at(x): return iv.atan2(iv.mpf(x), iv.mpf(1))
rho = iv.mpf('2.12'); wmax = iv.mpf('2.0023')
c = 1 - (4/pi)*at(iv.exp(-pi/rho))
cp = iv.mpf('0.7150')                     # c' used in the text (must be <= c - 0.0005)
print("c(2.12) =", c, " c-0.0005 >= 0.7150 :", (c - iv.mpf('0.0005')).a >= cp.b)
# window mass mu(W) at centre |w|/s_1 = 2.0023 (decreasing in |w|)
muW = (at(rho - wmax) + at(rho + wmax))/pi
print("mu(W) at 2.0023 =", muW, " >= 0.4615 :", muW.a >= iv.mpf('0.4615').b)
# derivative sign in |w|: d/dw [atan(rho-w)+atan(rho+w)] = 1/(1+(rho+w)^2) - 1/(1+(rho-w)^2) < 0 for w>0 : trivial since |rho-w|<rho+w
m = iv.mpf('0.4615'); Tp = iv.mpf('5.79')
beta = m - (2*m + cp/2)**2/(8*cp)
print("beta(0.4615) =", beta, " >= 0.1748 :", beta.a >= iv.mpf('0.1748').b)
print("c'/4 =", cp/4, "; T' * min(c'/4, beta) >= ", (Tp*beta), " > 1.012 :", (Tp*beta).a > iv.mpf('1.012').b,
      "; c'T'/4 =", cp*Tp/4, "> 1.002 :", (cp*Tp/4).a > iv.mpf('1.002').b)
# vertex R* < T'/2 at mu=0.4615  <=> mu < 3c'/4
print("0.4615 < 3c'/4 :", m.b < (3*cp/4).a)
# tail of the Cauchy measure outside [-C2 s1, C2 s1], centre <= 2.0023, C2 = 2600
C2 = iv.mpf('2600')
tail = (at(1/(C2 - wmax)) + at(1/(C2 + wmax)))/pi
print("tail(C2=2600) =", tail, " <= 0.00025 :", tail.b <= iv.mpf('0.00025').a)
print("log2(5.84) =", iv.log(iv.mpf('5.84'))/iv.log(2), " < 2.5461 :", (iv.log(iv.mpf('5.84'))/iv.log(2)).b < iv.mpf('2.5461').a)
print("exponent of Y after transfer: log2(5.84)+0.001 =", iv.log(iv.mpf('5.84'))/iv.log(2) + iv.mpf('0.001'))
# conversion margin (W4): N_int*(e^{(0.005-mu)E}+V e^{-20E}) with log N_int, log V <= 0.01E, mu = T+0.04
T = iv.mpf('5.8')
print("(W4) exponents: -(mu-0.015) =", -(T + iv.mpf('0.04') - iv.mpf('0.015')), " < -T :", (-(T + iv.mpf('0.025'))).b < (-T).a)
