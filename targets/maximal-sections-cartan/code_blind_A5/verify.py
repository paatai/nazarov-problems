# Curated by Paata Ivanisvili
"""Exact verification for blind_reconstruction_A5.md (rational arithmetic only; python-flint and sympy).   usage: verify.py 8   or   verify.py 4
m=2k. Notation of the report: X=xi, Y=sqrt3*eta, z=X^2-Y^2, tau=Y/X, u=Y^2, A=X-Y, B=X+Y, S=4Y/3, rho=r1+r2, w=(T+E(S+r1-r2))/rho,
  Omega(E,T;x) = D * int_0^A int_0^B Q1(r1) Q2(r2) (1-w^2)_+^(k-1) dr2 dr1,   Q1=[(A-r1)r1(B+r1)]^(k-1), Q2=[(A+r2)r2(B-r2)]^(k-1), D=(3k-1)!/(k-1)!^3/(AB(A+B))^(2k-1).
Step 1: Taylor coefficients of Omega.  Step 2: phi and phi''.  Step 3: numbers lambda_j.  Step 4: representation of the odd coefficients.  Step 5: a priori bounds.  Step 6: the inequality.
Step 7 (m=8): the two formulas of Statement 3.   Step 8: independent check of ell_m(P_K-A_K)=0 on the level of kernels."""
import sys
from math import comb, factorial
from flint import fmpq_poly as P, fmpq as q, fmpq_mat
import sympy as sp
m = int(sys.argv[1]) if len(sys.argv) > 1 else 8; k = m // 2; assert m in (4, 8)
z, Y, u, a, t, E2, sv = sp.symbols('z Y u a tau E2 s'); R_ = lambda v: sp.Rational(int(v.p), int(v.q)); NORM = q(factorial(3 * k - 1), factorial(k - 1) ** 3)

def dbl(A, B, Pa, n):
    """int_0^A int_0^B Q1(r1) Q2(r2) Pa(r1,r2) rho^(-n), n even, n<=2k-2; Pa: dict (i,j)->coefficient.  Exact for rational A,B>0.
    r2 = rho-r1; Q2(r2)Pa = sum_l c_l(r1) rho^l.  Terms l<n-1 give poles at r1=0,-B that are cancelled by Q1 (Q2(-r)=(-1)^(k-1)Q1(r) has zeros of order k-1 there); the term
    l=n-1 gives a logarithm; the antiderivative G of Q1*c_(n-1) vanishes at 0, A, -B (asserted), so partial integration leaves a polynomial."""
    A, B = q(A), q(B); Q1 = (P([A, -1]) * P([0, 1]) * P([B, 1])) ** (k - 1); Q2 = (P([A, 1]) * P([0, 1]) * P([B, -1])) ** (k - 1); tot = q(0); byj = {}; cl = {}
    def Int(p): F = p.integral(); return F(A) - F(q(0))
    for (i, j), c in Pa.items(): byj[j] = byj.get(j, P([0])) + P([0] * i + [c])
    for j, pa in byj.items():
        co = (Q2 * P([0] * j + [1])).coeffs()
        for l in range(len(co)):
            s = P([0])
            for M in range(l, len(co)):
                if co[M] != 0: s += P([0] * (M - l) + [co[M] * comb(M, l) * (-1) ** (M - l)])
            cl[l] = cl.get(l, P([0])) + s * pa
    r, rB = P([0, 1]), P([B, 1])
    for l, c in cl.items():
        e = l - n; W = Q1 * c
        if e >= 0: tot += Int(W * (rB ** (e + 1) - r ** (e + 1))) / (e + 1)
        elif e == -1:
            G = W.integral(); assert G(A) == 0 and G(-B) == 0; q1, r1 = divmod(G, rB); q2, r2 = divmod(G, r); assert r1 == 0 and r2 == 0; tot -= Int(q1 - q2)
        else:
            d = -(e + 1); q1, r1 = divmod(W, rB ** d); q2, r2 = divmod(W, r ** d); assert r1 == 0 and r2 == 0; tot += Int(q1 - q2) / (e + 1)
    return tot
def power(S, n):          # (S+r1-r2)^n as dict
    return {(i, j): q(factorial(n), factorial(i) * factorial(j) * factorial(n - i - j)) * (-1) ** j * S ** (n - i - j) for i in range(n + 1) for j in range(n - i + 1)}
