"""Exact symbolic checks (sympy) of every algebraic identity used in the paper.

The chain is u_k' = u_{k-1}^2 - u_k u_{k+1} for k >= 0, with the convention u_{-1}^2 = f.  All identities below are
polynomial identities in finitely many variables u_{-1}, u_0, ..., u_{N+1} (u_{N+1} is left FREE, so a truncated sum
is checked together with its exact remainder).  Each line prints a residual that must be 0.

Run:  python3 identities_sympy.py > identities_sympy_output.txt
"""
import sympy as sp

NMAX = 7
u = sp.symbols('u_m1 u0:%d' % (NMAX + 2), real=True)       # u[0] = u_{-1}, u[k+1] = u_k
U = lambda k: u[k + 1]                                      # U(-1) = u_{-1}
c, f, g = sp.symbols('c f g', positive=True)


def du(k, Uf=U, top=None):
    """time derivative of u_k for k >= 0 (u_{-1}^2 plays the role of f)."""
    return Uf(k - 1) ** 2 - Uf(k) * Uf(k + 1)


def report(name, expr):
    r = sp.expand(expr)
    print("%-78s residual = %s" % (name, r))
    assert r == 0


print("== window identities (W1), (W2); windows [i,j] inside 0..6, i = 0 uses u_{-1}^2 = f ==")
for i in range(0, 4):
    for j in range(i, i + 4):
        lhs1 = sum(2 * U(k) * du(k) for k in range(i, j + 1))
        rhs1 = 2 * U(i - 1) ** 2 * U(i) - 2 * U(j) ** 2 * U(j + 1)
        lhs2 = sum(du(k) for k in range(i, j + 1))
        rhs2 = (U(i - 1) ** 2 + sp.Rational(1, 2) * U(i) ** 2 - sp.Rational(1, 2) * U(j) ** 2 - U(j) * U(j + 1)
                + sp.Rational(1, 2) * sum((U(k) - U(k + 1)) ** 2 for k in range(i, j)))
        report("(W1) [%d,%d]" % (i, j), lhs1 - rhs1)
        report("(W2) [%d,%d]" % (i, j), lhs2 - rhs2)

print("== production identity for Psi_{i,j} = sum phi(u_k) - u_{j+1}/2, phi(p) = p^2 - p ==")
phi = lambda p: p ** 2 - p
for i in range(0, 3):
    for j in range(i, i + 4):
        lhs = sum((2 * U(k) - 1) * du(k) for k in range(i, j + 1)) - sp.Rational(1, 2) * du(j + 1)
        x, A, B, z, w = U(i - 1), U(i), U(j), U(j + 1), U(j + 2)
        L = x ** 2 * (2 * A - 1) - sp.Rational(1, 2) * A ** 2
        R = z * (B - 2 * B ** 2 + sp.Rational(1, 2) * w)
        rhs = L + R - sp.Rational(1, 2) * sum((U(k) - U(k + 1)) ** 2 for k in range(i, j))
        report("production identity [%d,%d]" % (i, j), lhs - rhs)
Psi = lambda i, j: sum(phi(U(k)) for k in range(i, j + 1)) - sp.Rational(1, 2) * U(j + 1)
i, j = 2, 4
x, A, B, z, w, v3 = U(i - 1), U(i), U(j), U(j + 1), U(j + 2), U(j + 3)
report("Psi_{i-1,j} - Psi_{i,j} = phi(x)", Psi(i - 1, j) - Psi(i, j) - phi(x))
report("Psi_{i,j-1} - Psi_{i,j} = -B^2 + B/2 + z/2", Psi(i, j - 1) - Psi(i, j) - (-B ** 2 + B / 2 + z / 2))
report("Psi_{i,j+1} - Psi_{i,j} = z^2 - z/2 - w/2", Psi(i, j + 1) - Psi(i, j) - (z ** 2 - z / 2 - w / 2))
report("Psi_{i,j+2} - Psi_{i,j} = z^2 - z/2 + w^2 - w - u_{j+3}/2",
       Psi(i, j + 2) - Psi(i, j) - (z ** 2 - z / 2 + w ** 2 - w - v3 / 2))

print("== weighted relative entropy (C1) ==")
a = lambda k: U(k) - c
Phi = lambda k: 2 * U(k) ** 2 * U(k + 1) - c * U(k) ** 2 - 2 * c * U(k) * U(k + 1)
Phit = lambda k: Phi(k) + c ** 3
for k in range(0, 3):
    report("(1.3) d/dt (u_%d - c)^2 = Phi_{k-1} - Phi_k - c (u_{k-1}-u_k)^2" % k,
           2 * a(k) * du(k) - (Phi(k - 1) - Phi(k) - c * (U(k - 1) - U(k)) ** 2))
