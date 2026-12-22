# Curated by Paata Ivanisvili
# Hostile audit A2: rigorous check (Arb balls, exact rational polynomials) of every number in constructor_A2.md.  Written before code_A2 was opened.
from flint import arb, acb, fmpq, fmpq_poly, ctx
from math import comb, factorial
ctx.prec = 100
R = lambda x, y=1: arb(fmpq(x, y)); L2 = arb(2).log(); pi = arb.pi(); res = []; print('Curated by Paata Ivanisvili\n')
def rep(name, ok, info=''): res.append(bool(ok)); print(('ok    ' if ok else 'FAILS ')+name+('   '+info if info else ''))
st = lambda x, k=6: x.str(k, radius=False)
def cover(lo, hi, N): return [(lo+(hi-lo)*i/N).union(lo+(hi-lo)*(i+1)/N) for i in range(N)]
def bern_pos(c, lo, hi, n=0):                 # polynomial sum c_i x^i (Arb or rational coefficients) > 0 on [lo,hi]
    d = len(c)-1; h = hi-lo; q = [sum(c[i]*comb(i, j)*(lo**(i-j) if i > j else 1) for i in range(j, d+1))*(h**j if j else 1) for j in range(d+1)]
    b = [sum(q[i]*fmpq(comb(j, i), comb(d, i)) for i in range(j+1)) for j in range(d+1)]
    if all(x > 0 for x in b): return True
    if n > 24: return False
    m = (lo+hi)/2; return bern_pos(c, lo, m, n+1) and bern_pos(c, m, hi, n+1)
# ---------- Section 2: c_n
cn = {2: 2*L2, 3: R(3, 2), 4: R(2, 3)*(1+2*L2), 5: R(5, 3)}
ctx.prec = 500; dl = R(1, 10**6)                # F_m(t) = int_0^t (sin s/sin t)^m ds lies in [0,t]; closed forms of int_0^t sin^m on [dl, pi/2], and 0 <= int_0^dl F_m <= dl^2/2
An = {1: lambda t: 1-t.cos(), 2: lambda t: t/2-t.sin()*t.cos()/2, 3: lambda t: (2-3*t.cos()+t.cos()**3)/3, 4: lambda t: 3*t/8-(2*t).sin()/4+(4*t).sin()/32}
for n in (2, 3, 4, 5):
    v = n*(acb.integral(lambda t, d, m=n-1: An[m](t)/t.sin()**m, acb(dl), acb(pi/2), abs_tol=R(1, 10**20), rel_tol=R(1, 10**20)).real+(dl*dl/2)*arb(0.5, 0.5)); df = v-cn[n]
    rep('c_%d: |integral - closed form| < 10^-11' % n, df < R(1, 10**11) and -df < R(1, 10**11), st(cn[n], 10))
