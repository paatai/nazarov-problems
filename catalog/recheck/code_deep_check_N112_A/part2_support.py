# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854: scalar inequalities behind the mean-square support estimates.
#  (A) Proposition "support":   2.92 l(x) + sum b_q Q_{w,k,c}(x) >= t^2,  w=t_+^q, c=.975, (q,k,b)=(.5,.36,.2861),(.75,.28,1.4767),(2,.12,.0057)
#  (B) Section "A strengthened transport inequality": 2.895 l(x) + Q_{w,k,c}(x) >= t^2 with the printed 21-node table, c=.978796, k=.386182
# here t=x-1, l=t-log x, H(x)=int_1^x w(u)du/u, F=int_0^x w^2, G=F/x, Q=2(H^2-(H-kt)^2/(1+ct))-G.  Everything in ball arithmetic.
# Usage: python3 part2_support.py
from flint import arb, fmpq, ctx
import time
ctx.prec = 128
Q = fmpq
def dec(s):
    s = str(s); neg = s.startswith('-'); s = s.lstrip('-')
    if '.' in s:
        a, b = s.split('.'); r = Q(int((a or '0') + b), 10**len(b))
    else: r = Q(int(s))
    return -r if neg else r
A = arb
def ball(l, r): m = (l+r)/2; return A(m) + arb(0, A((r-l)/2).upper())
def ell(t):
    """l(x)/t^2 for x=1+t>0, enclosure; near t=0 by the alternating/geometric series l/t^2 = sum (-t)^k/(k+2)"""
    if abs(t) < A(Q(1, 8)):
        s = arb(0); p = arb(1); N = 40
        for k in range(N): s += p/(k+2); p = p*(-t)
        a = abs(t).upper(); return s + arb(0, (a**N/(N+2)/(1-a)).upper())
    return (t - (1+t).log())/t**2
# ---------------- (A)
c = dec('.975'); trip = [(Q(1,2), dec('.36'), dec('.2861')), (Q(3,4), dec('.28'), dec('1.4767')), (Q(2), dec('.12'), dec('.0057'))]
def h_q(q, t):
    """H/t = t^{q} int_0^1 u^q/(1+tu) du, t>0. Expansion around u=1: 1/(1+tu)=1/(1+t) sum (t(1-u)/(1+t))^j ; int u^q (1-u)^j = B(q+1,j+1)
       enclosure: partial sum + geometric tail."""
    y = t/(1+t); s = arb(0); b = 1/A(1+q); p = arb(1); N = 400
    for j in range(N):
        s += b*p; p = p*y; b = b*(j+1)/A(1+q+j+1)
        if p.upper() < 1e-30: break
    tail = b*p/(1-y)          # b_j decreasing
    s = s + arb(0, tail.upper()) + 0
    return t**A(q)/(1+t)*s
def PhiA(t):
    """(2.92 l + sum b Q)/t^2 - 1 for t>0"""
    v = A(dec('2.92'))*ell(t) - 1
    for q, k, b in trip:
        h = h_q(q, t) if q != 2 else None
        if q == 2:  # H = t^2/2 - t + log(1+t)
            h = t/2 - 1 + (1+t).log()/t if t > A(Q(1,2)) else h_q(q, t)
        v += A(b)*(2*(A(c)*t*h*h + 2*A(k)*h - A(k)**2)/(1+A(c)*t) - t**A(2*q-1)/(A(2*q+1)*(1+t)))
    return v
def cover(f, l, r, name, mono=None, minw=Q(1, 10**9), geo=True):
    st = [(l, r)]; n = 0; mn = None
    while st:
        l, r = st.pop(); n += 1; v = f(l, r)
        if v > 0:
            lo = v.lower(); mn = lo if mn is None or lo < mn else mn; continue
        if r-l < minw: print('FAIL', name, float(l.p)/float(l.q), v); return False, n, mn
        m = (l+r)/2; st += [(l, m), (m, r)]
    print('  %-34s boxes %7d  min lower bound over boxes %s' % (name, n, mn.str(4))); return True, n, mn
# t<0: only 2.92 l/t^2 - sum 2 b k^2/(1+ct) >= 1  (H=G=0)
def neg(l, r):
    # l/t^2 decreases in t on (-1,inf) (integral of u/(1+ut)), 1/(1+ct) decreases in t : lower bound with endpoints
    tl, tr = A(l), A(r)
    return A(dec('2.92'))*ell(tr) - sum((2*A(b)*A(k)**2 for q, k, b in trip), arb(0))/(1+A(c)*tl) - 1