D = lambda A, B: NORM / (q(A) * q(B) * (q(A) + q(B))) ** (2 * k - 1)
def interpolate(val, mons, degree):
    """val(tau) (tau in (0,1), X=1) is a rational function: polynomial of degree <= degree divided by z^(2k-1).  Finds c_d with val = sum c_d tau^d and proves the identity:
    both sides times z^(2k-1) are polynomials of degree <= degree; compared at more than degree points."""
    N = max(degree, 2 * (2 * k - 1) + max(mons)) + 3; pts = [q(j, N + 2) for j in range(1, N + 1)]; v = [val(p) for p in pts]; n = len(mons)
    M = fmpq_mat(n, n, [p ** d for p in pts[:n] for d in mons]).solve(fmpq_mat(n, 1, v[:n])); c = {d: M[i, 0] for i, d in enumerate(mons)}
    for p, w in zip(pts, v): assert sum(c[d] * p ** d for d in mons) == w
    return c
# ---- Step 1.  X^(2k-1) Omega = sum_{i+j<=2k-2} R_ij(X,Y) T^i E^j + c_corner/z (T+ES)^(2k) + o(...)
R = {}
for h in range(k):
    for i in range(2 * h, -1, -1):
        j = 2 * h - i; cf = q((-1) ** h * comb(k - 1, h) * comb(2 * h, i)); mons = [d for d in range(2 * k - 2 - i + 1) if (d - j) % 2 == 0]
        R[i, j] = interpolate(lambda y: cf * D(1 - y, 1 + y) * dbl(1 - y, 1 + y, power(4 * y / 3, j), 2 * h), mons, 6 * k - 4 - i)
