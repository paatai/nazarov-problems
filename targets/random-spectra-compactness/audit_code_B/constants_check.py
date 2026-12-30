# Curated by Paata Ivanisvili
# Elementary numerical inequalities used in constructor_B.md (Sections D, E, F, H), with 30 digits.
from mpmath import mp, mpf, sqrt, nsum, inf, e, log, exp, floor, ceil
mp.dps = 30
r = 1/sqrt(2)
S0 = 1/(1-r)
print("(beta)  (sum 2^{-j/2})^2 <= 12 :", S0**2)
print("(gamma1) sqrt2*2*2*sum_{i>J}2^{-i/2} * 2^{J/2} <= 14 :", sqrt(2)*4*r/(1-r))
print("(gamma2) sqrt2*sum_{i>=1}2^{-i/2} <= 4 :", sqrt(2)*r/(1-r))
print("(gamma2) sum_k 2^{-k/2}((k+1)^{1/2}+4) <= 20 :", nsum(lambda k: r**k*(sqrt(k+1)+4), [0, inf]))
print("(H.3) sum_{i>j} 2^{-(i-j)/2} * 2 <= C*3? (2.414*||gamma||*||Gamma||<=2.414*2):", r/(1-r))
# Section D constants for a few (delta,p): check each requirement
def constants_D(delta, p):
    b = 1-p
    C1 = sqrt(96/b)
    J = 1
    while 28*C1*mpf(2)**(-mpf(J)/2) > delta/8: J += 1
    d1 = delta/(16*(2*J+1))
    C3 = 8*C1**2/d1**2
    th = b*d1**2/288
    rho = th*d1**2/(512*C3)
    om = b*rho/8; th4 = b*rho/128
    eps = sqrt(th4*om/32)
    C2 = max(C3, 320/(b*d1**2))
    C4 = 160/(b*rho)
    C = 256*C4/delta**2
    while 12*C2/C + 80*C1/sqrt(C) > delta/8: C *= 2
    # checks
    ok = []
    ok.append(abs(2/C3 - d1**2/(4*C1**2)) < 1e-20)
    ok.append(1/C2 <= 1/C3)
    ok.append(64*C3*rho/(th*d1**2) <= mpf(1)/8 + mpf(10)**-20)
    ok.append(abs(9*th - b*d1**2/32) < mpf(10)**-25)
    ok.append(b*d1**2*C2/32 >= 10 - mpf(10)**-20)
    ok.append(b*rho*C4/16 >= 10 - mpf(10)**-20)
    ok.append(b*C1**2/8 >= 12 - mpf(10)**-20)
    ok.append(4*C4/C <= delta**2/64*(1+mpf(10)**-25))
    ok.append(4*eps**2/(th4*om) <= mpf(1)/8 + mpf(10)**-20)
    ok.append(8*th4 <= b*rho/16 + mpf(10)**-25)
    return dict(J=J, d1=mp.nstr(d1,5), C3=mp.nstr(C3,5), theta=mp.nstr(th,5), rho=mp.nstr(rho,5), eps=mp.nstr(eps,5), C2=mp.nstr(C2,5), C4=mp.nstr(C4,5), C=mp.nstr(C,5), all_ok=all(ok))
for (d,p) in [(mpf(1)/2, mpf(6)/10), (mpf(1)/10, mpf(9)/10), (mpf(1)/100, mpf(3)/10)]:
    print("D constants", mp.nstr(d,3), mp.nstr(p,3), constants_D(d,p))
# Section F
print("Lemma 8: 6*(1+1+2)+4 =", 6*4+4, " eta_A/4 = 28 eps_2 with eps_2=eta_A/112")
print("(1+sqrt2*tau)^2 <= 2 at tau=1/4:", (1+sqrt(2)/4)**2)
print("Case I: 3*(2+15/112) <= 7:", 3*(2+mpf(15)/112))
print("Case II: 3(2+1/112) <= 9:", 3*(2+mpf(1)/112))
t = mpf(1)/4
print("(F.9): (6tau^2+2*sqrt(30)*tau)/tau <= 18:", 6*t+2*sqrt(30))
print("t_v check: (1+T1)exp(-T1)<= c2/8")
# Section H
C10 = mpf(327680*25600)
for b in [mpf(1)/10, mpf(1)/2, mpf(9)/10]:
    C8 = 1024*C10**2/b**2
    for iota in [mpf(9)/10, mpf(1)/10, mpf(1)/1000]:
        T = C8*iota**(-13)
        K = 1280/iota**2; c9 = iota**4/327680; th = b*c9/(20*K)
        assert abs(th - b*iota**6/C10) < 1e-12*th
        assert abs(T - 1024/(th**2*iota)) < 1e-9*T
        assert T >= 1/th and 4/(th*T) <= mpf(1)/4
        assert 32/(th*T)+128/(th**2*T) <= 2
        assert abs(iota**2/(256*K) - c9) < 1e-15*c9
        assert 2*sqrt(5/K) <= iota/8 + mpf(10)**-25
        assert abs(5*K*th - b*c9/4) < 1e-15*c9
        assert b*c9*T/4 >= 4
print("Section H constants ok")
for b in [mpf(1)/100, mpf(1)/2, mpf(99)/100]:
    q = 2+b/156; q1 = 2+b/39; rr = 2*q/(4-q)
    assert rr <= q1 and 2*(q-1) <= q1 and abs((q-2)/q+1/rr-mpf(1)/2) < mpf(10)**-25
print("exponents q, q1, r ok;  8/39 =", mpf(8)/39)