print('(A) constant 2.92')
t0 = time.time()
# x <= 1e-4: l/t^2 >= (t - log x)/1 with t>=-1, i.e. >= -1-log(1e-4) ; 1+ct >= 1-c
v = A(dec('2.92'))*(-1 - A(Q(1, 10**4)).log()) - sum((2*A(b)*A(k)**2 for q, k, b in trip), arb(0))/(1-A(c)) - 1
print('  x<=1e-4:', v.str(6)); assert v > 0
ok1 = cover(neg, Q(-9999, 10000), Q(-1, 100), 't in [-.9999,-.01]')[0]
# -.01<=t<0 : l/t^2>=1/2
v = A(dec('1.46')) - sum((2*A(b)*A(k)**2 for q, k, b in trip), arb(0))/(1-A(c)/100) - 1
print('  -.01<=t<0:', v.str(6)); assert v > 0
# 0<t<1e-5: l/t^2>=1/2-t/3 ; numerator cth^2+2kh>=0 ; t^{2q-1}/((2q+1)(1+t)) <= value at right end
T = A(Q(1, 10**5))
v = A(dec('2.92'))*(A(Q(1, 2))-T/3) - 1 - sum((2*A(b)*A(k)**2 for q, k, b in trip), arb(0)) - sum((A(b)*(T**A(2*q-1) if q != Q(1,2) else arb(1))/A(2*q+1) for q, k, b in trip), arb(0))
print('  0<t<1e-5:', v.str(6)); assert v > 0
def pos(l, r):
    # H/t increasing in t? use: h>=0, first fraction increasing in h; evaluate with monotone pieces: enclosure on the ball
    return PhiA(ball(l, r))
ok2 = True
pts = [Q(1, 10**5), Q(1, 10**4), Q(1, 10**3), Q(1, 100), Q(1, 10), Q(1), Q(4), Q(16), Q(64)]
for a, b in zip(pts, pts[1:]): ok2 &= cover(pos, a, b, 't in [%s,%s]' % (a, b))[0]
# t>=64 : h_2>=.48 t? H_2/t = t/2-1+log(1+t)/t >= t/2-1 >= .48 t iff t>=50. drop the other H's (h>=0 terms)
k2, b2 = trip[2][1], trip[2][2]
# Q_2/t^2 >= 2(c t h^2 + 2k h - k^2)/(1+ct) - t^3/(5(1+t)),  with h>=.48t, c t/(1+ct) >= 64c/(1+64c)
r = 64*A(c)/(1+64*A(c)); lead = 2*r*A(dec('.48'))**2 - A(Q(1, 5))
rest = 1 + sum((2*A(b)*A(k)**2 for q, k, b in trip), arb(0)) + sum((A(b)/A(2*q+1)*0 + A(b) for q, k, b in trip[:2]), arb(0))
v = A(b2)*lead*4096 - rest; print('  t>=64: .0057*(%s)*64^2 - (%s) = %s' % (lead.str(5), rest.str(5), v.str(6))); assert v > 0
# t^{2q-1}/((2q+1)(1+t)) <= 1 for q=1/2 (1/(2(1+t))), q=3/4: sqrt t/(2.5(1+t)) <=1 : fine
print('  (A) ok:', ok1 and ok2, ' %.1f s' % (time.time()-t0)); assert ok1 and ok2
# ---------------- (B)
print('(B) constant 2.895')
c = dec('.978796'); kk = dec('.386182'); K = dec('2.895')
tab = '0 0 .01 .071289 .025 .116099 .05 .181731 .1 .284495 .2 .447379 .3 .578782 .5 .808337 .8 1.100578 1 1.280287 1.4 1.627533 2 2.124272 3 3.504104 4 4.546197 6 6.795919 9 10.712546 13 17.100233 20 31.745171 30 60.663331 50 147.511101 80 351.428375'.split()
tn = [dec(s) for s in tab[0::2]]; wn = [dec(s) for s in tab[1::2]]
assert all(x < y for x, y in zip(tn, tn[1:])) and all(x < y for x, y in zip(wn, wn[1:]))
P = []  # w = a + b x (x=1+t) on [1+t_i,1+t_{i+1}]
for i in range(len(tn)-1):
    b = (wn[i+1]-wn[i])/(tn[i+1]-tn[i]); a = wn[i]-b*(1+tn[i]); P.append((tn[i], tn[i+1], a, b))
H0 = [arb(0)]; F0 = [Q(0)]
for tl, tr, a, b in P:
    xl, xr = 1+tl, 1+tr
    H0.append(H0[-1] + A(a)*(A(xr)/A(xl)).log() + A(b*(xr-xl)))
    F0.append(F0[-1] + a*a*(xr-xl) + a*b*(xr**2-xl**2) + b*b*(xr**3-xl**3)/3)
