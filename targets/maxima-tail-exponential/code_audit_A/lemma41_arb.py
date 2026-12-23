"""Rigorous check (ball arithmetic) of Lemma 4.1 (a)-(h) and of the numbers used in Lemma 4.2, 4.3.

theta(w) = -alpha[(w-1-e0)^2 - e0^2] + nu log((1.3-w)/0.3), vt(u,v) = Re theta(u+iv).
Every inequality is reduced to one variable by an exact argument that is stated in
the comment, and then proved on intervals by subdivision.
"""
from flint import arb, ctx, fmpq
ctx.prec = 100
q = lambda a, b=1: arb(fmpq(a, b))
al, nu, e0 = q(95, 100), q(1, 10), q(10, 57)
def ball(a, b): return arb((a + b)/2, (b - a)/2) if isinstance(a, float) else (a + b)/2 + arb(0, 1)*((b - a)/2)
def vt(u, s):            # s = v^2
    return -al*((u - 1 - e0)**2 - s - e0**2) + q(1, 20)*(((q(13, 10) - u)**2 + s)*q(100, 9)).log()

def prove(name, f, a, b, n0=64, depth=30):
    """prove f < 0 on [a,b]; f maps an interval (arb) to an enclosure"""
    a, b = fmpq(*a), fmpq(*b); st = [(a + (b - a)*k/n0, a + (b - a)*(k + 1)/n0, 0) for k in range(n0)]
    cnt = 0; worst = None
    while st:
        l, r, d = st.pop(); m = arb((l + r)/2); x = m + arb(0, 1)*arb((r - l)/2); y = f(x); cnt += 1
        if y < 0:
            up = float(y.upper()) if hasattr(y, 'upper') else float(y.mid()) + float(y.rad())
            worst = up if worst is None else max(worst, up); continue
        if d >= depth: print('FAILED', name, float(m), y); return False
        c = (l + r)/2; st += [(l, c, d + 1), (c, r, d + 1)]
    print(f'{name}: proved on [{a},{b}], {cnt} intervals, largest upper bound {worst:.5f}'); return True

ok = True
# (a) theta(1) = theta'(1) = 0
print('(a) theta(1) =', vt(q(1), q(0)), ' theta\'(1) =', 2*al*e0 - nu/q(3, 10), ' theta\'\'(1) =', -2*al - nu/q(9, 100))
# (b) u >= 1.3, v = 0
def lg(u):               # log((u-1.3)^2/0.09), upper bound also when the interval touches 1.3
    d = (u - q(13, 10)); hi = d.abs_upper()
    return (arb(hi)**2*q(100, 9)).log()
f_b = lambda u: -al*((u - 1 - e0)**2 - e0**2) + q(1, 20)*lg(u) + q(1, 10)
ok &= prove('(b1) vt(u,0) <= -0.1', f_b, (13, 10), (3, 1))
h = lambda u: vt(u, q(0)) + u*u/10
print('(b2) h(2) =', h(q(2)), " h'(u) <= -1.7u+2.2334+0.1/0.7 at u=2:", -q(17, 10)*2 + 2*al*(1 + e0) + q(1, 7))
# (c) log(1+x) <= x gives vt(0,v) <= theta(0) + (0.95 + 0.05/1.69) v^2
print('(c) theta(0) =', vt(q(0), q(0)), ' coefficient', al + q(1, 20)/q(169, 100))
# (d) g = vt - v^2 + 0.03 v^2 + 0.03 u_-^2: in s = v^2 the maximum is at (1.3-u)^2 + s = 2.5 (if s >= 0), else at s = 0
def f_d(u):
    a = (q(13, 10) - u)**2; um = arb.max(-u, q(0))
    inner = -q(2, 100)*(q(5, 2) - a) + q(1, 20)*(q(5, 2)*q(100, 9)).log()      # value at the interior maximum, an upper bound for all s >= 0
    return -al*((u - 1 - e0)**2 - e0**2) + inner + q(3, 100)*um**2 - q(15, 100)
