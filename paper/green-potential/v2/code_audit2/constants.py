"""Independent recomputation of every displayed constant of Section 8 of v2/main.tex (mpmath, 40 digits)."""
from mpmath import mp, mpf, log, pi, sqrt, asin, nsum, inf, cot
mp.dps = 40
c0 = mpf(3)**-6
al = log(2)/log(3)
ka = mpf(1)/100
rho = c0/8
eps = lambda N: c0**2*mpf(9)**-N/16
lam = lambda N: mpf(8)**-N
ell = lambda N: c0/4*lam(N)*mpf(3)**-N
uN = lambda N: eps(N)/16
aN = lambda N: ka*N**2*lam(N)
bN = lambda N: ka*mpf(2)**(-mpf(N)/2)
ok = []
def chk(name, val, bound, le=True):
    good = (val <= bound) if le else (val >= bound)
    ok.append(good)
    print(f"{'OK ' if good else 'BAD'} {name}: {mp.nstr(val, 12)} {'<=' if le else '>='} {mp.nstr(bound, 12)}")

# Lemma 8.7(i): gap between B_N and B_{N+1}
for N in range(1, 60):
    g = mpf(2)**-N/8 - mpf(25)/128*lam(N)
    assert g >= mpf(39)/512*mpf(2)**-N
print("OK Lemma 8.7(i) gap >= 39/512 2^-N for N<60")
# Lemma 8.7(iii): N^2 <= (4 sqrt2)^N
assert all(N**2 <= (4*sqrt(2))**N for N in range(1, 200))
# Lemma 8.8
chk("384/c0+514.1+145+100pi", 384/c0 + mpf('514.1') + 145 + 100*pi, mpf('2.81e5'))
chk("25pi^2/(48kappa)", 25*pi**2/(48*ka), mpf('514.1'))
chk("sum_N kappa^-1 2^{N/2}(9/8 8^-N + 2^{-N-1})", nsum(lambda N: 2**(N/2)*(mpf(9)/8*8**-N + 2**(-N-1)), [1, inf])/ka, 145)
chk("int u^-1 dm", (384/c0 + mpf('514.1') + 145 + 100*pi)/pi, 9e4)
# Prop 8.9
CV = 2*(16/c0**2)**(1-al)
chk("C_V", CV, 722)
vals = [CV*(mpf(9)/4)**M*aN(M) for M in range(1, 40)]
print("   argmax M =", 1+vals.index(max(vals)))
chk("max C_V(9/4)^M a_M", max(vals), mpf('2.2845'))
S = nsum(lambda M: 2*bN(M) + 8*ka*mpf(4)**-M, [1, inf])
chk("sum(2b_M+8k4^-M)", S, mpf('0.0750'))
chk("||H||^2_{u,v}", 2*max(vals) + 2/pi**2*S, mpf('4.585'))
# Prop 8.10
sN2 = nsum(lambda N: N**2*(mpf(3)/8)**N, [1, inf])
chk("sum N^2(3/8)^N == 264/125", abs(sN2 - mpf(264)/125), mpf('1e-30'))
s1 = nsum(lambda N: lam(N)*aN(N)/ell(N), [1, inf])
chk("sum lam a/ell", s1, mpf('61.59'))
chk("sum 2 b_N", nsum(lambda N: 2*bN(N), [1, inf]), mpf('0.0483'))
from fractions import Fraction as Fr
C0 = Fr(1, 729)
for N in range(1, 400):
    e = C0**2/(16*9**N); l = C0/4/(8**N*3**N)
    assert (e/16)*(2**N-1)*2*l <= C0**3/512/Fr(108)**N
sD = nsum(lambda N: uN(N)*(2**N-1)*2*ell(N), [1, inf])
chk("sum u_N|D_N|", sD, mpf('1e-13'))
for N in range(1, 60):
    s = sum(mpf(2)**-M for M in range(1, N)) + 4**N*nsum(lambda M: mpf(8)**-M, [N+1, inf])
    assert s <= mpf(8)/7
wu = mpf(1)/16 + 2304/(35*pi**2)*sD + 9/(5*pi**2)*(4*s1 + nsum(lambda N: 2*bN(N) + 8*ka*mpf(4)**-N, [1, inf]))
chk("||H||^2_{w,u}", wu, mpf('45.01'))
chk("total", mpf('4.585') + mpf('45.01') + ka**2, mpf('49.6'))
# Lemma 8.12
Xi = lambda N: 4/pi*(4*ka/c0*N**2*(mpf(3)/8)**N + ka*mpf(2)**(-mpf(N)/2) + 4*ka*mpf(4)**-N)
for N in range(2, 300):
    assert Xi(N+1) <= Xi(N)
chk("Xi_13/8^13", Xi(13), mpf('0.0184'))
# check Xi formula against definition
for N in (13, 20):
    d = 4/pi*(aN(N)/ell(N) + bN(N)*8**N + 4*ka*2**N)/8**N
    assert abs(d - Xi(N)) < mpf('1e-30')
# gammas, thetas
g1 = 2*pi*rho**2/225
g2 = lambda N: pi*c0**2*rho/384*mpf(6)**-N
chk("gamma1", g1, mpf('8.3e-10'))
chk("gamma2(13)", g2(13), mpf('1e-21'))
for N in (13, 20):
    assert abs(uN(N)*2*pi*rho/3*(mpf(3)/2)**N - g2(N)) < mpf('1e-60')
