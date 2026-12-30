# Curated by Paata Ivanisvili
# N121 audit of Theorem 10: all numbers of Section 11.5 (t >= 0.99, d = 7, n = 6) in ball arithmetic. Every line prints value, claimed bound, True/False.
from flint import arb, fmpq, ctx
ctx.prec = 100
Q = lambda s: arb(fmpq(*map(int, (s.replace('.', ''), 10**len(s.split('.')[1]))))) if '.' in s else arb(int(s))
def chk(name, val, op, bound):   # exact equalities of decimals (.0568*10=.568, 5*.368=1.84, 3.9/6=.65) are decided with rational numbers below
    b = Q(bound) if isinstance(bound, str) else bound
    ok = bool(val >= b) if op == '>=' else bool(val <= b)
    print('%-58s %-22s %s %-9s %s' % (name, val.str(8, radius=False), op, bound if isinstance(bound, str) else b.str(6, radius=False), ok)); res.append(ok)
res = []; pi = arb.pi(); n, d = 6, 7; eps = Q('0.01'); th = arb(1)/16; g7 = arb(5)/16
E6 = arb(2).sqrt()*(arb(7)/2).gamma()/arb(3).gamma(); k = (pi/8).sqrt()*E6; chk('k', k, '>=', '1.4726')
zmin = 1-th; chk('6c = 5 zeta + t', 5*zmin+Q('0.99'), '>=', '5.67')
# phi >= sqrt(2 eps) - arcsin(sqrt(2 eps)/5.67); arcsin(x) <= x/sqrt(1-x^2) and convex: worst case eps = .01
x = (2*eps).sqrt()/Q('5.67'); chk('phi/sqrt(2 eps)', 1-(x.asin()/x)/Q('5.67'), '>=', '0.823')
a = Q('0.823')/arb(2).sqrt(); chk('s/sqrt(eps) = sin(a sqrt eps)/sqrt eps', (a*eps.sqrt()).sin()/eps.sqrt(), '>=', '0.581')
s0 = Q('0.581'); chk('.1035 s/(1+s)/sqrt eps', Q('0.1035')*s0/(1+s0*eps.sqrt()), '>=', '0.0568')
for nm,ok in (('.0568/.1 = .568',fmpq(568,10000)*10==fmpq(568,1000)),('5(.568-.2) = 1.84',5*(fmpq(568,1000)-fmpq(2,10))==fmpq(184,100)),('3.9/6 = .65',fmpq(39,10)/6==fmpq(65,100))): print(nm,'exact',ok); res.append(ok)
M = (1+eps/5)/(1-th); chk('mu <= gamma M', g7*M, '<=', '0.34'); chk('|z| = 5 zeta', 5*zmin, '>=', '4.68'); chk('2(|z|-mu)', 2*(Q('4.68')-Q('0.34')), '>=', '8.6')
mu = Q('0.34'); chk('5/1.84+1+sqrt(2 eps)+mu/8.6', 5/Q('1.84')+1+(2*eps).sqrt()+mu/Q('8.6'), '<=', '3.9')
chk('(1+1/1.84)/5*7/6', (1+1/Q('1.84'))/5*7/6, '<=', '0.3602'); sg = (Q('0.3602')+Q('0.65'))/k; chk('sigma(1.3)', sg, '<=', '0.686')
chk('(1+1/1.84)mu/5', (1+1/Q('1.84'))*mu/5, '<=', '0.105'); rho = (Q('0.105')+1)/k; chk('rho_max', rho, '<=', '0.751'); chk('s0 = 1.3 rho', Q('1.3')*Q('0.751'), '<=', '0.977')
h = (5*zmin*Q('0.99')+2*Q('0.99')**2-1)/6; chk('h', h, '>=', '0.93'); chk('A0', (2/(1+Q('0.93'))).sqrt(), '<=', '1.02')
chk('2 rho sigma/(2-1.3 rho)', 2*Q('0.751')*Q('0.686')/(2-Q('1.3')*Q('0.751')), '<=', '1.01'); I = 2*k/6*sg**6; chk('int_0^1.3 sigma^5', I, '<=', '0.0512')
chk('2.03*.0512*6/1.93', Q('2.03')*Q('0.0512')*6/Q('1.93'), '<=', '0.324'); chk('.324*.751', Q('0.324')*Q('0.751'), '<=', '0.244'); chk('(1-.244)^(5/12)', (1-Q('0.244'))**(arb(5)/12), '>=', '0.889')
chk('(1.3*6*.889-2*.324)/7', (Q('1.3')*6*Q('0.889')-2*Q('0.324'))/7, '>=', '0.89')
print('ALL TRUE' if all(res) else 'SOMETHING FALSE')
