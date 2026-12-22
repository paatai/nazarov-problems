# Curated by Paata Ivanisvili
# Hostile audit A: rigorous check (Arb balls and exact rational polynomials) of every other numerical statement in Sections 6-7.2 of constructor_A.md:
# the case 1 < Q <= 9/4 (p=1), the case 1 < Q <= 100/81 (p=2), Lemma 7(a), Lemma 8, the two cases Q >= 80, and Table 1 with the monotonicity statements used to read it.
from flint import arb, fmpq, fmpq_poly, ctx
import verify_ineq as V
ctx.prec = 128
R = lambda x, y=1: arb(fmpq(x, y)); L = arb(2).log(); pi = arb.pi(); res = []
print('Curated by Paata Ivanisvili\n')
def rep(name, ok, info=''): res.append(bool(ok)); print(('ok    ' if ok else 'FAILS ')+name+('   '+info if info else ''))
def positive_on(poly, lo, hi, n=0):          # exact: polynomial with rational coefficients is > 0 on [lo,hi], by the Bernstein coefficients after subdivision
    d = poly.degree(); t = fmpq_poly([lo, hi-lo]); q = poly(t) if callable(poly) else None; c = [q[i] for i in range(d+1)]
    from math import comb
    b = [sum(c[i]*fmpq(comb(j, i), comb(d, i)) for i in range(j+1)) for j in range(d+1)]
    if all(x > 0 for x in b): return True
    if n > 30: return False
    m = (lo+hi)/2; return positive_on(poly, lo, m, n+1) and positive_on(poly, m, hi, n+1)
