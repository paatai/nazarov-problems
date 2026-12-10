"""R5: formal jets of smooth (BP5) meridians at the pole and at the equator, n = 2k+2 (exact arithmetic, sympy).

Meridian germs:  equator  x = X(y) = R + sum_{j>=1} a_j y^{2j};   pole  y = Y(x) = Z + sum_{j>=1} b_j x^{2j}.
Derived germs (all as truncated power series):
  u(z)    radial function at elevation arcsin z:  u sqrt(1-z^2) = X(u z);          g = u^{2k+1}  (equatorial radial jet)
  H(s)    support function, normal at angle arcsin s from the axis (pole side):  maximise x s + Y(x) sqrt(1-s^2)
  Ht(w)   = H(sqrt(1-w^2)), support near the equatorial normal:  maximise X(y) sqrt(1-w^2) + y w
  rho(v)  radial function at angle arcsin v from the axis:  rho sqrt(1-v^2) = Y(rho v);  gt(v) = rho^{2k+1} / sqrt(1-v^2)
(BP5), integrated form (Lemma lem:even): I_k(s) = int_0^s g(z)(s^2-z^2)^{k-1} dz = C' s^{2k-1} / H(s), C' = N_k Z R^{2k+1}.
  (i)  near s = 0:  Phi(s) H(s) = C',  Phi(s) = int_0^1 g(sx)(1-x^2)^{k-1} dx = sum_j [g]_{2j} s^{2j} B_j,
                    B_j = int_0^1 x^{2j}(1-x^2)^{k-1} dx;
  (ii) near s = 1 (s^2 = 1 - w^2):
        sum_{i<k} binom(k-1,i) (-1)^i (1-w^2)^{k-1-i} mu_{2i}  -  sum_j [gt]_{2j} c_j w^{2j+2k}  =  C' (1-w^2)^{k-1/2} / Ht(w),
        mu_{2i} = int_0^1 z^{2i} g(z) dz (global moments: unknowns),  c_j = int_0^1 t^{2j+1} (t^2-1)^{k-1} dt.
Order-by-order solution: (ii)_0..(ii)_{k-1} fix the k moments in terms of a_1..a_{k-1}; (i)_m fixes b_m; for m >= k,
(ii)_m fixes a_m and (i)_m fixes b_m.  The script checks, at every order, that the new equations are affine in the new
unknown with a pivot that does not vanish, that no consistency condition on the free parameters a_1..a_{k-1} appears,
and that the free parameters equal to the ellipse values reproduce the ellipse E_{R,Z}.
Usage: python3 r5_jets.py k N [R Z]   (R, Z rationals; free parameters kept symbolic)
"""
import sys
import sympy as sp


class TS:
    """Truncated power series sum_{m<=M} c[m] X^m (sympy coefficients)."""

    def __init__(self, coeffs, M):
        self.M = M
        c = list(coeffs[:M + 1])
        self.c = c + [sp.Integer(0)] * (M + 1 - len(c))

    @staticmethod
    def const(a, M):
        return TS([sp.sympify(a)], M)

    @staticmethod
    def var(M):
        return TS([0, 1], M)

    def __add__(self, o):
        o = o if isinstance(o, TS) else TS.const(o, self.M)
        return TS([sp.expand(x + y) for x, y in zip(self.c, o.c)], self.M)

    __radd__ = __add__

    def __neg__(self):
        return TS([-x for x in self.c], self.M)

    def __sub__(self, o):
        return self + (-o if isinstance(o, TS) else TS.const(-o, self.M))

    def __rsub__(self, o):
        return TS.const(o, self.M) - self

    def __mul__(self, o):
        if not isinstance(o, TS):
            return TS([sp.expand(x * o) for x in self.c], self.M)
        out = [sp.Integer(0)] * (self.M + 1)
        for i, x in enumerate(self.c):
            if x == 0:
                continue
            for j in range(0, self.M + 1 - i):
                y = o.c[j]
                if y != 0:
                    out[i + j] += x * y
        return TS([sp.expand(v) for v in out], self.M)

    __rmul__ = __mul__

    def pow(self, e):
        r = TS.const(1, self.M)
        for _ in range(e):
            r = r * self
        return r

    def inv(self):
        a0 = self.c[0]
        out = [sp.Integer(0)] * (self.M + 1)
        out[0] = 1 / a0
        for m in range(1, self.M + 1):
            acc = sum(self.c[j] * out[m - j] for j in range(1, m + 1))
            out[m] = sp.expand(-acc / a0)
        return TS(out, self.M)

    def coeff(self, m):
        return self.c[m]


