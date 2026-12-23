# Curated by Paata Ivanisvili
# Section 8, all numbers, own computation (mpmath, 30 digits); n from 3 to 20000, then asymptotics by monotonicity
from mpmath import mp, mpf, log, exp, sqrt, tanh
mp.dps = 25
def eta(n): return min(mpf(1)/(7*n), 8*log(n)/(5*mpf(n)**2))
def eps(n): return min(mpf(1)/(4*n*(n+6)), 53*log(n)/(20*mpf(n)**3))
w = {}
def mx(k, v, n):
    if k not in w or v > w[k][0]: w[k] = (v, n)
for n in list(range(3, 400))+list(range(400, 20001, 7)):
    e = eta(n); Th = (1+e)**(n-1); th = Th-1
    mx('Theta', Th, n); mx('theta', th, n); mx('theta/((n-1)eta)', th/((n-1)*e), n)
    mx('(n-2)/2 eta(1+eta)^(n-3) vs Theta/14: (n-2)/2*eta', (n-2)*e/2, n); mx('G1^2 coeff', ((n-2)*e/2*(1+e)**(n-3))**2, n)
    mx('G2 X coeff th/(n-1)^2*(n-1)(1+e)/n*n*(n-1)/2*(1+e)^(n-2)', th*(1+e)/2*(1+e)**(n-2), n)
    mx('G2 mu coeff *n', th*(1+e)/(n-1)*n, n)
    ts = (n+1)*th; C = (exp(ts)-1-ts)/ts**2; mx('eta C_*', e*C, n); mx('9Th^2 etaC', 9*Th**2*e*C, n); mx('15Th(n-1)/(n+3)', 15*Th*(n-1)/(n+3), n)
    z = eps(n)*(mpf('0.556')*n+mpf('1.556')); mx('(e^zeta-1)/eta', (exp(z)-1)/e, n); mx('eps(n+1)*27', eps(n)*(n+1)*27, n)
for k, v in w.items(): print('%-70s max %s at n = %d' % (k, mp.nstr(v[0], 8), v[1]))
print('eta switches at', [n for n in range(3, 60) if mpf(1)/(7*n) > 8*log(n)/(5*mpf(n)**2)][:2], 'eps switches at', [n for n in range(3, 60) if mpf(1)/(4*n*(n+6)) > 53*log(n)/(20*mpf(n)**3)][:2])
f = lambda z: (exp(z)-1-z)/z**3
print('(e^z-1-z)/z^3 at ends', f(mpf('0.46095')), f(mpf('6.29965')), 'product', mpf('0.15365')/7, mpf('0.02195')*mpf('2.15'))
print('n>=42: 0.5404 n^-0.2792/log n at 42:', mpf('0.5404')*mpf(42)**mpf('-0.2792')/log(42), '1.6/1.7208^2 =', mpf('1.6')/mpf('1.7208')**2, '9*1.154^2*.052', 9*mpf('1.154')**2*mpf('.052'))
print('c(0.1) =', (1+mpf('.01'))*exp(mpf('.7')+exp(mpf('.2'))*mpf('.01')/4), 'c(.054)', (1+mpf('.054')**2)*exp(7*mpf('.054')+exp(mpf('.108'))*mpf('.054')**2/4), 'c(.0193)', (1+mpf('.0193')**2)*exp(7*mpf('.0193')+exp(mpf('.0386'))*mpf('.0193')**2/4), 'c(.0151)', (1+mpf('.0151')**2)*exp(7*mpf('.0151')+exp(mpf('.0302'))*mpf('.0151')**2/4))
print('1/27/sqrt2 =', 1/mpf(27)/sqrt(2), ' half:', 1/mpf(54)/sqrt(2), '1.112/2 =', mpf('1.112')/2)
# Step 4
for rng, n0 in ((range(3, 10), 3), (range(10, 2000), 10)):
    n = n0; Th = mpf('1.154'); a = 1-mpf('.096')-mpf('.162')/n*mpf('.63'); b = mpf('.162')/n*(3*Th+2*mpf('.63')); c = mpf('.096')+mpf('.162')/n*(15*Th/(n+3)+mpf('.63')); v = (b+sqrt(b*b+4*a*c))/(2*a); print('n >=', n0, 'coeffs', a, b, c, 'v <', v, 'right side', 3*Th*v+mpf('.63')*(1+v)**2, 'left side min', min(3*mpf(m+3)/(m-1) for m in rng))
print('final: ', mpf('.096')+mpf('.162')/3*mpf('.63'))
for n in (3, 4, 41, 42, 43): z = eps(n)*(mpf('.556')*n+mpf('1.556')); print(n, 'zeta', z, 'e^zeta-1', exp(z)-1, 'eta', eta(n))
