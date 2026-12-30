# Curated by Paata Ivanisvili
# A9, Sections 9.3 and 9.4: every number of the hand part in ball arithmetic (python-flint), for d = 8 and, where the text says "for d >= 8", for d = 8..200.
from flint import arb, fmpq, ctx
ctx.prec = 120
F = lambda s: arb(fmpq(int(s.replace('.', '')), 10**len(s.split('.')[1]))) if '.' in s else arb(int(s)); pi = arb.pi(); allok = True
def need(name, cond, *v):
    global allok; allok &= bool(cond); print(('ok   ' if cond else 'FAIL ') + name, *[x.str(8, radius=False) for x in v])
gam = lambda d: arb(fmpq(d, 2)).gamma()/(pi.sqrt()*arb(fmpq(d + 1, 2)).gamma()); kk = lambda d: pi.sqrt()/2*arb(fmpq(d, 2)).gamma()/arb(fmpq(d - 1, 2)).gamma(); D = range(8, 201)
g, th = gam(8), gam(8)/6
need('1-theta > .95 for all d', all(1 - gam(d)/(d - 2) > F('0.95') for d in D), 1 - th)
need('gamma_d rho <= .4', all(gam(d)*(1 + arb(1)/(d - 2))/(1 - gam(d)/(d - 2)) <= F('0.4') for d in D), g*7/6/(1 - th))
br = lambda d: arb(2)/(d + 1) + arb(d*(d - 2))/(2*(d + 1)**2); need('bracket <= .5186, equal to 1/2+3/(2(d+1)^2)', all(br(d) <= F('0.5186') and abs(br(d) - arb(1)/2 - arb(3)/(2*(d + 1)**2)) < F('0.0000000001') for d in D), br(8))
f = lambda m: 1 - m*m - F('0.5186')*(F('1.9') - m); need('1-mu^2 > .5186(1.9-mu) at mu=0 and .4 (concave)', f(arb(0)) > 0 and f(F('0.4')) > 0, f(arb(0)), f(F('0.4')))
# (9.6), t >= .9875
nc = lambda d: d - 2 - gam(d) + F('0.9875'); need('nc >= 6.69', all(nc(d) >= F('6.69') for d in D), nc(8)); e = F('0.0125'); a = 1/F('6.69'); X = (2*e).sqrt()*a
r = 1 - a/(1 - X*X).sqrt(); need('phi/sqrt(2 eps) >= .85', r >= F('0.85'), r); x = F('0.85')*(2*e).sqrt()/2; s = x.sin(); need('s >= .6 sqrt(eps) at eps=.0125 (sin x/x decreases)', s/e.sqrt() >= F('0.6'), s/e.sqrt())
q = F('0.1035')*F('0.6')/(1 + F('0.6')*e.sqrt()); need('.1035 s/(1+s) >= .058 sqrt(eps)', q >= F('0.058'), q); need('.058 >= .5 sqrt(.0125)', F('0.058') >= e.sqrt()/2, e.sqrt()/2)
ph = (1 - e).acos() + ((1 - (1 - e)**2).sqrt()/F('6.69')).asin(); need('phi <= .37', ph <= F('0.37'), ph)
# 9.4
Mb = (1 + F('0.1')/6)/(1 - th); need('gamma_d M <= .312', all(gam(d)*(1 + F('0.1')/(d - 2))/(1 - gam(d)/(d - 2)) <= F('0.312') for d in D), g*Mb); need('k_8 = 1.6, increasing', all(kk(d + 1) > kk(d) for d in D) and abs(kk(8) - F('1.6')) < F('0.0000000001'), kk(8))
sg = lambda d: (arb(3*d)/(2*(d - 1)*(d - 2)) + F('0.65'))/kk(d); need('sigma(1.3) <= .585, decreasing', all(sg(d + 1) < sg(d) for d in D) and sg(8) <= F('0.585'), sg(8))
rh = lambda d: (1 + (F('0.1') + F('0.312'))/(d - 2))/kk(d); need('rho <= .67', all(rh(d) <= F('0.67') for d in D), rh(8)); need('(d+4)/(2n) <= .858', all(arb(d + 4)/(2*(d - 1)) <= F('0.858') for d in D), arb(12)/14)
hh = lambda d: ((d - 2 - gam(d))*F('0.9') + F('0.62'))/(d - 1); need('h >= .82', all(hh(d) >= F('0.82') for d in D), hh(8)); A0 = (1 + F('0.18')/F('1.82')).sqrt(); need('A_0 <= 1.05', A0 <= F('1.05'), A0)
z = 2*F('0.67')*F('0.585')/(2 - F('1.3')*F('0.67')); need('2 rho sigma(1.3)/(2-1.3 rho) <= .695', z <= F('0.695'), z); w = lambda d: F('1.745')*2*kk(d)/F('1.82')*sg(d)**(d - 1); need('1-f^n <= .072 rho', all(w(d) <= F('0.072') for d in D), w(8)); need('.072*.67 <= .049', F('0.072')*F('0.67') <= F('0.049'))
G = lambda d: (F('1.3')*F('0.951')*(d - 1) - F('0.144'))/d; need('G/rho >= 1.06 > .858', all(G(d) >= F('1.06') for d in D), G(8)); print('ALL OK' if allok else 'SOMETHING FAILS')
