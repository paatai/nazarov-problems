"""Curated by Paata Ivanisvili
Constants in the proof of Theorem C (a^2 = 1.42) with 40 digits, and an independent evaluation of the exact Gaussian quantities:
left side  L_m = 2^(m-1) A^(-m) sqrt(m!),  A^2 = a^2 m,  and  B_m = (2e/m)^(m/2) sqrt(m!) E|T_m(G/A)| 1{|G|>A}."""
from mpmath import mp, mpf, sqrt, log, exp, acosh, cosh, quad, factorial, pi, e, inf
mp.dps = 40
a2 = mpf('1.42'); y0 = sqrt((a2+sqrt(a2**2+4))/2); h = acosh(y0/sqrt(a2))-y0**2/2
print('y0 =', mp.nstr(y0, 12), ' h(y0) =', mp.nstr(h, 12), ' (used: h(y0) < -0.3967)')
print('ln 2-1/2-ln(1.42)/2 =', mp.nstr(log(2)-mpf(1)/2-log(a2)/2, 12), ' (used: > 1/64 =', mp.nstr(mpf(1)/64, 8), ')')
print('2 sqrt(e) m^(1/4) exp(-0.0501 m) at m = 60:', mp.nstr(2*sqrt(e)*mpf(60)**0.25*exp(-mpf('0.0501')*60), 8), ' at m = 115:', mp.nstr(2*sqrt(e)*mpf(115)**0.25*exp(-mpf('0.0501')*115), 8), ' (used: <= 1/2)')
print('exp(114/64)/2 =', mp.nstr(exp(mpf(114)/64)/2, 8), ' (used: < 3)')
for m in (60, 115, 200, 400):
    A = sqrt(a2*m); L = mpf(2)**(m-1)*A**(-m)*sqrt(factorial(m)); s0 = y0*sqrt(m)
    t = 2*quad(lambda u: cosh(m*acosh(u/A))*exp(-u*u/2), [A, s0, s0+3, s0+12, s0+40])/sqrt(2*pi); B = (2*e/m)**(mpf(m)/2)*sqrt(factorial(m))*t
    print(f'm={m}: L_m = {mp.nstr(L,6)}  exp(m/64)/2 = {mp.nstr(exp(mpf(m)/64)/2,6)}  B_m = {mp.nstr(B,6)}  bound for B_m: {mp.nstr(2*sqrt(e)*mpf(m)**0.25*exp((h+log(2)/2)*m),6)}  resulting lower bound for Lambda: {mp.nstr(L/(1+B)-1,6)}')
