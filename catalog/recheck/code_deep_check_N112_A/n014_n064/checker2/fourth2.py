# Curated by Paata Ivanisvili
"""Own check of the constant 28.223 in Proposition "fourth" (main.tex l. 1411-1484): |kappa_4|^2 <= 72 n J, J <= .39198611 = 28.223/72.
(A) scalar inequality  .48+1.60967 t-x^2 t^2+sum lambda Q_{w,k+a,c}(x) >= 0  for x > 0, t = x-1, w = x((x-b)_+ + a), exact (Bernstein coefficients of polynomials with rational coefficients);
(B) dual certificate for the maximum of J over the moments (own small semidefinite program, rounded to rationals, all conditions exact).
Moments m_ij = E tr(A^i B^j)/n in the order V,m,W | S3,T3,U,Z3 | D,E,J,F,B4 | z2 = tr M^2/n;  all of absolute value <= 1 (l. 1462)."""
import sys
from math import comb
from flint import fmpq, fmpq_poly
O, I = fmpq(0), fmpq(1); P = fmpq_poly; X = P([0, 1])

# ---------------------------------------------------------------- (A)
ROWS = [(3020, 60, 50, 70, 35), (22924, 80, 50, 70, 20), (11917, 80, 50, 85, 20), (5800, 100, 50, 85, 10)]
def integ(p): return P([O] + [p[i] / (i + 1) for i in range(p.degree() + 1)])
def nonneg(p, a, b, dp=0):
    """p >= 0 on [a,b]: Bernstein coefficients >= 0, bisection"""
    c = p(P([a, b - a])); N = p.degree()
    if all(sum((c[i] * fmpq(comb(k, i), comb(N, i)) for i in range(k + 1)), O) >= 0 for k in range(N + 1)): return True
    if dp > 25: return False
    m = (a + b) / 2; return nonneg(p, a, m, dp + 1) and nonneg(p, m, b, dp + 1)
def scalar():
    """on each interval between the break points the function times x(1+.7t)(1+.85t) is a polynomial"""
    t = X - 1; dens = {fmpq(70, 100): 1 + fmpq(70, 100) * t, fmpq(85, 100): 1 + fmpq(85, 100) * t}; full = X * dens[fmpq(70, 100)] * dens[fmpq(85, 100)]; ok = True
    for lo, hi in ((O, fmpq(6, 10)), (fmpq(6, 10), fmpq(8, 10)), (fmpq(8, 10), I), (I, None)):
        S = full * (fmpq(48, 100) + fmpq(160967, 100000) * t - X * X * t * t)
        for l, b, a, c, k in ROWS:
            l, b, a, c, k = fmpq(l, 10 ** 4), fmpq(b, 100), fmpq(a, 100), fmpq(c, 100), fmpq(k, 100); on = lo >= b; u = X - b if on else P([0])                       # u = (x-b)_+
            H = a * t + (u * u - (1 - b) ** 2) / 2                                                                                                          # int_1^x ((u-b)_+ + a) du
            w2 = X * X * (u + a) * (u + a); F1 = integ(X * X * a * a); F = F1 if not on else F1(b) + integ(w2) - integ(w2)(b)                                   # int_0^x w^2
            other = dens[fmpq(85, 100) if c == fmpq(70, 100) else fmpq(70, 100)]
            S += l * (2 * (H * H * full - (H - (k + a) * t) * (H - (k + a) * t) * X * other) - F * dens[c] * other)                                             # Q = 2(H^2-(H-kt)^2/(1+ct))-F/x
        if hi is None: D = S.degree(); sh = S(X + 1); r = P([sh[D - i] for i in range(D + 1)]); good = nonneg(S, I, fmpq(2)) and nonneg(r, O, I) and sh[D] > 0     # [1,2] and t = 1/z, 0 < z <= 1
        else: good = nonneg(S, lo, hi)
        ok &= good; print('   (A) x in [%s,%s]: degree %d  %s' % (lo, hi if hi is not None else 'oo', S.degree(), 'ok' if good else 'FAILS'))
    return ok

# ---------------------------------------------------------------- (B)
NAMES = 'V m W S3 T3 U Z3 D E J F B4 z2'.split(); ix = {k: i for i, k in enumerate(NAMES)}
def L(c=0, **k):
    """affine form c + sum k_i mu_i as a list (13 coefficients, constant last)"""
    v = [O] * 14; v[13] = fmpq(c)
    for a, b in k.items(): v[ix[a]] += fmpq(b)
    return v