def binom_series_1mx2(r, M):
    """(1 - X^2)^r truncated."""
    out = [sp.Integer(0)] * (M + 1)
    for j in range(0, M // 2 + 1):
        out[2 * j] = sp.binomial(r, j) * (-1) ** j
    return TS(out, M)


def build(k, N, R, Z, a, b, mus):
    M = 2 * N + 2
    X = TS.var(M)
    one_m = binom_series_1mx2(sp.Rational(1, 2), M)       # sqrt(1-X^2)
    one_m_inv = binom_series_1mx2(sp.Rational(-1, 2), M)  # (1-X^2)^(-1/2)

    def Xfun(y):  # X(y) for a series y with y(0)=0
        out = TS.const(R, M)
        y2 = y * y
        p = TS.const(1, M)
        for j in range(1, N + 2):
            p = p * y2
            if j <= len(a):
                out = out + p * a[j - 1]
        return out

    def Yfun(x):
        out = TS.const(Z, M)
        x2 = x * x
        p = TS.const(1, M)
        for j in range(1, N + 2):
            p = p * x2
            if j <= len(b):
                out = out + p * b[j - 1]
        return out

    def dXfun(y):  # X'(y) - 2 a_1 y
        out = TS.const(0, M)
        for j in range(2, len(a) + 1):
            out = out + y.pow(2 * j - 1) * (2 * j * a[j - 1])
        return out

    def dYfun(x):
        out = TS.const(0, M)
        for j in range(2, len(b) + 1):
            out = out + x.pow(2 * j - 1) * (2 * j * b[j - 1])
        return out

    # equatorial radial: u sqrt(1-z^2) = X(u z)
    u = TS.const(R, M)
    for _ in range(N + 2):
        u = Xfun(u * X) * one_m_inv
    g = u.pow(2 * k + 1)
    # pole support: Y'(x) = -s / sqrt(1-s^2), x odd series in s
    tan_s = X * one_m_inv
    xs = TS.const(0, M)
    for _ in range(N + 3):
        xs = (-tan_s - dYfun(xs)) * (1 / (2 * b[0]))
    H = xs * X + Yfun(xs) * one_m
    # equatorial support: X'(y) = -w / sqrt(1-w^2)
    yw = TS.const(0, M)
    for _ in range(N + 3):
        yw = (-tan_s - dXfun(yw)) * (1 / (2 * a[0]))
    Ht = Xfun(yw) * one_m + yw * X
    # polar radial: rho sqrt(1-v^2) = Y(rho v)
    rho = TS.const(Z, M)
    for _ in range(N + 2):
        rho = Yfun(rho * X) * one_m_inv
    gt = rho.pow(2 * k + 1) * one_m_inv
    # constants
    x_ = sp.symbols('x_')
    Nk = sp.integrate((1 - x_ ** 2) ** (k - 1), (x_, 0, 1))
    Cp = Nk * Z * R ** (2 * k + 1)
    Bj = [sp.integrate(x_ ** (2 * j) * (1 - x_ ** 2) ** (k - 1), (x_, 0, 1)) for j in range(N + 2)]
    cj = [sp.integrate(x_ ** (2 * j + 1) * (x_ ** 2 - 1) ** (k - 1), (x_, 0, 1)) for j in range(N + 2)]
    # (i)
    Phi = TS([(g.coeff(m) * Bj[m // 2] if m % 2 == 0 else 0) for m in range(M + 1)], M)
    eq_i = Phi * H - Cp
    # (ii)
    lhs = TS.const(0, M)
    for i in range(k):
        lhs = lhs + binom_series_1mx2(k - 1 - i, M) * (sp.binomial(k - 1, i) * (-1) ** i * mus[i])
    tail = [sp.Integer(0)] * (M + 1)
    for j in range(N + 2):
        if 2 * j + 2 * k <= M:
            tail[2 * j + 2 * k] = gt.coeff(2 * j) * cj[j]
    lhs = lhs - TS(tail, M)
    rhs = binom_series_1mx2(sp.Rational(2 * k - 1, 2), M) * Ht.inv() * Cp
    eq_ii = lhs - rhs
    return eq_i, eq_ii, dict(g=g, H=H, Ht=Ht, gt=gt, Cp=Cp)


def ellipse_coeffs(R, Z, N):
    a = [R * sp.binomial(sp.Rational(1, 2), j) * (-1) ** j / Z ** (2 * j) for j in range(1, N + 1)]
    b = [Z * sp.binomial(sp.Rational(1, 2), j) * (-1) ** j / R ** (2 * j) for j in range(1, N + 1)]
    return a, b


def run(k, N, R, Z):
    print(f"=== n = {2*k+2} (k = {k}), R = {R}, Z = {Z}, jet order N = {N} (coefficients up to y^{2*N}) ===", flush=True)
    free = list(sp.symbols(f'p1:{k}'))  # free parameters a_1..a_{k-1}
    A = sp.symbols(f'A1:{N+1}')
    B = sp.symbols(f'B1:{N+1}')
    MU = sp.symbols(f'MU0:{k}')
    sol = {}
    for j in range(k - 1):
        sol[A[j]] = free[j]
    ell_a, ell_b = ellipse_coeffs(R, Z, N)
    moments_rel = []
    # stage-by-stage
    for m in range(0, N + 1):
        a = [sol.get(A[j], A[j]) for j in range(min(m, N))] if m >= 1 else [A[0]]
        b = [sol.get(B[j], B[j]) for j in range(min(m, N))] if m >= 1 else [B[0]]
        if m == 0:
            a, b = [sp.Integer(-1)], [sp.Integer(-1)]  # placeholders; order-0 equations do not see them
        mus = [sol.get(MU[i], MU[i]) for i in range(k)]
        Nloc = max(m, 1)
        eq_i, eq_ii, _ = build(k, Nloc, R, Z, a + [0] * 0, b, mus)
        Ei = sp.simplify(eq_i.coeff(2 * m)) if m >= 1 else None
        Eii = sp.simplify(eq_ii.coeff(2 * m))
        info = []
        if m <= k - 1:
            # (ii)_m: linear relation among moments
            moments_rel.append(Eii)
            if m == k - 1:
                s_mu = sp.solve(moments_rel, [MU[i] for i in range(k)], dict=True)
                assert len(s_mu) == 1, s_mu
                for key, val in s_mu[0].items():
                    sol[key] = sp.simplify(val)
                info.append("moments fixed: " + ", ".join(f"{key}={sp.factor(sol[key])}" for key in MU))
            if m >= 1:
                Ei_s = sp.simplify(Ei.subs(sol))
                assert A[m - 1] not in Ei_s.free_symbols or A[m - 1] in free
                if m == 1:
                    sb = sp.solve(Ei_s, B[0], dict=True)
                    assert len(sb) == 1, sb
                    sol[B[0]] = sp.simplify(sb[0][B[0]])
                    info.append(f"(i)_1 -> b_1 = {sp.factor(sol[B[0]])}")
                else:
                    piv = sp.simplify(sp.diff(Ei_s, B[m - 1]))
                    assert sp.diff(Ei_s, B[m - 1], 2) == 0
                    sol[B[m - 1]] = sp.simplify(sp.solve(Ei_s, B[m - 1])[0])
                    info.append(f"(i)_{m} pivot d/db_{m} = {sp.factor(piv)}")
        else:
            Eii_s = sp.simplify(Eii.subs(sol))
            syms = Eii_s.free_symbols
            assert B[m - 1] not in syms, "(ii)_m must not contain b_m"
            assert A[m - 1] in syms, "(ii)_m must contain a_m"
            assert sp.diff(Eii_s, A[m - 1], 2) == 0
            piv_ii = sp.simplify(sp.diff(Eii_s, A[m - 1]))
            sol[A[m - 1]] = sp.simplify(sp.solve(Eii_s, A[m - 1])[0])
            Ei_s = sp.simplify(Ei.subs(sol))
            assert sp.diff(Ei_s, B[m - 1], 2) == 0
            piv_i = sp.simplify(sp.diff(Ei_s, B[m - 1]))
            sol[B[m - 1]] = sp.simplify(sp.solve(Ei_s, B[m - 1])[0])
            info.append(f"(ii)_{m} pivot d/da_{m} = {sp.factor(piv_ii)};  (i)_{m} pivot d/db_{m} = {sp.factor(piv_i)}")
        print(f" order {m}: " + " | ".join(info), flush=True)
    # final consistency: recompute everything with the solution and check all equations up to order N
    a = [sol[A[j]] for j in range(N)]
    b = [sol[B[j]] for j in range(N)]
    mus = [sol[MU[i]] for i in range(k)]
    eq_i, eq_ii, data = build(k, N, R, Z, a, b, mus)
    bad = [m for m in range(1, N + 1) if sp.simplify(eq_i.coeff(2 * m)) != 0] + \
          [m for m in range(0, N + 1) if sp.simplify(eq_ii.coeff(2 * m)) != 0]
    print(f" all equations (i)_1..(i)_{N}, (ii)_0..(ii)_{N} hold identically in the free parameters: {not bad}", flush=True)
    # ellipse
    ell_sub = {free[j]: ell_a[j] for j in range(k - 1)}
    ok_a = all(sp.simplify(a[j].subs(ell_sub) - ell_a[j]) == 0 for j in range(N))
    ok_b = all(sp.simplify(b[j].subs(ell_sub) - ell_b[j]) == 0 for j in range(N))
    print(f" free parameters = ellipse values {[ell_a[j] for j in range(k-1)]} reproduce E_(R,Z): a: {ok_a}, b: {ok_b}",
          flush=True)
    # print the solution in terms of the free parameters (first few)
    for j in range(min(N, 4)):
        print(f"   a_{j+1} = {sp.factor(a[j])}", flush=True)
    for j in range(min(N, 4)):
        print(f"   b_{j+1} = {sp.factor(b[j])}", flush=True)
    return sol, free, a, b, mus


if __name__ == '__main__':
    k = int(sys.argv[1])
    N = int(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == 'sym':
        R, Z = sp.symbols('R Z', positive=True)
    else:
        R = sp.Rational(sys.argv[3]) if len(sys.argv) > 3 else sp.Integer(2)
        Z = sp.Rational(sys.argv[4]) if len(sys.argv) > 4 else sp.Integer(3)
    sol, free, a, b, mus = run(k, N, R, Z)
    if k == 2:
        # consistency with R2(a): r_e = (n-4) R (mu'/mu - 1) with mu = int g (1-z^2) = mu_0 - mu_2, mu' = mu_0
        p1 = free[0]
        re_jet = -1 / (2 * p1)
        re_formula = 2 * R * (mus[0] / (mus[0] - mus[1]) - 1)
        print(f" R2(a) check (n=6): r_e from the jet minus (n-4)R(mu'/mu-1) = {sp.simplify(re_jet - re_formula)}")
        # R2(b): r_e r_p = R Z
        rp = -1 / (2 * b[0])
        print(f" R2(b) check: r_e r_p - R Z = {sp.simplify(re_jet * rp - R * Z)}")
