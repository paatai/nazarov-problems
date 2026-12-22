"""Curated by Paata Ivanisvili
N197, second reading: the earlier lower bound 0.43757 for d = 3, C. Hoppen, N. Wormald, arXiv:1308.0266, Theorem 9.2.
From the vectors (9.2)-(9.5) of that proof (each is compared here with its defining sum), the operation Op_1 (delete a vertex of degree 1
with its neighbour) and the condition that vertices of degree 1 do not accumulate, dy_4/dp is a rational function; its integral over
[0,1] is enclosed in exact integers. Two misprints of the arXiv text are corrected: the expected output in the case (9.4) is
8p^2(p^2+1)/((1+p)^5(1-p)), printed 8p(...); the denominator of dy_4/dp contains 1+p, printed 1-p^2. The constant 0.43757463 is right."""
import sympy as sp
p = sp.symbols('p'); q = 1 + p
phi = sp.Matrix([p, 1 - 2 * p, p - 1]); e1, e2, e3 = [sp.Matrix(3, 1, lambda i, _: int(i == j)) for j in range(3)]
A1 = -e1 - p * e2 - (1 - p) * e3 + (2 - p) * phi                                   # expected change of (n1,n2,n3) in Op_1; output 1
v = [sp.Matrix([4 * p * (p**2 + 1) / q**2, (8 * p**5 - 5 * p**4 - 6 * p**2 - 8 * p + 3) / ((1 - p) * q**3), 2 * (2 * p - 3) * (1 + p**2) / q**2]),
     sp.Matrix([12 * p**2 / q**4, 8 * p * (3 * p**3 - 3 * p**2 - 3 * p + 1) / (q**5 * (1 - p)), 4 * p * (3 * p - 5) / q**4]),
     sp.Matrix([8 * p**3 / q**4, 4 * p**2 * (4 * p**3 - 9 * p**2 - 4 * p + 1) / (q**5 * (1 - p)), 8 * p**2 * (p - 3) / q**4]),
     sp.Matrix([8 * p**4 / q**4, 2 * p**3 * (8 * p**3 - 9 * p**2 - 8 * p + 1) / (q**5 * (1 - p)), 8 * p**3 * (p - 2) / q**4])]
o = [(1 + 3 * p**2) / ((1 - p) * q**3), 4 * p * (p**2 + 1) / (q**5 * (1 - p)), 8 * p**2 * (p**2 + 1) / (q**5 * (1 - p)), 2 * p**3 * (p**2 + 3) / (q**5 * (1 - p))]
# direct sums over i, i1, i2, as power series in p up to order R, against the closed forms
R = 24
def h(m): return m * (1 - p)**2 * p**(m - 1)
def ser(f): return sp.Poly(sp.series(sp.together(f), p, 0, R).removeO(), p)
def trunc(P): return sp.Poly({m: c for m, c in sp.Poly(P, p).terms() if m[0] < R} or {(0,): 0}, p)
def check(k, terms):
    tot = [sp.Poly(0, p)] * 4
    for w, c2, c3, nphi, out in terms:
        w = trunc(sp.expand(w))
        for t, c in enumerate((nphi * phi[0], c2 + nphi * phi[1], c3 + nphi * phi[2], out)): tot[t] = trunc(tot[t] + w * sp.Poly(c, p))
    return all(tot[t] == ser((list(v[k]) + [o[k]])[t]) for t in range(4))
B = range(1, R // 2 + 2)
print('(9.2)', check(0, [(h(2 * i - 1), -(2 * i - 1), -2, 4, i) for i in B]))
print('(9.3)', check(1, [(h(2 * i) * p**(2 * a + 2 * b - 4) * (1 - p)**2, -(2 * i + 2 * a + 2 * b - 4), -4, 6, i + a + b - 1) for i in B for a in B for b in B if 2 * i + 2 * a + 2 * b - 5 < R]))
print('(9.4)', check(2, [(2 * h(2 * i) * p**(2 * a + 2 * b - 3) * (1 - p)**2, -(2 * i + 2 * a + 2 * b - 5), -4, 2, i + a + b - 1) for i in B for a in B for b in B if 2 * i + 2 * a + 2 * b - 4 < R]))
print('(9.5)', check(3, [(h(2 * i) * p**(2 * a + 2 * b - 2) * (1 - p)**2, -(2 * i + 2 * a + 2 * b - 3), -4, 4, i + a + b) for i in B for a in B for b in B if 2 * i + 2 * a + 2 * b - 3 < R]))
A2 = sum(v, sp.zeros(3, 1)); r = -A2[0] / A1[0]
d2, d3, d4 = [sp.together(x) for x in (r * A1[1] + A2[1], r * A1[2] + A2[2], r + sum(o))]
ds = sp.cancel(2 * d2 + 3 * d3); lg = sp.factor(sp.cancel((2 * d2 - p * ds) / ds)); print('s dp/ds =', lg)     # so s = 3(1-p)^2
f = sp.factor(sp.cancel(d4 / ds * 3 * (1 - p)**2 / lg)); print('dy4/dp =', f)
num, den = [sp.Poly(sp.expand(x), p) for x in sp.fraction(f)]
if den.LC() < 0: num, den = -num, -den
g = sp.lambdify(p, f, 'mpmath'); import mpmath as mp; mp.mp.dps = 25
print('integral over [0,1], quadrature:', mp.quad(g, [0, .25, .5, .75, 1]))
# rigorous enclosure in integers: numerator = P1 - P2, denominator, all with nonnegative coefficients
c = [int(x) for x in num.all_coeffs()[::-1]]; m = [int(x) for x in den.all_coeffs()[::-1]]; assert min(m) >= 0
n, S = 10**6, 10**30; D = max(len(c), len(m)) - 1
ev = lambda co, k: sum(a * k**j * n**(D - j) for j, a in enumerate(co) if a)
pos, neg = [max(a, 0) for a in c], [max(-a, 0) for a in c]; lo = hi = 0; a = (ev(pos, 0), ev(neg, 0), ev(m, 0))
for k in range(1, n + 1):
    b = (ev(pos, k), ev(neg, k), ev(m, k)); x, y = a[0] - b[1], b[0] - a[1]
    lo += S * x // (b[2] if x >= 0 else a[2]); hi += -(-S * y // (a[2] if y >= 0 else b[2])); a = b
print('enclosure in exact integers:', lo * 10**9 // (S * n), 'e-9  <= integral <=', hi * 10**9 // (S * n) + 1, 'e-9')