ctx.prec = 100
rep('c_n <= (2 log 2/3)(n+1), n=2..5 (n=2: equality)', all(cn[n] < R(2, 3)*L2*(n+1) for n in (3, 4, 5)) and (cn[2]-R(2, 3)*L2*3).contains(0)); rep('1/3 <= 2 log 2/3, c_5/5 = 1/3', R(1, 3) < R(2, 3)*L2); rep('3 log 2/2 > 1', R(3, 2)*L2 > 1)
# ---------- Lemma 4
rep('Case 1: polynomial identity 3(1-k^2)(1+k)^2+16k^2+40k^3-24k = (3k-1)(-k^3+11k^2+9k-3)', (lambda k: 3*(1-k*k)*(1+k)**2+16*k*k+40*k**3-24*k == (3*k-1)*(-k**3+11*k*k+9*k-3))(fmpq_poly([0, 1]))); rep('Case 1: last factor > 0 on [1/3,1]', bern_pos([fmpq(-3), fmpq(9), fmpq(11), fmpq(-1)], fmpq(1, 3), fmpq(1)))
Y = lambda n, e: R(n*n*(n+1), 4)*e/(1-e)*(R(n+1, 2)*e+R(n+1, 4)*e*e-n*cn[n]*e).exp(); k0 = lambda n, e: 1/(2*(n*cn[n]*e).exp()-1); en = {n: L2/(n*cn[n]) for n in cn}
rep('n=5: Y_5(eta_5) > 1.44', Y(5, en[5]) > R(144, 100), st(Y(5, en[5]))); rep('n=4: Y_4(eta_4) > 1.5625', Y(4, en[4]) > R(15625, 10000), st(Y(4, en[4])))
a, b_, c = (1+k0(3, R(1, 5)))**2*Y(3, en[3]), (1+k0(3, R(27, 100)))**2*Y(3, R(1, 5)), Y(3, R(27, 100)); rep('n=3: three products > 16/9', a > R(179, 100) and b_ > R(195, 100) and c > R(182, 100) and R(179, 100) > R(16, 9), ' '.join(map(st, (a, b_, c))))
rep('(log Y_n)\' > 0 on (0,1), n=3,4,5', 4+2-3*cn[3] > 0 and 4+R(5, 2)-4*cn[4] > 0 and all(1/(e*(1-e))+3*e-R(16, 3) > 0 for e in cover(R(1, 100), R(99, 100), 4000)) and 100 > R(16, 3), 'minimum for n=5 about %s' % st(min((1/(e*(1-e))+3*e-R(16, 3)).lower() for e in cover(R(40, 100), R(43, 100), 3000)), 3))
l16 = 4*L2; k2 = lambda e: 1/(2*(l16*e).exp()-1); s2 = lambda e: e/(1-e)*(1+k2(e)); Y2 = lambda e: (lambda s: s*(1+s)*(2+s)*(3+s)*k2(e))(s2(e))
rep('n=2: 4-log16/3 > 3.07, 3.07*1.61 > (4/3)log 16, 1+4/13+4/22+4/31 > 1.61', 4-l16/3 > R(307, 100) and R(307, 100)*R(161, 100) > R(4, 3)*l16 and R(4, 13)+R(4, 22)+R(4, 31) > R(61, 100))
rep('n=2: Y(1/4), Y(0.35), final', Y2(R(1, 4)) > R(18, 10) and Y2(R(35, 100)) > R(9, 4) and R(4, 9)*R(31, 9)*k2(R(35, 100)) > R(357, 1000) and 2*R(18, 10).sqrt()+R(357, 1000) > 3, '%s %s' % (st(Y2(R(1, 4))), st(Y2(R(35, 100)))))
# (C) directly, without Lemma 4: P_{k1}(kappa) >= beta for kappa in [k1,1], eta in [0,n/(n+1)]
def PC(n, e, k, ka): s = e*(1+k)/(1-e); M = sum((1+s)**j for j in range(1, n+1)); be = R(2*(n+1), n); return (M-n)*k*(1+ka)/ka+M*ka*(1+ka)+be*k*ka-be
def boxC(n, e0, e1, x0, x1, kf, depth=0):     # kappa = k1^x, x in [0,1]
    e = e0.union(e1); k = kf(e1).union(kf(e0)); ka = (k.log()*x0.union(x1)).exp()
    if PC(n, e, k, ka) > 0: return 1
    if depth > 26: return None
    if depth % 2: m = ((x0+x1)/2).mid(); u, v = boxC(n, e0, e1, x0, m, kf, depth+1), None; v = boxC(n, e0, e1, m, x1, kf, depth+1) if u else None
    else: m = ((e0+e1)/2).mid(); u = boxC(n, e0, m, x0, x1, kf, depth+1); v = boxC(n, m, e1, x0, x1, kf, depth+1) if u else None
    return u+v if u and v else None
import sys; sys.setrecursionlimit(5000)
for n in (2, 3, 4, 5): r = boxC(n, arb(0), R(n, n+1).upper(), arb(0), arb(1), lambda e, n=n: k0(n, e)); rep('(C) with k1=k_0(eta), n=%d, all eta in [0,n/(n+1)]: verified directly on boxes' % n, r, '%s boxes' % r)
for n in (6, 7, 8, 10, 15):                      # n>=6 with k1 = max(k_0,1/n); c_n replaced by the larger n/3 (this makes k_0 smaller, and P_k is non-decreasing in k)
    r = boxC(n, arb(0), R(n, n+1).upper(), arb(0), arb(1), lambda e, n=n: (lambda u: u if u > R(1, n) else R(1, n))(1/(2*(R(n*n, 3)*e).exp()-1))); rep('(C) with k1=max(k_0,1/n), n=%d, all eta in [0,n/(n+1)]: verified directly on boxes' % n, r, '%s boxes' % r)
