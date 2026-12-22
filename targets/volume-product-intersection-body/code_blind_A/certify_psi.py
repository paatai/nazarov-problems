"""Certificate for the one-variable inequality of the proof of Statement 1.2.  Integers and fractions only (standard library).

  q(t)   = 1 + t + t^2 + t^3 + t^4
  psi(t) = 60 c - 3 - 2(t-1) - 42 c (1 - q/18)^2 - k [ (9/64)(1+t)^2 + (7/64)(1+t-q/6)^2 ],   c = 3538/10000,  k = 983/100.

Claim: psi(t) > 0 for 547/1000 <= t <= 1826/1000.
Check 1: a table.  On [a,b]:  q is increasing and g(t) = 1+t-q(t)/6 is concave for t > 0, so
   psi >= 60c - 3 - 2(b-1) - 42c max{(1-q(a)/18)^2,(1-q(b)/18)^2} - k(9/64)(1+b)^2 - k(7/64) max{|min(g(a),g(b))|, |1+b-q(a)/6|}^2 .
Check 2 (independent): Sturm's theorem for the polynomial psi on the whole interval.
Check 4 (only for a remark): the same for psi - 2.
Check 3: the rational constants:  c <= 1/(1+sqrt(10/3)),  k >= 7+2 sqrt 2,  0.547 <= sqrt(3/10),  sqrt(10/3) <= 1.826.
"""
from fractions import Fraction as F
c, k = F(3538, 10000), F(983, 100)
lo, hi = F(547, 1000), F(1826, 1000)
q = lambda t: 1 + t + t**2 + t**3 + t**4
g = lambda t: 1 + t - q(t) / 6

# Check 3.  1/c - 1 >= sqrt(10/3);  (k-7)^2 >= 8;  lo^2 <= 3/10;  hi^2 >= 10/3
assert (1 / c - 1) ** 2 >= F(10, 3) and k > 7 and (k - 7) ** 2 >= 8 and lo**2 <= F(3, 10) and hi**2 >= F(10, 3)
print('constants: ok')

# Check 1
def bound(a, b):
    t1 = 60 * c - 3 - 2 * (b - 1)
    t2 = 42 * c * max((1 - q(a) / 18) ** 2, (1 - q(b) / 18) ** 2)
    t3 = k * F(9, 64) * (1 + b) ** 2
    t4 = k * F(7, 64) * max(abs(min(g(a), g(b))), abs(1 + b - q(a) / 6)) ** 2
    return t1, t2, t3, t4, t1 - t2 - t3 - t4
pts = [lo] + [F(x, 100) for x in (75, 95, 120, 160)] + [hi]
print(f'{"a":>6s} {"b":>6s} {"q(a)":>8s} {"q(b)":>8s} | {"T1":>7s} {"T2":>7s} {"T3":>7s} {"T4":>7s} | lower bound')
for a, b in zip(pts, pts[1:]):
    t = bound(a, b)
    print(f'{float(a):6.3f} {float(b):6.3f} {float(q(a)):8.4f} {float(q(b)):8.4f} | ' + ' '.join(f'{float(z):7.3f}' for z in t[:4]) + f' | {float(t[4]):6.3f}')
    assert t[4] > 0
print('table: psi > 0 on [0.547, 1.826]')

# Check 2
def mul(p, r):
    s = [F(0)] * (len(p) + len(r) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(r): s[i + j] += x * y
    return s
def add(*ps):
    s = [F(0)] * max(map(len, ps))
    for p in ps:
        for i, x in enumerate(p): s[i] += x
    return s
sc = lambda z, p: [z * x for x in p]
Q = [F(1)] * 5
A = add([F(1)], sc(F(-1, 18), Q)); G = add([F(1), F(1)], sc(F(-1, 6), Q)); L = [F(1), F(1)]
psi = add([60 * c - 3 + 2, F(-2)], sc(-42 * c, mul(A, A)), sc(-k * F(9, 64), mul(L, L)), sc(-k * F(7, 64), mul(G, G)))
ev = lambda p, t: sum(x * t**i for i, x in enumerate(p))
for t in (F(1), F(3, 5), F(17, 10)):                     # the polynomial agrees with the formula
    assert ev(psi, t) == 60*c - 3 - 2*(t-1) - 42*c*(1-q(t)/18)**2 - k*(F(9,64)*(1+t)**2 + F(7,64)*(1+t-q(t)/6)**2)
def trim(p):
    while p and p[-1] == 0: p = p[:-1]
    return p
def rem(p, d):
    p = p[:]
    while len(p) >= len(d):
        z = p[-1] / d[-1]; n = len(p) - len(d)
        for i, x in enumerate(d): p[n + i] -= z * x
        p = p[:-1]
    return trim(p)
def zeros(poly):                                         # number of zeros in (lo, hi] by Sturm's theorem
    S = [trim(poly), trim([i * x for i, x in enumerate(poly)][1:])]
    while len(S[-1]) > 1:
        r = sc(F(-1), rem(S[-2], S[-1]))
        assert r                                         # poly and its derivative have no common factor
        S.append(r)
    def changes(t):
        v = [x for x in (ev(p, t) for p in S) if x != 0]
        return sum(1 for x, y in zip(v, v[1:]) if x * y < 0)
    return changes(lo) - changes(hi)
psi2 = add(psi, [F(-2)])
for name, f in (('psi', psi), ('psi - 2', psi2)):
    n = zeros(f); print(f'Sturm: zeros of {name} in (0.547, 1.826]: {n}; value at 0.547: {float(ev(f, lo)):.4f}; at 1.826: {float(ev(f, hi)):.4f}')
    assert n == 0 and ev(f, lo) > 0
m = min(ev(psi, lo + (hi - lo) * F(i, 2000)) for i in range(2001)); print('smallest value on a grid (information only):', round(float(m), 4))
print('CERTIFIED: psi > 0, and even psi > 2, on [0.547, 1.826]')