report("(1.4) Phi_k + c^3 = a_k (c a_k + 2 c a_{k+1} + 2 a_k a_{k+1})", Phit(0) - a(0) * (c * a(0) + 2 * c * a(1) + 2 * a(0) * a(1)))
report("(1.5) Phi_{-1} + c^3 - c(u_{-1}-u_0)^2 = 2 a_0 (u_{-1}^2 - c^2) - c a_0^2",
       Phit(-1) - c * (U(-1) - U(0)) ** 2 - (2 * a(0) * (U(-1) ** 2 - c ** 2) - c * a(0) ** 2))
th, X, Y = sp.symbols('theta x y', real=True)
q = lambda t, x_, y_: c * (2 * t - 1) * (x_ - y_) ** 2 + c * (1 - t) * (y_ - c) ** 2 + 2 * (1 - t) * y_ * (x_ - c) ** 2
report("q_theta = (1-theta) Phit + c theta (x-y)^2  (x = u_k, y = u_{k+1})",
       q(th, X, Y) - ((1 - th) * (X - c) * (c * (X - c) + 2 * c * (Y - c) + 2 * (X - c) * (Y - c)) + c * th * (X - Y) ** 2))
N = 6
chi = sp.symbols('chi0:%d' % (N + 1), positive=True)
lhs = sum(chi[k] * 2 * a(k) * du(k) for k in range(0, N + 1))
rhs = (chi[0] * (2 * a(0) * (U(-1) ** 2 - c ** 2) - c * a(0) ** 2)
       - sum(chi[k] * q(chi[k + 1] / chi[k], U(k), U(k + 1)) for k in range(0, N))
       - chi[N] * Phit(N))
report("exact partial-sum identity, N = 6, arbitrary weights, free u_{N+1}", sp.together(lhs - rhs))
lhs = sum(sp.Rational(1, 2 ** k) * 2 * a(k) * du(k) for k in range(0, N + 1))
rhs = (2 * a(0) * (U(-1) ** 2 - c ** 2) - sum(sp.Rational(1, 2 ** k) * (c + U(k + 1)) * a(k) ** 2 for k in range(0, N))
       - sp.Rational(1, 2 ** N) * (c * a(N) ** 2 + Phit(N)))
report("weight 2^{-k}: partial-sum form of (2.1), remainder -2^{-N}(c a_N^2 + Phit_N)", lhs - rhs)
report("  equivalently, summing (c+u_{k+1})a_k^2 up to k = N: remainder -2^{-N} a_N a_{N+1} (u_N + c)",
       (c + U(N + 1)) * a(N) ** 2 - (c * a(N) ** 2 + Phit(N)) - (-a(N) * a(N + 1) * (U(N) + c)))
# closures
uN, cN = U(N), chi[N]
report("copy closure u_{N+1} := u_N:  -chi_N Phit_N = -chi_N (c + 2u_N)(u_N - c)^2",
       (-cN * Phit(N)).subs(U(N + 1), uN) - (-cN * (c + 2 * uN) * (uN - c) ** 2))
report("zero closure u_{N+1} := 0:   -chi_N Phit_N = +c chi_N (u_N^2 - c^2)",
       (-cN * Phit(N)).subs(U(N + 1), 0) - (c * cN * (uN ** 2 - c ** 2)))

print("== two-solution identities (C4) ==")
vv = sp.symbols('v0:%d' % (NMAX + 2), real=True)
V = lambda k: vv[k]
e = lambda k: U(k) - V(k)
s = lambda k: (U(k) + V(k)) / 2
duf = lambda k: (f if k == 0 else U(k - 1) ** 2) - U(k) * U(k + 1)
dvf = lambda k: (g if k == 0 else V(k - 1) ** 2) - V(k) * V(k + 1)
for k in range(0, 3):
    lin = ((f - g) if k == 0 else 2 * s(k - 1) * e(k - 1)) - s(k) * e(k + 1) - s(k + 1) * e(k)
    report("e_%d' = 2 s_{k-1} e_{k-1} - s_k e_{k+1} - s_{k+1} e_k  (2 s_{-1} e_{-1} := f - g)" % k, duf(k) - dvf(k) - lin)
lhs = sum(chi[k] * e(k) * (duf(k) - dvf(k)) for k in range(0, N + 1))
rhs = (chi[0] * (f - g) * e(0)
       + sum(chi[k] * ((2 * chi[k + 1] / chi[k] - 1) * s(k) * e(k) * e(k + 1) - s(k + 1) * e(k) ** 2) for k in range(0, N))
       - chi[N] * s(N + 1) * e(N) ** 2 - chi[N] * s(N) * e(N) * e(N + 1))
report("C4(a) partial sums, N = 6: remainder -chi_N (s_{N+1} e_N^2 + s_N e_N e_{N+1})", sp.together(lhs - rhs))
lhs = sum(sp.Rational(1, 2 ** k) * 2 * e(k) * (duf(k) - dvf(k)) for k in range(0, N + 1))
rhs = (2 * (f - g) * e(0) - sum(sp.Rational(1, 2 ** k) * (U(k + 1) + V(k + 1)) * e(k) ** 2 for k in range(0, N + 1))
       - sp.Rational(1, 2 ** N) * 2 * s(N) * e(N) * e(N + 1))