def add(u, v, c=I): return [a + c * b for a, b in zip(u, v)]
q = fmpq
def e(k): return L(**{k: 1})
mom = {(0, 0): L(1), (1, 0): L(), (0, 1): L(), (2, 0): e('V'), (1, 1): e('m'), (0, 2): e('W'), (3, 0): e('S3'), (2, 1): e('T3'), (1, 2): e('U'), (0, 3): e('Z3'), (4, 0): e('D'), (3, 1): e('E'), (2, 2): e('J'), (1, 3): e('F'), (0, 4): e('B4')}
bas = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
MH = [[mom[a[0] + b[0], a[1] + b[1]] for b in bas] for a in bas]
MA = [[L(q(1, 3), V=q(1, 3) - 2), L(V=1, m=-3)], [L(V=1, m=-3), L(m=1, W=-3)]]
MB = [[L(z2=1), L(m=1)], [L(m=1), L(1)]]
MC = [[L(m=1, W=-3), L(U=1, Z3=-3)], [L(U=1, Z3=-3), L(F=q(4, 3), B4=-q(10, 3), z2=q(2, 9))]]
def Rl(l): return L(q(1, 5) + q(l, 2) + q(l * l, 3), V=q(6, 5) + q(3 * l, 2) + q(l * l, 3) - 2 * (1 + l) ** 2, S3=q(4, 5) + q(l, 2) - 2 * (1 + l), D=q(1, 5))
SC = [L(q(48, 100), D=-1, S3=-2, V=-1), Rl(1), Rl(2)]
k_, c_ = q(23, 100), q(6, 100); g = lambda t: 2 * k_ * t / (k_ + 2 * (1 + k_) * t); g1 = 2 * k_ * k_ / (k_ + 2 * (1 + k_) * c_) ** 2                                       # g' = 2k^2/(k+2(1+k)t)^2
OBJ = add(L(V=1, m=2, W=1, T3=2, U=2, J=1 + k_, z2=-(1 + k_)), L(c_ * c_ * g1 * q(16, 3), m=-q(16, 3) * (g(c_) + c_ * g1)))
def psd(M):
    A = [list(r) for r in M]; n = len(A)
    for i in range(n):
        if A[i][i] <= 0: return False
        for a in range(i + 1, n):
            f = A[a][i] / A[i][i]
            for b in range(i, n): A[a][b] -= f * A[i][b]
    return True
def dual():
    import numpy as np, clarabel
    from scipy import sparse
    fl = lambda z: float(int(z.p)) / float(int(z.q)); s2 = 2 ** .5; rows, h, cones = [], [], []
    for M in (MH, MA, MB, MC):
        n = len(M)
        for j in range(n):
            for i in range(j + 1): f = 1 if i == j else s2; rows.append([-f * fl(z) for z in M[i][j][:13]]); h.append(f * fl(M[i][j][13]))
        cones.append(clarabel.PSDTriangleConeT(n))
    for r in SC: rows.append([-fl(z) for z in r[:13]]); h.append(fl(r[13]))
    cones.append(clarabel.NonnegativeConeT(3)); st = clarabel.DefaultSettings(); st.verbose = False; st.max_threads = 1
    s = clarabel.DefaultSolver(sparse.csc_matrix((13, 13)), np.array([-fl(z) for z in OBJ[:13]]), sparse.csc_matrix(np.array(rows)), np.array(h), cones, st).solve(); z = s.z; pos = 0; tot = list(OBJ); ok = True; rd = lambda v: q(int(round(v * 10 ** 10)), 10 ** 10)
    for M in (MH, MA, MB, MC):
        n = len(M); Z = [[O] * n for _ in range(n)]
        for j in range(n):
            for i in range(j + 1): v = rd(z[pos] / (1 if i == j else s2)); Z[i][j] = Z[j][i] = v; pos += 1
        for i in range(n): Z[i][i] += q(2, 10 ** 9)
        ok &= psd(Z)
        for i in range(n):
            for j in range(n): tot = add(tot, M[i][j], Z[i][j])
    for r in SC: v = max(O, rd(z[pos])); pos += 1; tot = add(tot, r, v)
    b = tot[13] + sum((abs(v) for v in tot[:13]), O); print('   (B) status %s, optimum %.9f; exact dual bound J <= %.9f, 72 J <= %.7f, multipliers positive definite: %s' % (s.status, fl(OBJ[13]) - s.obj_val, fl(b), 72 * fl(b), ok)); return ok and 72 * b < q(28223, 1000)
if __name__ == '__main__':
    a = scalar(); b = dual(); print('constant 28.223: ' + ('VERIFIED' if a and b else 'NOT verified'))