g3 = g1/6 + g2(13)/3
ta = (1-g1)/(1+g3)
tb = 1 - 25*pi/192
td = 2/(2 + 25*pi/(512*sqrt(2)) + pi/16)
chk("theta_a", ta, 1-mpf('1e-9'), le=False)
chk("theta_b", tb, mpf('0.5909'), le=False)
chk("theta_d", td, mpf('0.8677'), le=False)
chk("theta prod", ta*tb*td, mpf('0.5127'), le=False)
# Lemma 8.15
chk("w~(zeta0)", 9/(5*pi) + ka + 1152/(35*pi)*mpf(8)**-13, mpf('0.583'))
chk("v~(zeta0)", 1/pi + ka + 128/(7*pi)*mpf(8)**-13, mpf('0.3284'))
chk("4/((1/2+rho/3)^2+1)", 4/((mpf(1)/2 + rho/3)**2 + 1), mpf('3.1998'), le=False)
X = 4*(rho/3)/(1-rho/3)**2
chk("X max", X, mpf('2.3e-4'))
chk("G lower const", mpf('3.1998')/(2*(1+mpf('2.3e-4'))), mpf('1.5995'), le=False)
# Lemma 8.16
c5 = (1-g1)*tb*24/(625*pi**2)
c6 = c5/40
Cup = (mpf(14)/13)**2*8/(2-al)*(7*c0/24)**(al-2)
chk("c5", c5, mpf('2.29e-3'), le=False)
chk("C_up", Cup, mpf('3.05e5'))
chk("arcsin(1/20)<pi/12", asin(mpf(1)/20), pi/12)
Xb = 1600*sqrt(3)/2*(sqrt(3)/2 - mpf(1)/20)
chk("X in Delta", Xb, 1130, le=False)
chk("1/2 log(1131)", log(1+mpf(1130))/2, mpf('3.515'), le=False)
chk("K const 3.515/(1.1025*400)*pi", mpf('3.515')*pi/(mpf('1.1025')*400), mpf(1)/40, le=False)
chk("eps_N <= d/14 i.e. c0 3^-N <= 1", c0*3**-1, 1)
chk("1/(24 c0)>=1", 1/(24*c0), 1, le=False)
chk("x cot x at 1 > 1/2", cot(1), mpf(1)/2, le=False)
# Prop 8.17
c82 = mpf(1)/25*tb**2*(mpf(96)/625)**2*(pi/4+mpf(1)/2)*rho**2/pi**3
c83 = mpf(3)/25*(1-g1)**2*(pi/4+mpf(1)/2)*log(3)/pi**3
c85 = pi**2*td*log(3)/(2*Cup)*c5*c6
c86 = pi**2/(576*(1+g3))*c5*c6*rho**2
chk("c82", c82, mpf('4.0e-13'), le=False)
chk("c83", c83, mpf('5.46e-3'), le=False)
chk("c85", c85, mpf('2.0e-12'), le=False)
chk("c86", c86, mpf('6.6e-17'), le=False)
# prefactor identities in the proof
assert abs(mpf(3)/2*mpf(16)/25*mpf(3)/8/9 - mpf(1)/25) < mpf('1e-35')
chk("ratio 8.2", mpf('4.0e-13')/mpf('0.3284'), mpf('1.2e-12'), le=False)
chk("ratio 8.3", mpf('5.46e-3')/mpf('0.583'), mpf('9.3e-3'), le=False)
chk("ratio 8.5", mpf('2.0e-12')/mpf('0.583'), mpf('3.4e-12'), le=False)
chk("ratio 8.6", mpf('6.6e-17')/mpf('0.3284'), mpf('2.0e-16'), le=False)
# exact ratios with unrounded constants
print("   exact ratios:", mp.nstr(c82/mpf('0.3284'), 6), mp.nstr(c83/mpf('0.583'), 6), mp.nstr(c85/mpf('0.583'), 6), mp.nstr(c86/mpf('0.3284'), 6))
# geometry: 32 eps_N <= rho 3^-N, 63/128>=3/8, |S'| >= pi/32 R^2
chk("16 c0 3^-1 <= 1", 16*c0/3, 1)
# Lemma 8.18 remark: N^2 lam/(2 eps) = 8/c0^2 N^2 (9/8)^N
for N in (1, 5, 13):
    assert abs(N**2*lam(N)/(2*eps(N)) - 8/c0**2*N**2*(mpf(9)/8)**N) < mpf('1e-20')*N**2*lam(N)/(2*eps(N))
for N in range(1, 400):
    e = C0**2/(16*9**N); L = Fr(1, 8**N); l = C0/4*L/3**N
    assert (2**N-1)*2*l < C0/2/Fr(12)**N
    assert 5*L*e <= l
    assert 2*C0*L/3**N - L*e > 5*L*e
    assert 4*L*e <= 1
print("OK Lemma 8.18 remark / Cor 8.19 geometric inequalities N<400")
print("ALL OK" if all(ok) else "SOME FAILED", len(ok), "checks")