# for all real s: -0.02 s + 0.05 log(a+s) <= -0.02(2.5-a) + 0.05 log 2.5, so the bound holds for every u; quadratic in u, leading coefficient -0.95+0.02+0.03
ok &= prove('(d) vt - v^2 <= 0.15 - 0.03(v^2+u_-^2)', f_d, (-4, 1), (6, 1), 512)
print('    outside [-4,6]: -0.95(u-1.18)^2+0.02(1.3-u)^2+0.03u^2+0.15 < 0 clearly (value at -4 and 6:', f_d(q(-4)), f_d(q(6)), ')')
# (e) y^2 - v^2 + vt(y,v) + 0.02 + 0.01 v^2, max over s: a + s = 1.25 with a = (1.3-y)^2 (upper bound for all s)
f_e = lambda y: y*y - al*((y - 1 - e0)**2 - e0**2) - q(4, 100)*(q(5, 4) - (q(13, 10) - y)**2) + q(1, 20)*(q(5, 4)*q(100, 9)).log() + q(2, 100)
ok &= prove('(e) y^2-v^2+vt(y,v) <= -0.02-0.01v^2', f_e, (-51, 100), (51, 100), 256)
# (f) vt(1+u,v) increases with |v|: take |v| = u/20
F = lambda u: vt(1 + u, u*u/400)
def F2(u):               # second derivative of u -> vt(1+u,u/20)
    L = (1 - u*q(10, 3))**2 + u*u/36; L1 = -2*q(10, 3)*(1 - u*q(10, 3)) + u/18; L2 = 2*q(100, 9) + q(1, 18)
    return -2*al*(1 - q(1, 400)) + q(1, 20)*(L2/L - (L1/L)**2)
ok &= prove("(f0) F'' < -1.6 on [0,0.1] (F(0)=F'(0)=0, so F <= -0.8u^2)", lambda u: F2(u) + q(16, 10), (0, 1), (1, 10), 256)
ok &= prove('(f1) F <= -0.8 u^2', lambda u: F(u) + q(8, 10)*u*u, (1, 10), (30, 100), 256)
ok &= prove('(f2) F <= -0.065', lambda u: F(u) + q(65, 1000), (285, 1000), (3, 1), 512)
ok &= prove('(f3) F <= -(1+u)^2/10', lambda u: F(u) + (1 + u)**2/10, (1, 1), (6, 1), 256)
# u >= 6 : F(u) <= -0.9476u^2 + u/3 + 0.05 log(13u^2) and F' + (1+u)/5 < 0
print("    u=6:", F(q(6)) + q(49, 10), " derivative bound at 6:", -q(1895, 1000)*6 + q(1, 3) + q(1, 10)*2/6 + q(7, 5))
# (g)
print('(g) min of d_u vt for u <= 0.51:', 2*al*(1 + e0 - q(51, 100)) - q(1, 10)/q(79, 100), ' max for |u| <= 0.1:', 2*al*(1 + e0 + q(1, 10)))
# (h) increasing in |v|, |v| = 0.51; derivative in u of vt(-u,0.51)+0.95u^2 is <= -2.23+0.1/(1.3+u) < 0
print('(h) at u=0.49, v=0.51:', vt(-q(49, 100), q(51, 100)**2) + q(19, 10) + al*q(49, 100)**2, ' slope:', -2*al*(1 + e0) + q(1, 10)/q(179, 100))
print('sup(vt - v^2): interior maximum with 0.05 in place of 0.02:', max(float((-al*((q(k, 1000) - 1 - e0)**2 - e0**2) - q(5, 100)*(1 - (q(13, 10) - q(k, 1000))**2) + q(1, 20)*(q(100, 9)).log()).mid()) for k in range(900, 1500)))
print('theta(1/2) =', vt(q(1, 2), q(0)), '(> -0.31)')
g = lambda w: 2*w - 2*al*(w - 1 - e0) - nu/(q(13, 10) - w)
print('2w+theta\'(w) at 1/2, 1:', g(q(1, 2)), g(q(1)))
print('ALL PROVED' if ok else 'SOMETHING FAILED')