P = fmpq_poly; e = P([0, 1]); one = P([1]); third = fmpq(1, 3)
y = P([0, 0, fmpq(196, 100)])
# (i) (1-4e^2/(25(1-e)^2))^2/(1-y+y^2/2)-1 >= e^2(1.6335-1.4319 e+1.0512 e^2) on (0,1/3]:  multiply by (25(1-e)^2)^2 (1-y+y^2/2) and divide by e^2
B = 25*(one-e)**2; low = P([fmpq(16335, 10000), -fmpq(14319, 10000), fmpq(10512, 10000)]); den = one-y+y*y/2
N1 = (B-4*e*e)**2-B*B*den*(one+e*e*low); assert N1[0] == 0 and N1[1] == 0
N1 = P([N1[i] for i in range(2, N1.degree()+1)]); rep('case Q<=9/4: lower bound of f_1/2-1 by the quadratic polynomial', positive_on(N1, fmpq(0), third), 'exact, Bernstein')
rep('case Q<=9/4: 1-y+y^2/2 > 0', positive_on(den, fmpq(0), third))
# (ii) D_1 <= e^2(1.526-1.562 e+1.074 e^2)
L1 = 2*L-1; L2 = 2*L**2-2*L1; L3 = 2*L**3-3*L2; L4 = 2*L**4-4*L3
rep('constants L_1..L_4', all(abs(a-R(b, 10**6)) < R(2, 10**6) for a, b in ((L1, 386294), (L2, 188317), (L3, 101097), (L4, 57280))), ' '.join(x.str(8, radius=False) for x in (L1, L2, L3, L4)))
rep('coefficients 1.526, 1.562, 1.074', 4*L2+2*L1 < R(1526, 1000) and 8*L3+4*L2 > R(1562, 1000) and R(28, 3)*L4+R(16, 3)*L3 < R(1074, 1000))
ck = [fmpq(2**k-2) for k in range(40)]; f = 1; ratio = True
for k in range(4, 39): ratio = ratio and fmpq(2**(k+1)-2, k+1) <= fmpq(2**k-2)      # c_{k+1} <= c_k for c_k = (2^k-2)/k!, k >= 4: the series is alternating with decreasing terms for s <= 1
rep('(1-e^-s)^2 <= s^2-s^3+7/12 s^4 on [0,1]: terms (2^k-2)/k! decrease from k=4 on (checked for k<39; clear for larger k)', ratio)
diff = P([fmpq(1075, 10000), fmpq(1301, 10000), -fmpq(228, 10000)]); rep('difference 0.1075+0.1301e-0.0228e^2 > 0', positive_on(diff, fmpq(0), third) and low-P([fmpq(1526, 1000), -fmpq(1562, 1000), fmpq(1074, 1000)]) == diff)
# p=2, Q <= 100/81
a = (-L*4/10).exp(); rep('16^(-1/10) > 3/4', a > R(3, 4), a.str(8, radius=False)); rep('2(2 log 2-1) < 0.773 and 2*0.773 < 3.2', 2*L1 < R(773, 1000))
# Lemma 7(a)
rep('1+sqrt(1+16/pi^2) < 2.62', 1+(1+16/pi**2).sqrt() < R(262, 100), (1+(1+16/pi**2).sqrt()).str(8, radius=False)); rep('U decreasing: 4-8/pi > 0, 4/pi-1 > 0', 4-8/pi > 0 and 4/pi-1 > 0)
# Lemma 8
q0 = 1/arb(80).sqrt(); Rq = lambda q: 2/(4-3*q)-(3-2*L)*q+(1-L)*(8*q**2-6*q**3); g = lambda q: -Rq(q).log()+3*q*q.log()-(1-3*q)*R(134, 100).log()
rep("Lemma 8: R''>=4 on [0,q0]", R(36, 64)+(1-L)*(16-36*q0) > 4, (R(36, 64)+(1-L)*(16-36*q0)).str(6, radius=False)); R1 = R(6, 16)-(3-2*L)
rep("Lemma 8: R'(0), R'(0)+2.48 R(0)>0, R''+2.48 R'>0", R1+R(248, 100)/2 > 0 and 4+R(248, 100)*R1 > 0, "R'(0)="+R1.str(8, radius=False)+', R\'(0)+1.24='+(R1+R(124, 100)).str(4, radius=False))
rep("Lemma 8: g'<0", R(248, 100)+3+3*R(134, 100).log()-3*(1/q0).log() < 0); rep('Lemma 8: g(q0) > 0', g(q0) > 0, 'R(q0)='+Rq(q0).str(6, radius=False)+', g(q0)='+g(q0).str(5, radius=False))
m2 = lambda q: (1+2*(1-3*q)*(1-q)*L+(2*(1-3*q)*(1-q))**2/(2-2*(1-3*q)*(1-q)))**(-1/(1-3*q)); rep('Lemma 8: formula for g agrees with m_2', all(abs((1-3*q)*(m2(q)/(R(134, 100)*q)).log()-g(q)) < R(1, 10**25) for q in (R(1, 10), R(1, 20), R(1, 100))))
# Q >= 80
c = R(134, 100)**2*(2-R(134, 100)*q0)**2/(4-R(268, 100)*q0**2); rep('Q>=80, p=1: 1.549 > (4/3)^(3/2)', c > R(1549, 1000) and R(1549, 1000)**2 > R(64, 27), c.str(7, radius=False))
rep('Q>=80, p=1: quotient decreases with q', all(-R(268, 100)/(2-R(134, 100)*q)+R(536, 100)*q/(4-R(268, 100)*q*q) < 0 for q in [(q0*i/50).union(q0*(i+1)/50) for i in range(50)]))
s = R(134, 100)**2/3+3*(R(134, 100)**4*R(197, 100)**3/36)**R(1, 3); rep('Q>=80, p=2: bound > 3, a_0 < 0.03', s > 3 and R(134, 100)**2/80 < R(3, 100), s.str(7, radius=False))
# Table 1, read from the text of constructor_A.md
rows = [l for l in open('../constructor_A.md') if l.startswith('| ') and len(l.split('|')) == 9 and l.split('|')[1].strip()[0].isdigit()]; bad = []
dec = lambda s: (lambda i, f: arb(fmpq(int((i or '0')+f), 10**len(f))))(*(s.split('.')+[''])[:2])
def eta(Q): return 1-1/Q.sqrt() if Q <= 9 else R(1, 2)+Q/54
prev = None; slack = 9
for l in rows:
    Q0, Q1, mu, a1t, ct, lowt, upt = [x.strip() for x in l.split('|')[1:8]]; Q0t, Q1t = Q0, Q1; Q0, Q1 = dec(Q0), dec(Q1); q = 1/Q1.sqrt(); a1 = (-2*L*eta(Q1)).exp()
    if Q1 > 9: a2 = m2(q); a1 = a2 if a2 > a1 else a1
    D1 = V.D1(eta(Q1)); U = (2-a1)**2+4/pi*a1*(2-a1); up = 2+2*D1 if 2+2*D1 < U else U; b = 2-a1
    if mu:
        M = dec(mu); J = (2-3*q)*(1-a1)-q*a1**2/4; J = J if J > 0 else arb(0); cc = 2*M**3*Q0*a1**2-b**3*J
        lo = Q0*a1**2+b**4*(3*M-2+q*a1)/(4*M**3); der = 2*Q0*a1-b**3*(3*M-2+q*a1)/M**3+b**4*q/(4*M**3)
        if not der > 0: lo -= der**2/(4*Q0)
        ok = cc > 0 and 9*M-6-4*q+5*q*a1 > 0 and q < R(2, 3) and cc > dec(ct)-R(1, 10**4)
    else: lo = 3*(Q0*a1**2*b**2/(4-2*q*a1))**R(2, 3); ok = True
    ok = ok and lo > up and lo >= dec(lowt) and up <= dec(upt) and dec(lowt) > dec(upt) and abs(a1-dec(a1t)) < R(1, 10**4) and (prev is None or prev == Q0t); prev = Q1t; slack = min(slack, float(lo-up))
    if not ok: bad.append(l)
rep('Table 1: %d lines, consecutive from 2.25 to %s, every entry and every condition' % (len(rows), prev), not bad and len(rows) == 23 and prev == '80', 'smallest difference of the bounds %.4f' % slack)
for l in bad: print('   bad line', l.strip())
print('ALL OK' if all(res) else 'SOME CHECK FAILS')