def val(i, t):
    """(2.895 l + Q)/t^2 - 1 on piece i>=1, ball t"""
    tl, tr, a, b = P[i]; x = 1+t; xl = 1+tl
    H = H0[i] + A(a)*(x/A(xl)).log() + A(b)*(t-A(tl)); F = A(F0[i]) + A(a*a)*(x-A(xl)) + A(a*b)*(x*x-A(xl)**2) + A(b*b)*(x**3-A(xl)**3)/3
    h = H/t
    return A(K)*ell(t) - 1 + 2*(A(c)*t*h*h + 2*A(kk)*h - A(kk)**2)/(1+A(c)*t) - F/(x*t*t)
def dval(i, t):
    """derivative of t^2*(val)= K l + Q - t^2 : returns (value, derivative) of f = K l + Q - t^2 """
    tl, tr, a, b = P[i]; x = 1+t; xl = 1+tl
    H = H0[i] + A(a)*(x/A(xl)).log() + A(b)*(t-A(tl)); F = A(F0[i]) + A(a*a)*(x-A(xl)) + A(a*b)*(x*x-A(xl)**2) + A(b*b)*(x**3-A(xl)**3)/3
    w = A(a)+A(b)*x; N = H-A(kk)*t; D = 1+A(c)*t
    f = A(K)*(t-x.log()) + 2*(H*H - N*N/D) - F/x - t*t
    df = A(K)*(1-1/x) + 2*(2*H*w/x - 2*N*(w/x-A(kk))/D + N*N*A(c)/(D*D)) - w*w/x + F/(x*x) - 2*t
    return f, df
t0 = time.time()
# t<0
def negB(l, r): return A(K)*ell(A(r)) - 2*A(kk)**2/(1+A(c)*A(l)) - 1
X = Q(1, 10**7)
v = A(K)*(-1-A(X).log()) - 2*A(kk)**2/(1-A(c)) - 1; print('  x<=1e-7:', v.str(6)); assert v > 0
okB = cover(negB, X-1, Q(-1, 100), 't in [1e-7-1,-.01]')[0]
v = A(K)/2 - 2*A(kk)**2/(1-A(c)/100) - 1; print('  -.01<=t<0:', v.str(6)); assert v > 0
# first positive piece [0,.01], w = m t : H = int m u/(1+u) du >= m t^2/(2(1+t)), F = m^2 t^3/3; l/t^2 >= 1/(2+4t/3)
m = P[0][3]
def first(l, r):
    t = ball(l, r); tl, tr = A(l), A(r); h = A(m)*tl/(2*(1+tl))
    return A(K)/(2+4*tr/3) - 1 + 2*(A(c)*tl*h*h + 2*A(kk)*h - A(kk)**2)/(1+A(c)*tr) + (2*A(kk)**2*(1/(1+A(c)*tr)-1/(1+A(c)*tl)))*1 - A(m)**2*tr/(3*(1+tr))
okB &= cover(first, Q(0), Q(1, 100), 't in [0,.01]')[0]
tot = 0
for i in range(1, len(P)):
    def f(l, r, i=i):
        t = ball(l, r); v = val(i, t)
        if v > 0: return v
        md = A((l+r)/2); f0, _ = dval(i, md); _, d = dval(i, t); e = f0 + d*arb(0, A((r-l)/2).upper())
        return e/(A(r)**2) if e > 0 else v
    o, n, mn = cover(f, P[i][0], P[i][1], 't in [%s,%s]' % (P[i][0], P[i][1])); okB &= o; tot += n
# t>=80
H80 = H0[-1]/80; print('  H(81)/80 =', H80.str(8)); assert H80 > A(dec('2.5'))
lam = wn[-1]/81
# continuation w = lam*x for t>=80: H'=lam, H/t >= 2.5 needs lam>=2.5
assert lam > dec('2.5')
v = 160*A(c)/(1+80*A(c))*A(dec('2.5'))**2 - 2*A(kk)**2 - A(lam)**2/3*(A(Q(81, 80)))**2
print('  t>=80: printed lower bound for Q/t^2 =', v.str(8)); assert v > 1
# w<=lam x on [0,81]?  (text: "Since w(x)<=lambda x") check at nodes (w piecewise linear)
assert all(wn[i] <= lam*(1+tn[i]) for i in range(len(tn)))
print('  (B) ok:', okB, ' boxes on the table pieces', tot, ' %.1f s' % (time.time()-t0)); assert okB
print('ALL OK')