report("C4(b) partial sums, weight 2^{-k}, remainder -2^{1-N} s_N e_N e_{N+1}", lhs - rhs)
rem_copy = (-chi[N] * s(N + 1) * e(N) ** 2 - chi[N] * s(N) * e(N) * e(N + 1)).subs({U(N + 1): U(N), V(N + 1): V(N)})
report("copy closure: last-site terms = -chi_N (u_N + v_N) e_N^2", rem_copy - (-chi[N] * (U(N) + V(N)) * e(N) ** 2))
ww = sp.symbols('w0:%d' % (NMAX + 2), real=True)
W_ = lambda k: ww[k]
dw = lambda k: (0 if k == 0 else 2 * U(k - 1) * W_(k - 1)) - U(k) * W_(k + 1) - U(k + 1) * W_(k)
lhs = sum(sp.Rational(1, 2 ** k) * 2 * W_(k) * dw(k) for k in range(0, N + 1))
rhs = -2 * sum(sp.Rational(1, 2 ** k) * U(k + 1) * W_(k) ** 2 for k in range(0, N + 1)) - sp.Rational(2, 2 ** N) * U(N) * W_(N) * W_(N + 1)
report("C4(d) w = u' (constant f): partial sums, remainder -2^{1-N} u_N w_N w_{N+1}", lhs - rhs)

print("== constants in C2(b) and C2(d) ==")
k_ = sp.symbols('k', positive=True)
thk = k_ / (k_ + 1)
cc = 1 / sp.sqrt(2)
F = sp.Rational(1, 2)
kap = cc * (1 - thk) / thk
Wstar = F ** 2 / (kap * (cc - kap))
report("theta = k/(k+1), c = 2^{-1/2}, F = 1/2:  W* = k^2 / (2(k-1))", sp.simplify(Wstar - k_ ** 2 / (2 * (k_ - 1))))
report("(k+5)(k-1) - (k+1)^2 = 2k - 6", sp.expand((k_ + 5) * (k_ - 1) - (k_ + 1) ** 2 - (2 * k_ - 6)))
report("W*(theta) = theta^2 F^2 / (c^2 (1-theta)(2 theta - 1))",
       sp.simplify(F ** 2 / ((cc * (1 - th) / th) * (cc - cc * (1 - th) / th)) - th ** 2 * F ** 2 / (cc ** 2 * (1 - th) * (2 * th - 1))))

print("== C6 (Proposition 6.6): the {0,1} data of the proof, all four sign patterns (eps_0, eps_1) ==")


def rhs0(v, k):
    """u_k'(0) for data v = (v_0, v_1, ...) and forcing f (v_{-1}^2 = f)."""
    return (f if k == 0 else v[k - 1] ** 2) - v[k] * v[k + 1]


for e0 in [1, -1]:
    for e1 in [1, -1]:
        if e1 == e0:
            v, vt, site, eps = [1, 0 if e1 == 1 else 1, 0, 0, 0], [1, 1 if e1 == 1 else 0, 0, 0, 0], 0, e0
        else:
            v, vt, site, eps = [0 if e0 == 1 else 1, 0, 0, 0, 0], [1 if e0 == 1 else 0, 0, 0, 0, 0], 1, e1
        assert all(s * (b - a) >= 0 for s, a, b in zip([e0, e1, 1, 1], v, vt))   # u(0) <= u~(0) in the order
        assert vt[site] == v[site]                                                # h(0) = 0
        report("eps = (%2d,%2d): h = eps_%d (u~_%d - u_%d), h'(0) + 1 (f symbolic)" % (e0, e1, site, site, site),
               eps * (rhs0(vt, site) - rhs0(v, site)) + 1)

print("== C6, alternative check (not used in the paper): one-coordinate perturbation of constant data 1/2 ==")
dl, ep = sp.symbols('delta epsilon', real=True)
half = sp.Rational(1, 2)
for jj in [1, 2]:
    base = [half] * 6
    pert = list(base)
    pert[jj] = half + ep * dl
    Ub = lambda k: (sp.sqrt(f) if k < 0 else base[k])
    Up = lambda k: (sp.sqrt(f) if k < 0 else pert[k])
    d_up = lambda k: Up(k - 1) ** 2 - Up(k) * Up(k + 1)
    d_ub = lambda k: Ub(k - 1) ** 2 - Ub(k) * Ub(k + 1)
    print("   j = %d:  e_{j+1}'(0) = %s ,  e_{j-1}'(0) = %s ,  e_{j+2}'(0) = %s" %
          (jj, sp.factor(d_up(jj + 1) - d_ub(jj + 1)), sp.factor(d_up(jj - 1) - d_ub(jj - 1)), sp.factor(d_up(jj + 2) - d_ub(jj + 2))))
print("all residuals are 0")
