# Curated by Paata Ivanisvili
# Verification of the examples in Proposition 8.1 of the paper (inequalities that fail) in ball arithmetic (python-flint, Arb).
# Every quantity is computed from the definitions: hat mu(q) = int conj(zeta)^q dmu, delta = exp(-2 sum hat mu(q) z^q), the minimizer v of |v| with
# v(0) = 1 and (delta v)^(k) = 0 for k in K, then |v|^2, |v(zeta)|, int |v|^2 dmu, and Psi_n, Lambda(M,n), D(M,n) from exp(2Mz/(1-z)) = sum E_q z^q.
# (a) is also checked, and (d) is checked, in exact rational arithmetic. The ball inequalities are certified, since the balls separate. Run: python3 verify_examples.py
import math
from fractions import Fraction as Fr
from flint import acb, arb, acb_mat, acb_series, ctx

def n2(z): return z.real * z.real + z.imag * z.imag
def e(x): t = 2 * arb.pi() * arb(x); return acb(t.cos(), t.sin())
def F(q): return arb(q.numerator) / arb(q.denominator)

def cost_and_v(atoms, K):                          # atoms: list of (mass as Fraction, point as acb); returns v (coefficients 0..max K)
    N = max(K); mu = [sum((F(w) * z.conjugate() ** q for w, z in atoms), acb(0)) for q in range(N + 1)]
    ctx.cap = N + 1; d = acb_series([acb(0)] + [-2 * mu[q] for q in range(1, N + 1)], N + 1).exp(); d = [d[i] for i in range(N + 1)]
    n = len(K); A = acb_mat(n, N, [d[k - i] if i <= k else acb(0) for k in K for i in range(1, N + 1)]); b = acb_mat(n, 1, [-d[k] for k in K])
    AH = acb_mat(N, n, [A[r, c].conjugate() for c in range(N) for r in range(n)]); y = AH * (A * AH).solve(b)       # least norm solution of A w = b
    return [acb(1)] + [y[i, 0] for i in range(N)]

def values(atoms, K, pts=()):
    v = cost_and_v(atoms, K); ev = lambda z: n2(sum((v[i] * z ** i for i in range(len(v))), acb(0)))
    I = sum((F(w) * ev(z) for w, z in atoms), arb(0)); return sum((n2(t) for t in v), arb(0)), I, [ev(z) for z in pts]

def E(M, n):                                       # E_0..E_n, M a ball
    a = [arb(1)]
    for q in range(1, n + 1): a.append(2 * M * sum((j * a[q - j] for j in range(1, q + 1)), arb(0)) / q)
    return a
def D2(M, n): return sum((x * x for x in E(M, n)), arb(0))
def Lam(M, n): return sum(E(M, n), arb(0))
def Psi_upper(s, n):                               # an upper bound of Psi_n(s): t with D(t,n)^2 >= s, then Lambda(t,n)^2
    lo, hi = arb(0), arb(1)
    while not D2(hi, n) > s: hi = hi * 2
    for _ in range(ctx.prec):
        m = ((lo + hi) / 2).mid()
        if D2(m, n) > s: hi = m
        else: lo = m
    return Lam(hi, n) ** 2

ctx.prec = 400
print("(a) K = {3}, masses 21/4 at 1, 11/4 at -1")
at = [(Fr(21, 4), acb(1)), (Fr(11, 4), acb(-1))]; c, I, _ = values(at, [3]); P = 8 * Psi_upper(c, 1); print("    |v|^2 = %s, int |v|^2 dmu = %s, mu(T) Psi_1 = %s, fails: %s, cost^2 < D^2: %s" % (c.str(12), I.str(12), P.str(12), bool(I > P), bool(c < D2(arb(8), 1))))
d1, d2, d3 = Fr(-5), Fr(-7, 2), Fr(325, 6); G = 1 + d1 ** 2 + d2 ** 2; v = [Fr(1), -d3 / G * d2, -d3 / G * d1, -d3 / G]          # exact
assert v[3] + d1 * v[2] + d2 * v[1] + d3 == 0; n = sum(x * x for x in v); I = Fr(21, 4) * sum(v) ** 2 + Fr(11, 4) * (v[0] - v[1] + v[2] - v[3]) ** 2
X = I - 8 * n; assert n == Fr(107002, 1377) and X > 0 and X ** 2 > 4 * 64 * (n - 1); print("    exact: |v|^2 = %s, int |v|^2 dmu = %s = %.6f; (int - 8|v|^2)^2 > 256(|v|^2 - 1): True" % (n, I, float(I)))   # 8 Psi_1(s) = 8 s + 16 sqrt(s-1)

