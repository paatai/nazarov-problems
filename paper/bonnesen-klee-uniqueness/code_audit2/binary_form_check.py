"""Paper audit 2 (N109, version 1): independent checks of the binary-form route to Theorem A.

(1) Prop. 3.4(e) normalization, exactly (sympy): iota(w^m), iota(w*^m), iota(x3^m), iota(Z_m) = C(2m,m)(st)^m.
(2) Prop. 3.4(d) reality condition, exactly, for random real harmonic Phi.
(3) Theorem A in binary-form language, numerically and end to end:
      iota(Phi_{pi_{k+l} B(a,b)}) = beta_{k,l} iota(Phi_{a_k}) iota(Phi_{b_l})
    for random real odd a, b with several degrees.  B(a,b)(u) is computed by the trapezoid rule on C_u (exact for the
    trigonometric degrees involved) from the definition of B; a homogeneous p of degree k+l with p = B(a,b) on S^2 is
    fitted by least squares (unique modulo q P_{k+l-2}, which iota kills); iota(p) is then compared coefficientwise.
    Harmonic polynomials are Re/Im of (z.x)^k with null z = n(s0,t0), s0,t0 Gaussian integers (integer coefficients).
(4) Remark 3.2: Cov(X^{2a},X^{2b}) = bracket/4^{a+b} with E X^{2n} computed by exact integration (sympy), a,b <= 6,
    and positivity of the bracket for 1 <= a,b <= 80 (exact integers).
Run: python3 binary_form_check.py
"""
import itertools
import numpy as np
import sympy as sp
from math import comb
from fractions import Fraction

x1, x2, x3 = sp.symbols('x1 x2 x3', real=True)
s, t = sp.symbols('s t')
X = (x1, x2, x3)
N_ST = (s**2 - t**2, sp.I * (s**2 + t**2), 2 * s * t)


def iota(Phi):
    return sp.expand(Phi.subs({x1: N_ST[0], x2: N_ST[1], x3: N_ST[2]}, simultaneous=True))


def check_normalization(mmax=6):
    w, ws = x1 + sp.I * x2, x1 - sp.I * x2
    ok = True
    for m in range(0, mmax + 1):
        ok &= sp.simplify(iota(w**m) - (-2)**m * t**(2 * m)) == 0
        ok &= sp.simplify(iota(ws**m) - 2**m * s**(2 * m)) == 0
        ok &= sp.simplify(iota(x3**m) - 2**m * (s * t)**m) == 0
        r = sp.sqrt(x1**2 + x2**2 + x3**2)
        Zm = sp.expand(sp.simplify(r**m * sp.legendre(m, x3 / r)))
        Zm = sp.expand(Zm)
        assert sp.Poly(Zm, *X).is_homogeneous
        lap = sum(sp.diff(Zm, v, 2) for v in X)
        ok &= sp.simplify(lap) == 0
        ok &= sp.simplify(iota(Zm) - comb(2 * m, m) * (s * t)**m) == 0
    print(f"(1) Prop 3.4(e) normalization, m = 0..{mmax}: {'OK' if ok else 'FAILED'}")


rng = np.random.default_rng(20261209)


def gauss_int():
    return int(rng.integers(-3, 4)) + sp.I * int(rng.integers(-3, 4))


def random_real_harmonic(k, nterms=3):
    Phi = 0
    for _ in range(nterms):
        s0, t0 = gauss_int(), gauss_int()
        z = [sp.expand(c.subs({s: s0, t: t0})) for c in N_ST]
        lin = sum(zi * xi for zi, xi in zip(z, X))
        P = sp.expand(lin**k)
        Phi += int(rng.integers(-3, 4)) * sp.re(P) + int(rng.integers(-3, 4)) * sp.im(P)
    Phi = sp.expand(Phi)
    if Phi == 0:
        return random_real_harmonic(k, nterms)
    assert sp.expand(sum(sp.diff(Phi, v, 2) for v in X)) == 0
    return Phi


def check_reality(trials=4):
    ok = True
    sb, tb = sp.symbols('sb tb')
    for m in range(1, 6):
        for _ in range(trials):
            Phi = random_real_harmonic(m)
            F = iota(Phi)
            lhs = sp.expand(F.subs({s: -sp.conjugate(t), t: sp.conjugate(s)}, simultaneous=True))
            rhs = sp.expand((-1)**m * sp.conjugate(F))
            ok &= sp.simplify(lhs - rhs) == 0
    print(f"(2) Prop 3.4(d) reality condition for random real harmonic Phi, m = 1..5: {'OK' if ok else 'FAILED'}")