cc = q((-1) ** k) * NORM * q(factorial(k - 1) ** 2, factorial(2 * k - 1)) / (2 * k) / q(2) ** (2 * k - 1)
print('Step 1: Taylor coefficients of Omega found and proved;  R_00 =', {d: str(c) for d, c in R[0, 0].items()}, ' corner constant', cc)
def dens(i, j):           # alpha_ij = int z^(2k) A_ij(z,Y) dY :  A_ij = z^(-2k) int_0^z (1/2) zeta^(2k) R_ij(X^2=zeta+Y^2) d zeta
    if i + j == 2 * k: return R_(cc) * comb(2 * k, i) * (4 * Y / 3) ** j / (4 * k)
    s = sp.expand(sum(R_(c) * Y ** d * (sv + Y ** 2) ** ((2 * k - 2 - i - d) // 2) for d, c in R[i, j].items())); return sp.expand(sum(c * z ** (g + 1) * Y ** h / (2 * (2 * k + g + 1)) for (g, h), c in sp.Poly(s, sv, Y).terms()))
Aij = {(i, 2 * h - i): dens(i, 2 * h - i) for h in range(k + 1) for i in range(2 * h + 1)}
# ---- Step 2.  E[mu1-mu2]*sqrt2 = X phi(tau)
def Efirst(y): return D(1 - y, 1 + y) * dbl(1 - y, 1 + y, {(2, 0): q(1), (1, 1): q(2), (0, 2): q(1)}, 0)
ph = interpolate(Efirst, list(range(0, 2 * k + 1, 2)), 6 * k - 2); phi = sum(R_(c) * t ** d for d, c in ph.items()); ph2 = sp.Poly(sp.diff(phi, t, 2), t)
print("Step 2: phi'' =", sp.factor(ph2.as_expr()))
v2 = sp.Poly(ph2.as_expr().subs(t, sp.sqrt(u)), u); dv2 = v2.diff(u); assert dv2.eval(0) < 0 and dv2.eval(1) < 0 and (dv2.degree() <= 1 or (dv2.eval(0) < 0 and sp.Poly(dv2.as_expr(), u).count_roots(0, 1) == 0))
e_low = v2.eval(1) / 2; print("        phi'' decreases in tau^2; e(sigma,tau) >= phi''(1)/2 =", e_low)
# ---- Step 3.  -ell_m( (1+E^2/3)^(1/2) sum nu_j E^(2j) ) = sum (-1)^(j+1) lambda_j nu_j,  s^2 = 3E^2(1-E^2/9)^2/(1+E^2/3)^3
W = sp.symbols('W'); ell = [sp.rf(sp.Rational(-m, 2), j) / sp.rf(sp.Rational(1, 2), j) for j in range(k + 1)]; ser = 0
for j in range(1, k + 1):   # E^2 as a series in W=s^2
    g = sp.symbols('g'); e = sp.series(3 * (ser + g * W ** j) * (1 - (ser + g * W ** j) / 9) ** 2 / (1 + (ser + g * W ** j) / 3) ** 3, W, 0, j + 1).removeO(); ser += sp.solve(sp.expand(e).coeff(W, j) - (1 if j == 1 else 0), g)[0] * W ** j
def ellE(j, pw): f = sp.expand(sp.series((1 + ser / 3) ** sp.Rational(pw, 2) * ser ** j, W, 0, k + 1).removeO()); return sum(ell[i] * f.coeff(W, i) for i in range(k + 1))
Lam = [ellE(j, 1) for j in range(k + 1)]; lam = [None] + [(-1) ** j * Lam[j] for j in range(1, k + 1)]; assert all(l > 0 for l in lam[1:]); print('Step 3: lambda =', [str(l) for l in lam[1:]], ' ell_m on even powers of s:', [str(l) for l in ell])
# ---- Step 4.  odd i: alpha_ij = int z^(2k) B_ij delta dY, delta = 3XX'+Y = (3/2)z'+4Y
def odd(P_):
    rem = sp.expand(P_ * z ** (2 * k)); b = 0
    while rem != 0:
        (g, h), c = max(sp.Poly(rem, z, Y).terms(), key=lambda v: v[0][1]); term = c * sp.Rational(3, 8) / (g + 1) * z ** (g + 1) * Y ** (h - 1); b += term; rem = sp.expand(rem - sp.Rational(8, 3) * Y * sp.diff(term, z) + sp.diff(term, Y))
    assert sp.expand(sp.Rational(8, 3) * Y * sp.diff(b, z) - sp.diff(b, Y) - P_ * z ** (2 * k)) == 0; return sp.expand(sp.Rational(2, 3) * sp.diff(b, z) / z ** (2 * k))
Bij = {key: odd(v) for key, v in Aij.items() if key[0] % 2}
def pos(e, sign): p = sp.Poly(sp.expand(sign * e).subs(Y, sp.sqrt(u)), z, u); assert all(c > 0 for c in p.coeffs()); return p.as_expr()
sg = {key: (-1) ** (sum(key) // 2) for key in Aij}      # sign of B_ij (i odd) and of A_ij (i even, i>0): (-1)^((i+j)/2)
B = {key: pos(v, sg[key]) for key, v in Bij.items()}; A = {key: pos(v, sg[key]) for key, v in Aij.items() if key[0] % 2 == 0 and key[0] > 0}; C = {key: pos(sp.expand(v / Y), sg[key]) for key, v in Aij.items() if key[0] % 2 and sum(key) < 2 * k}
print('Step 4: |B_11| =', sp.factor(B[1, 1]), ' |A_20| =', sp.factor(A[2, 0]), '; all signs are (-1)^((i+j)/2), all coefficients in (z,u) have one sign')
for key in sorted(Aij, key=lambda v: (sum(v), v)): print('        A_%d%d = %s' % (key + (sp.factor(Aij[key]),)) + ('' if key[0] % 2 == 0 else ';   B_%d%d = %s' % (key + (sp.factor(Bij[key]),))))
# ---- Step 5.  sup of |A_ij| X^(..)/( |Y| |A_20| ) by comparison of coefficients (X^2=z+u)
def sup(num, pw): n = sp.Poly(sp.expand(num * (z + u) ** pw), z, u); d = sp.Poly(A[2, 0], z, u); assert set(n.monoms()) <= set(d.monoms()); return max(n.coeff_monomial(mo) / d.coeff_monomial(mo) for mo in n.monoms())
s11 = sup(C[1, 1], 0); c0 = sp.Rational(2, 3); xb = s11 / 2 * c0; print('Step 5: |x| <=', xb, '=', float(xb))
if k == 4:
    s13, s22, s31, s40 = sup(C[1, 3], 0), sup(A[2, 2], 0), sup(C[3, 1], 1), sup(A[4, 0], 1); yb = (c0 * s13 + 2 * s22 * xb + 3 * c0 * s31 * xb ** 2 + 4 * s40 * xb ** 3) / 2; print('        |y| <=', float(yb)); xm, ym = sp.Rational(41, 200), sp.Rational(6, 5); assert yb < ym
else: xm, ym = sp.Rational(41, 200), sp.Rational(0)
if xb >= xm: xm = sp.Rational(int(xb * 100) + 1, 100)
assert xb < xm; print('        box: |x| <= %s, |y| <= %s (units of X)' % (xm, ym))
# ---- Step 6.  2k (x b0 + ... )^2 <= theta e Gamma ;  a = x^2
G = lambda D_, i, j: D_.get((i, j), 0)
if k == 4:
    b0 = lam[1] * B[1, 1] + lam[2] * (B[1, 3] + B[3, 1] * a) + lam[3] * (B[1, 5] + B[3, 3] * a + B[5, 1] * a ** 2) + lam[4] * (B[1, 7] + B[3, 5] * a + B[5, 3] * a ** 2 + B[7, 1] * a ** 3)
    b1 = lam[3] * (B[1, 3] + 3 * B[3, 1] * a) + lam[4] * (B[1, 5] + 3 * B[3, 3] * a + 5 * B[5, 1] * a ** 2); b2 = 3 * lam[4] * B[3, 1]
    g0 = lam[1] * A[2, 0] + lam[2] * (A[2, 2] + A[4, 0] * a) + lam[3] * (A[2, 4] + A[4, 2] * a + A[6, 0] * a ** 2) + lam[4] * (A[2, 6] + A[4, 4] * a + A[6, 2] * a ** 2 + A[8, 0] * a ** 3)
    g1 = lam[3] * (A[2, 2] + 2 * A[4, 0] * a) + lam[4] * (A[2, 4] + 2 * A[4, 2] * a + 3 * A[6, 0] * a ** 2); g2 = lam[3] * A[2, 0] + lam[4] * (A[2, 2] + 6 * A[4, 0] * a)
    F = {'b0': b0, 'b1': sp.cancel(b1 / z), 'b2': sp.cancel(b2 / z), 'g0': g0, 'g1': sp.cancel(g1 / z), 'g2': sp.cancel(g2 / z)}
else:
    F = {'b0': lam[1] * B[1, 1] + lam[2] * (B[1, 3] + B[3, 1] * a), 'g0': lam[1] * A[2, 0] + lam[2] * (A[2, 2] + A[4, 0] * a)}
x, y = sp.symbols('x y'); al = {key: (Bij[key] if key[0] % 2 else Aij[key]) for key in Aij if key[0] > 0}                   # check of (6.1)
def assembled(par): sub_ = {key: (v if key[0] % 2 == par else sp.Integer(0)) for key, v in al.items()}; q_ = lambda n: sum(sub_[i, n - i] * x ** i for i in range(1, n + 1)); n_ = [sub_[1, 1] * x + sub_[2, 0] * x ** 2, q_(4)] + ([q_(6) + sp.diff(q_(4), x) * y + sub_[2, 0] * y ** 2, q_(8) + sp.diff(q_(6), x) * y + sp.diff(q_(4), x, 2) * y ** 2 / 2] if k == 4 else []); return sum((-1) ** j * lam[j + 1] * n_[j] for j in range(k))
bk = lambda e: e.subs({u: Y ** 2, a: x ** 2}); Bcal = -(x * bk(b0) - y * (bk(b1) - x * y * bk(b2))) if k == 4 else -x * bk(F['b0']); Gam = x ** 2 * bk(g0) - 2 * x * y * bk(g1) + y ** 2 * bk(g2) if k == 4 else x ** 2 * bk(F['g0'])
assert sp.expand(assembled(1) - Bcal) == 0 and sp.expand(assembled(0) + Gam) == 0; print('Step 6: formula (6.1) for B and Gamma checked symbolically')
Fq = {}
for key, e in F.items():
    p = sp.Poly(sp.expand(e), z, u, a); assert all(c > 0 for c in p.coeffs()); Fq[key] = [(mo, q(int(c.p), int(c.q))) for mo, c in p.terms()]
ev = lambda key, z_, u_, a_: sum(c * z_ ** mo[0] * u_ ** mo[1] * a_ ** mo[2] for mo, c in Fq[key])
toq = lambda r: q(int(r.p), int(r.q)); theta = q(9, 10) if k == 4 else q(9, 10); te = theta * toq(sp.Rational(e_low)); am, pm = toq(xm ** 2), toq(xm * ym); NU, NA = 400, 6; worst = [None] * 3
for iu in range(NU):
    u1, u2 = q(iu, NU), q(iu + 1, NU); z1, z2 = 1 - u2, 1 - u1
    for ia in range(NA):
        a1, a2 = am * ia / NA, am * (ia + 1) / NA; lo = {key: ev(key, z1, u1, a1) for key in Fq}; hi = {key: ev(key, z2, u2, a2) for key in Fq}
        M11 = te * lo['g0'] - 2 * k * hi['b0'] ** 2; assert M11 > 0; worst[0] = M11 if worst[0] is None else min(worst[0], M11)
        if k == 4:
            top, bot = hi['b1'] + pm * hi['b2'], lo['b1'] - pm * hi['b2']; assert bot > -top
            M22 = te * lo['g2'] - 2 * k * z2 * top ** 2; assert M22 > 0; worst[1] = M22 if worst[1] is None else min(worst[1], M22)
            up = -te * lo['g1'] + 2 * k * hi['b0'] * top; dn = -te * hi['g1'] + 2 * k * (lo['b0'] if bot > 0 else hi['b0']) * bot; M12 = max(abs(up), abs(dn)); d = M11 * M22 - z2 * M12 ** 2; assert d > 0; rel = d / (M11 * M22); worst[2] = rel if worst[2] is None else min(worst[2], rel)
print('Step 6: PROVED with theta = %s, e >= %s: %d cells; smallest M11 %.5f' % (theta, e_low, NU * NA, float(worst[0])) + ('' if k == 2 else ', M22/z %.5f, det/(M11 M22) %.3f' % (float(worst[1]), float(worst[2]))))
# ---- Step 7.  Statement 3
if k == 4:
    c = sp.Poly(sp.expand((Aij[0, 0]).subs(Y, sp.sqrt(3) * sp.symbols('eta'))), z, sp.symbols('eta')).coeffs(); print('Step 7: A_K(q) ~ int z^9(...): coefficients in proportion', [str(v / c[0] * 539) for v in c], '; A_K(q)/C_W = 35/16 * %s * int z^9(539 z^3+...) d eta = (5/2048)/16: %s' % (c[0] / 539, sp.Rational(35, 16) * c[0] / 539 == sp.Rational(5, 2048 * 16)))
    s = sp.symbols('sigma'); e1 = sp.cancel((phi.subs(t, 1) - phi - sp.diff(phi, t) * (1 - t)) / (1 - t) ** 2); g = sp.Poly(sp.expand(6 * e1 * (1 - sp.Rational(2, 3) * t ** 2) - (1 - t ** 2)), t); print('        6 e(1,tau)(1-2tau^2/3)-(1-tau^2) on [0,1]: values at 0, 1:', g.eval(0), g.eval(1), ' real roots in [0,1]:', g.count_roots(0, 1)); assert g.eval(0) > 0 and g.count_roots(0, 1) == 0
# ---- Step 8.  kernels of P_K: (2k/c_m... ) f^(eps) = cos(eps) * const * E[rho g(V/rho)], g(b)=E|w0-b| ; ell_m must annihilate the excess, and ell_m(p) ~ Laplacian of xi
cm = q(factorial(2 * k), 4 ** k * factorial(k)) / factorial(k - 1); gb = [cm / k] + [2 * cm * (-1) ** (j - 1) * comb(k - 1, j - 1) / q((2 * j - 1) * 2 * j) for j in range(1, k + 1)]; Gj = []
for j in range(k + 1):
    Gj.append(sum(R_(c) * t ** d for d, c in interpolate((lambda y: gb[0] * Efirst(y)) if j == 0 else (lambda y: gb[j] * D(1 - y, 1 + y) * dbl(1 - y, 1 + y, power(4 * y / 3, 2 * j), 2 * j - 2)), list(range(0, 2 * k + 1, 2)), 6 * k - 2).items()))
exc = sp.expand(sum(ellE(j, -1) * sp.diff(Gj[j], t, 2) for j in range(k + 1))); print('Step 8: second tau-derivative of ell_m(f^eps):', exc); assert exc == 0
X = sp.symbols('X'); pk = sum(Lam[j] * sum(R_(c) * t ** d for d, c in R[0, 2 * j].items()) for j in range(k)) + Lam[k] * R_(cc) * (4 * t / 3) ** (2 * k) / (1 - t ** 2); rt = sp.cancel(pk * (1 - t ** 2) / (3 - t ** 2)); print('        ell_m(p) X z/(3X^2-Y^2) = const:', rt); assert rt.is_number
c_f = sp.expand(sum(ellE(j, -1) * Gj[j] for j in range(k + 1))); print('        ell_m(f^eps) = (1/2) * %s * xi; (1/2) Laplacian of it = ell_m(p):' % c_f, sp.simplify(sp.Rational(m, 4) * c_f - 2 * R_(cm) * rt) == 0); assert sp.simplify(sp.Rational(m, 4) * c_f - 2 * R_(cm) * rt) == 0
# ---- Step 9.  independent check of Step 1: p(x;eps,t)=int_G delta(<x,g u_eps>-t)dg satisfies  Delta_x p = p_tt  and, as a function of u=r u_eps (homogeneous of degree -1 in (u,t)),
#               Delta_u p = |x|^2 p_tt.  These equations determine all coefficients from R_00 and R_11;  R_00 is checked against phi by (1/2) Delta f_* = p_0.
X, Ys, ep, ts = sp.symbols('X Ys epsilon t_'); zs = X ** 2 - Ys ** 2; Om = {(i, j): sum(R_(c) * Ys ** d * X ** (2 * k - 2 - i - d) for d, c in cs.items()) / X ** (2 * k - 1) for (i, j), cs in R.items()}
Om.update({(i, 2 * k - i): R_(cc) * comb(2 * k, i) * (4 * Ys / 3) ** (2 * k - i) / zs / X ** (2 * k - 1) for i in range(2 * k + 1)}); lp = lambda f: sp.diff(f, X, 2) + 3 * sp.diff(f, Ys, 2) + m * ((1 / X + 2 * X / zs) * sp.diff(f, X) - 6 * Ys / zs * sp.diff(f, Ys))
n1 = 0
for (i, j) in list(Om):
    if i + j + 2 <= 2 * k: assert sp.cancel(sp.together(lp(Om[i, j]) - 4 * (i + 2) * (i + 1) * (Om[i + 2, j] + (Om[i + 2, j - 2] / 3 if j >= 2 else 0)))) == 0; n1 += 1
ser_ = lambda f: sp.series(f, ep, 0, 2 * k + 2).removeO(); base = {}
for j in range(2 * k + 1):
    for i in range(2 * k + 1 - j):
        if (i + j) % 2 == 0: base[i, j] = sp.Poly(ser_((sp.sqrt(3) * sp.tan(ep)) ** j * 2 ** i / sp.cos(ep) ** (i + 1)), ep)
p2 = {}                      # coefficients of eps^a t^i, a+i<=2k
for (i, j), P_ in base.items():
    for (ax,), c in P_.terms():
        if ax + i <= 2 * k: p2[ax, i] = p2.get((ax, i), 0) + c * Om[i, j]
tn = sp.Poly(sp.series(3 * m * sp.tan(3 * ep), ep, 0, 2 * k).removeO(), ep); n2 = 0; dd_ = 3 * m + 2
for ax in range(2 * k - 1):
    for i in range(2 * k - 1 - ax):
        if (ax + i) % 2: continue
        lhs = (ax + 2) * (ax + 1) * p2.get((ax + 2, i), 0) - sum(c * b * p2.get((b, i), 0) for (g,), c in tn.terms() for b in [ax - g + 1] if b >= 1) + ((i + 1) ** 2 - (dd_ - 2) * (i + 1)) * p2.get((ax, i), 0) - (X ** 2 + Ys ** 2 / 3) * (i + 2) * (i + 1) * p2.get((ax, i + 2), 0)
        assert sp.cancel(sp.together(sp.expand(lhs))) == 0; n2 += 1
fs = R_(cm) / (2 * k) * X * phi.subs(t, Ys / X); assert sp.cancel(sp.together(lp(fs) / 2 - 2 * R_(cm) * Om[0, 0])) == 0
print('Step 9: Delta_x p = p_tt: %d coefficient identities; Delta_u p = |x|^2 p_tt: %d identities; (1/2) Delta f_* = p_0: all true' % (n1, n2))