print("(b) K = {600}, 588 atoms, total mass 4")
k, a, M = 600, 0.35, Fr(4); t0 = 2 * math.asin(math.sqrt(a / (2 * k))); g = lambda t: k * t + a / math.tan(t / 2); T = []
for j in range(math.ceil(g(t0) / (2 * math.pi) + 1e-9), math.floor(g(2 * math.pi - t0) / (2 * math.pi) - 1e-9) + 1):
    l, h = t0, 2 * math.pi - t0
    for _ in range(60): c_ = (l + h) / 2; l, h = (c_, h) if g(c_) < 2 * math.pi * j else (l, c_)
    T.append((l + h) / 2)
w = [1 / max(k - a / 2 / math.sin(t / 2) ** 2, .2 * k) for t in T]; S = sum(w); xs = [Fr(round(t / (2 * math.pi) * 10 ** 7), 10 ** 7) for t in T]
ms = [Fr(round(0.9 * c_ / S * 10 ** 9), 10 ** 9) for c_ in w]; ms[0] += Fr(9, 10) - sum(ms)
ctx.prec = 3000; at = [(M * Fr(1, 10), acb(1))] + [(M * m_, e(F(x_))) for m_, x_ in zip(ms, xs)]; assert sum(q[0] for q in at) == M and len(at) == 588
c, I, _ = values(at, [k]); L2 = Lam(arb(4), 1) ** 2; print("    |v|^2 = %s, int |v|^2 dmu = %s, mu(T) Lambda(4,1)^2 = %s, fails: %s, cost^2 < D^2: %s" % (c.str(10), I.str(12), (4 * L2).str(12), bool(I > 4 * L2), bool(c < D2(arb(4), 1))))

ctx.prec = 400
print("(c) K = {3,6,9,12}, six atoms, total mass 1.0275")
ws = [Fr(s) for s in ("0.3513", "0.2839", "0.0185", "0.0429", "0.0106", "0.2929")]; xs = [Fr(s) for s in ("0.62066", "0.95487", "0.96006", "0.96457", "0.75003", "0.2908")]
M = Fr("1.0275"); assert sum(ws) == Fr("1.0001"); at = [(M * w_ / sum(ws), e(F(x_))) for w_, x_ in zip(ws, xs)]; z0 = e(arb("0.28385"))
c, I, p = values(at, [3, 6, 9, 12], [z0]); L = Lam(F(M), 4); print("    |v|^2 = %s, |v(z0)| = %s, Lambda(1.0275,4) = %s, fails: %s, cost^2 < D^2: %s" % (c.str(10), p[0].sqrt().str(10), L.str(10), bool(p[0].sqrt() > L), bool(c < D2(F(M), 4))))

print("(d) K = {2,3}, mass 190 at each of the points (1 +- i sqrt(399))/20 = e^{+-i psi}, cos psi = 1/20 (exact rational arithmetic)")
cs = [Fr(1), Fr(1, 20)]
for q in range(2, 7): cs.append(2 * Fr(1, 20) * cs[-1] - cs[-2])                          # cos(q psi)
M = Fr(380); mu = [M * t for t in cs[:4]]; d = [Fr(1)]
for q in range(1, 4): d.append(-Fr(2, q) * sum(j * mu[j] * d[q - j] for j in range(1, q + 1)))
rows = [[d[k - i] for i in range(1, k + 1)] + [Fr(0)] * (3 - k) for k in (2, 3)]; rhs = [-d[2], -d[3]]          # sum_i d_{k-i} v_i = -d_k
g00, g01, g11 = (sum(x * y for x, y in zip(rows[a_], rows[b_])) for a_, b_ in ((0, 0), (0, 1), (1, 1))); det = g00 * g11 - g01 ** 2
y0, y1 = (g11 * rhs[0] - g01 * rhs[1]) / det, (g00 * rhs[1] - g01 * rhs[0]) / det; v = [Fr(1)] + [y0 * rows[0][i] + y1 * rows[1][i] for i in range(3)]
assert all(sum(d[k - i] * v[i] for i in range(k + 1)) == 0 for k in (2, 3)); N2 = sum(t * t for t in v)
val = sum(v[i] * v[j] * cs[abs(i - j)] for i in range(4) for j in range(4)); at1 = sum(v) ** 2; t = Fr("85.15"); E1, E2 = 2 * t, 2 * t + 2 * t * t
assert 1 + E1 ** 2 + E2 ** 2 > N2 and (1 + E1 + E2) ** 2 < val and at1 > val
print("    |v|^2 = %.2f, |v|^2 at both atoms = %.2f, |v(1)|^2 = %.2f; D(85.15,2)^2 = %.2f > |v|^2 and Lambda(85.15,2)^2 = %.2f, so Psi_2(|v|^2) < |v(atom)|^2: True; cost^2 < D(380,2)^2: %s" % (N2, val, at1, 1 + E1 ** 2 + E2 ** 2, (1 + E1 + E2) ** 2, N2 < 1 + (2 * M) ** 2 + (2 * M + 2 * M * M) ** 2))