rep('2/d < 4d/(d+1)^2 for d>=3 (2d^2 > (d+1)^2), and D>=2/(n+1) gives D/(2-D) >= 1/n', all(2*d*d > (d+1)**2 for d in range(3, 200)) and all(fmpq(2, n+1)/(2-fmpq(2, n+1)) == fmpq(1, n) for n in range(2, 200)))
# ---------- Section 5(a): (5.1)
for n in (2, 3, 4, 5):
    lf = lambda j: comb(n+1, 2) if j == 2 else comb(n+j-1, j)+n*comb(n+j-2, j-1); rg = lambda j: n*(n*cn[n])**(j-2)/factorial(j-2); neg = [j for j in range(2, 80) if not lf(j) > rg(j)]; inc = all(lf(j+1) > lf(j) for j in range(2, 80)) and all(rg(j+1) < rg(j) for j in range(12, 80))
    if n < 5: rep('(5.1), n=%d: all coefficients of left-right positive' % n, not neg and inc, 'left '+' '.join(str(lf(j)) for j in range(2, 9))+' | right '+' '.join(st(rg(j), 5) for j in range(2, 9)))
    else: rep('(5.1), n=5: negative coefficients only for j=5..8; polynomial part up to j=10 positive on [0,1]', neg == [5, 6, 7, 8] and inc and bern_pos([lf(j)-rg(j) for j in range(2, 11)], fmpq(0), fmpq(1)), 'left '+' '.join(str(lf(j)) for j in range(2, 11))+' | right '+' '.join(st(rg(j), 6) for j in range(2, 11)))
Rr = lambda e: R(63, 10)*e**3+R(1647, 10)*e**4+R(2945, 10)*e**5+R(1807, 10)*e**6; e6 = R(6, 10); rep('(5.1), n=5: the numbers of the text', Rr(e6)/e6 < 91 and R(227, 10)**2 < 40*R(713, 10) and Rr(e6)/e6**2 < 151 and R(713, 10)+421*e6**5+1691*e6**6 > 182 and 2105*e6**4+10146*e6**5 > 1060 and R(63, 10)+R(3294, 10)*e6+R(8835, 10)*e6**2+R(7228, 10)*e6**3 < 680)
# ---------- Section 5(b)
om = lambda n: pi**R(n, 2)/(R(n, 2)+1).gamma(); de = {2: R(62, 100), 3: R(2), 4: R(2), 5: R(2)}; dst = {2: R(1, 5), 3: R(1, 5), 4: R(1, 5), 5: R(1, 6)}; Qe = {2: 60, 3: 380, 4: 6000, 5: 10**5}
for n in (2, 3, 4, 5):
    lhs = R(84, 100)**R(n, 2)*(2-(R(5, 2)*dst[n])**n); rhs = 1+om(n-1)/om(n)*arb(2)**R(n-1, n)*dst[n]; f = lambda Q: (Q-1-n)*(-cn[n]*(n-1+R(Q)/(n+1)**(n+1))).exp(); Q0 = (n+1)**n
    rep('(5.2), n=%d: d_* bound (%s > %s), f_n at the ends > delta_n, large Q, and (4.1)' % (n, st(lhs), st(rhs)), lhs > rhs and f(Q0) > de[n] and f(Qe[n]) > de[n] and dst[n]**n*(Qe[n]-1-n) > de[n] and R(Q0, 2)*de[n] > (1+R(1, n))**2, 'f: %s, %s; large Q: %s' % (st(f(Q0)), st(f(Qe[n])), st(dst[n]**n*(Qe[n]-1-n))))