def P0(n):
    return 0.0 if n % 2 else (-1)**(n // 2) * comb(n, n // 2) / 4.0**(n // 2)


def beta(k, l):
    return 2 * np.pi * k * l * (P0(k + l - 2) - P0(k - 1) * P0(l - 1))


def monomials(n):
    return [e for e in itertools.product(range(n + 1), repeat=3) if sum(e) == n]


def B_numeric(gradA, gradB, U, nth):
    """B(a,b)(u) from the definition, trapezoid rule on C_u (nth points)."""
    out = np.empty(len(U))
    al = 2 * np.pi * np.arange(nth) / nth
    for i, u in enumerate(U):
        a0 = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
        e1 = a0 - u * (a0 @ u); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
        TH = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2
        da = gradA(TH) @ u
        db = gradB(TH) @ u
        out[i] = 2 * np.pi * np.mean((da - da.mean()) * (db - db.mean()))
    return out


def lambdify_grad(Phi):
    g = [sp.lambdify(X, sp.diff(Phi, v), 'numpy') for v in X]
    def f(P):
        cols = []
        for gi in g:
            val = gi(P[:, 0], P[:, 1], P[:, 2])
            cols.append(np.broadcast_to(np.asarray(val, dtype=float), (len(P),)))
        return np.stack(cols, 1)
    return f


def check_theorem_A(cases):
    worst = 0.0
    for da, db in cases:
        A = {k: random_real_harmonic(k) for k in da}
        Bf = {l: random_real_harmonic(l) for l in db}
        PhiA = sp.expand(sum(A.values())); PhiB = sp.expand(sum(Bf.values()))
        k, l = max(da), max(db); n = k + l
        U = rng.normal(size=(6 * len(monomials(n)), 3)); U /= np.linalg.norm(U, axis=1, keepdims=True)
        vals = B_numeric(lambdify_grad(PhiA), lambdify_grad(PhiB), U, nth=2 * n + 4)
        mons = monomials(n)
        M = np.stack([np.prod(U**np.array(e), 1) for e in mons], 1)
        coef, *_ = np.linalg.lstsq(M, vals, rcond=1e-12)
        fit_res = np.max(np.abs(M @ coef - vals)) / np.max(np.abs(vals))
        p = sum(float(c) * x1**e[0] * x2**e[1] * x3**e[2] for c, e in zip(coef, mons))
        lhs = sp.Poly(iota(p), s, t)
        rhs = sp.Poly(sp.expand(beta(k, l) * iota(A[k]) * iota(Bf[l])), s, t)
        diff = (lhs - rhs).coeffs()
        cl = np.array([complex(c) for c in lhs.coeffs()]); cr = np.array([complex(c) for c in rhs.coeffs()])
        err = max(abs(complex(c)) for c in diff) / max(np.max(np.abs(cr)), 1e-300)
        worst = max(worst, err)
        print(f"   a degrees {da}, b degrees {db}: beta_({k},{l}) = {beta(k,l):+.6f}; fit residual {fit_res:.1e}; "
              f"max|iota(p) - beta iota(Phi_ak) iota(Phi_bl)| / max|rhs| = {err:.1e}; rhs non-zero: {np.max(np.abs(cr)) > 0}")
    print(f"(3) Theorem A, binary-form identity: worst relative error {worst:.1e}")


def check_remark_3_2():
    a_, = sp.symbols('alpha', real=True),
    ok = True
    EX = {}
    for nn in range(0, 13):
        EX[nn] = sp.integrate(sp.cos(a_)**(2 * nn), (a_, 0, 2 * sp.pi)) / (2 * sp.pi)
        ok &= sp.simplify(EX[nn] - sp.Rational(comb(2 * nn, nn), 4**nn)) == 0
    for a in range(1, 7):
        for b in range(1, 7):
            cov = EX[a + b] - EX[a] * EX[b]
            br = sp.Rational(comb(2 * a + 2 * b, a + b) - comb(2 * a, a) * comb(2 * b, b), 4**(a + b))
            ok &= sp.simplify(cov - br) == 0 and cov > 0
    pos = all(comb(2 * a + 2 * b, a + b) > comb(2 * a, a) * comb(2 * b, b) for a in range(1, 81) for b in range(1, 81))
    print(f"(4) Remark 3.2: E X^(2n) = C(2n,n)/4^n (n <= 12, exact integration) and Cov = bracket/4^(a+b) > 0 "
          f"(a,b <= 6): {'OK' if ok else 'FAILED'}; bracket > 0 for 1 <= a,b <= 80: {pos}")


if __name__ == "__main__":
    check_normalization()
    check_reality()
    check_theorem_A([((3,), (3,)), ((3, 5), (3,)), ((1, 3, 5), (3, 5, 7)), ((5, 7), (1, 5)), ((3, 7), (3, 5, 9))])
    check_remark_3_2()