# ---------- Section 6, Step 1
q49 = 1/R(49, 10).sqrt(); rep('Step 1: eta(4.9) <= 0.549, kappa > 0.304, (3eta-1)/(4eta) <= 0.296', 1-q49 < R(549, 1000) and 1/(2*(2*L2*R(549, 1000)).exp()-1) > R(304, 1000) and (3*R(549, 1000)-1)/(4*R(549, 1000)) < R(296, 1000))
D1 = lambda e: acb.integral(lambda t, d: (1-(-2*e*t.log()).exp())**2+acb(e)/2*(1-(-4*e*t.log()).exp()), acb(1), acb(2)).real
v0 = 4*(2*L2**2-2*(2*L2-1))+2*(2*L2-1); v1 = D1(R(2, 3))*R(9, 4); rep('(6.2): 1.526 and the chord at 2/3', v0 < R(1526, 1000) and v1 < R(1526, 1000)-R(1041, 1000)*R(2, 3), '%s, %s' % (st(v0), st(v1)))
e = fmpq_poly([0, 1]); one = fmpq_poly([1]); dif = (2-e*e)*(1+e*e)-(fmpq(1526, 1000)-fmpq(1041, 1000)*e)*(1+2*e+e*e-4*e**3+2*e**5); want = fmpq_poly([fmpq(474, 1000), -fmpq(2011, 1000), fmpq(1556, 1000), fmpq(7145, 1000), -fmpq(5164, 1000), -fmpq(3052, 1000), fmpq(2082, 1000)])
rep('Step 1: expansion of the difference, positive on [0,0.55]; cubic positive on [0,1]', dif == want and bern_pos([dif[i] for i in range(7)], fmpq(0), fmpq(55, 100)) and bern_pos([fmpq(474, 1000), -fmpq(2011, 1000), fmpq(1556, 1000), fmpq(338, 100)], fmpq(0), fmpq(1)) and bern_pos([(dif-fmpq_poly([fmpq(474, 1000), -fmpq(2011, 1000), fmpq(1556, 1000), fmpq(338, 100)]))[i] for i in range(3, 7)], fmpq(0), fmpq(55, 100)))
# ---------- Section 6, Step 2
d0 = R(2189, 10000); U = lambda d: (2-d)**2+4/pi*d*(2-d); E = lambda d: 4*(1-(d/2)**R(2, 3))**3-U(d)/2; rep('Step 2: difference at d_0 = 0.2189 is positive, its derivative negative on (0,d_0]', E(d0) > 0 and -4*(1-(d0/2)**R(2, 3))**2/(d0/2)**R(1, 3)+2-4/pi+(4/pi-1)*d0 < 0, st(E(d0), 4))
eta = lambda Q: 1-1/Q.sqrt() if Q <= 9 else R(1, 2)+Q/54; aQ = lambda Q: (lambda x: x if x > d0 else d0)((-2*L2*eta(Q)).exp())
Qs = 54*(-d0.log()/(2*L2)-R(1, 2)); rep('Q_s = 32.17.., 27/(2 log 2) = 19.4..', Qs > R(3217, 100) and Qs < R(3218, 100) and R(27)/(2*L2) > R(194, 10) and R(27)/(2*L2) < R(195, 10), st(Qs))
rep('T_mu increasing in a: max a(2-a)^3(1+0.452a) < 2.1, q <= 0.452, and 27/16*(1.9+0.31)/2.197 < 1.7', all(x*(2-x)**3*(1+R(452, 1000)*x) < R(21, 10) for x in cover(R(0), R(1), 20000)) and q49 < R(452, 1000) and R(27, 16)*R(221, 100)/R(2197, 1000) < R(17, 10) and 1/R(105, 10).sqrt() < R(31, 100))
def line(Q0, Q1, mu):                         # Q1=None: infinity.  Q a_Q^2 is monotone between the points Q0, Q_s, Q1 except for the maximum at 19.47, so its minimum is at Q0, Q1 or Q_s
    aa = [Q0]+([Q1] if Q1 else [])+([Qs] if Q0 < Qs and (Q1 is None or Q1 > Qs) else []); g = min((Q*aQ(Q)**2 for Q in aa), key=lambda x: float(x)); m3 = mu**3
    q, a = (1/Q1.sqrt(), aQ(Q1)) if Q1 else (arb(0), d0); Rr = (2-a)**3*((2-3*q)*(1-a)-q*a*a/4); S = lambda Q: (2-aQ(Q))**4*(3*mu-2+aQ(Q)/Q.sqrt())/(4*m3); lowS = (2-d0)**4*(3*mu-2)/(4*m3)
    second = S(Q0) if Q1 and not Q1 > Qs else (lowS if S(Q0) > lowS else S(Q0)); u = U(d0)
    if Q1 and 2+2*D1(eta(Q1)) < u: u = 2+2*D1(eta(Q1))
    return 2*m3*g, Rr, g+second, u
tab = [l for l in open('../constructor_A2.md') if l.startswith('| ') and len(l.split('|')) == 9 and l.split('|')[1].strip()[0].isdigit() and '.' in l.split('|')[4]]; dec = lambda s: arb(fmpq(int(s.replace('.', '')), 10**(len(s.split('.')[1]) if '.' in s else 0))); prev = '4.9'; bad = []
for l in tab:
    x = [y.strip() for y in l.split('|')[1:8]]; Q1 = None if 'infty' in x[1] else dec(x[1]); LL, RR, T, u = line(dec(x[0]), Q1, dec(x[2])); ok = LL > RR and T > u and LL >= dec(x[3]) and RR <= dec(x[4]) and T >= dec(x[5]) and u <= dec(x[6]) and dec(x[3]) > dec(x[4]) and dec(x[5]) > dec(x[6]) and x[0] == prev; prev = x[1]
    print('      ', x[0], x[1], 'mu', x[2], '| mine: L %s R %s T %s u %s' % tuple(st(y) for y in (LL, RR, T, u)), '| text:', *x[3:]); bad += [] if ok else [l]
rep('Table of %d lines: every entry rounded in the safe direction, L > R, T > u, intervals consecutive from 4.9 to infinity' % len(tab), len(tab) == 8 and not bad and 'infty' in prev)
print('ALL OK' if all(res) else 'SOME CHECK FAILS')
