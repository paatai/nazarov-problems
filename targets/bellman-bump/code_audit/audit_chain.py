"""Hostile audit of Theorem A (constructor_A.md section 2), written independently of code_A/.

Checks, in exact rational arithmetic unless stated otherwise:
 1. membership of every point used (D_j, R_j, H, Dbar_j, Y_j) in the closed domain, and whether it is interior;
 2. the segments [R_j, D_{j+1}]: product uv(t) and L(t)^2 - P^2 uv(t) as exact polynomials in t (sympy),
    their maxima on [0,1];
 3. the midpoint relations Dbar_j = (D_{j+1}+R_j)/2 (j = mk), D_j = (D_{j+1}+R_j)/2 (m does not divide j);
 4. the minimal value of B(D_0) allowed by exactly the inequalities used in the proof (forward recursion, exact),
    and the same minimum computed by an LP solver (floating point) from the raw constraint list;
 5. the interior ("theta-perturbed") variant of the chain proposed in audit_hostile.md, Fix A1: all compared points
    in the open domain, A-legs stop at theta < 1, last charge a_M = 1 - 2^-m.
"""
from fractions import Fraction as Fr
import itertools
import sympy as sp

try:
    from scipy.optimize import linprog
    HAVE_SCIPY = True
except Exception:  # pragma: no cover
    HAVE_SCIPY = False


def in_domain(x, delta, P):
    u, v, L, A = x
    closed = (0 <= A <= 1 and u >= 0 and v >= 0 and L >= 0 and u * v <= delta and L * L <= P * P * u * v)
    interior = (0 < A < 1 and u > 0 and v > 0 and L > 0 and u * v < delta and L * L < P * P * u * v)
    return closed, interior


def jstar(j, m):
    return m * (-(-j // m))  # least multiple of m that is >= j


def chain_points(m, n, s, theta=Fr(1), last_full=True):
    """theta = 1, last_full = True: the constructor's chain. theta < 1, last_full = False: Fix A1."""
    M = m * n
    D = {j: (Fr(2) ** j, s / Fr(2) ** j, s * Fr(2) ** (j - jstar(j, m)), theta * Fr(2) ** (j - jstar(j, m)))
         for j in range(M + 1)}
    R = {j: (Fr(0), Fr(3, 2) * s / Fr(2) ** j, Fr(0), Fr(0)) for j in range(M)}
    H = (Fr(2) ** M, s / Fr(2) ** M, Fr(0), Fr(0))
    a = {}
    for k in range(n + 1):
        a[m * k] = Fr(1) if (k == n and last_full) else 1 - Fr(1, 2 ** m)
    Dbar, Y = {}, {}
    for j, aj in a.items():
        u, v, L, A = D[j]
        Dbar[j] = (u, v, L - aj * s, A - aj * theta)
        Y[j] = (u, v, L, A - aj * theta)          # end of the L-leg = start of the A-leg
    return M, D, R, H, a, Dbar, Y


def check_chain(m, n, s, P, delta, c, d1, theta=Fr(1), last_full=True, verbose=True):
    M, D, R, H, a, Dbar, Y = chain_points(m, n, s, theta, last_full)
    rep = {'closed_ok': True, 'boundary_points_compared': []}
    # 1. membership
    named = [('D', j, D[j]) for j in D] + [('R', j, R[j]) for j in R] + [('Dbar', j, Dbar[j]) for j in Dbar] \
        + [('Y', j, Y[j]) for j in Y]
    if last_full:
        named.append(('H', M, H))
    for nm, j, x in named:
        cl, it = in_domain(x, delta, P)
        rep['closed_ok'] &= cl
        if not it and nm != 'R':
            rep['boundary_points_compared'].append((nm, j))
    # charged points must satisfy L = uv (gain region, threshold K = 1)
    rep['charged_on_L_eq_uv'] = all(D[j][2] == D[j][0] * D[j][1] for j in a)
    # 3. midpoint relations
    mid_ok = True
    for j in range(M):
        mid = tuple((p + q) / 2 for p, q in zip(D[j + 1], R[j]))
        target = Dbar[j] if j in a else D[j]
        mid_ok &= (mid == target)
    if last_full:
        mid_ok &= (Dbar[M] == H)
    rep['midpoints_ok'] = mid_ok
    # legs: (d) on L in [L(Dbar), L(Y)] at fixed (u,v,A); (c) on A in [A(Y), A(D)] at (u,v,L) with L = uv
    legs_ok = True
    for j in a:
        legs_ok &= (Dbar[j][3] == Y[j][3] and Dbar[j][2] <= Y[j][2])
        legs_ok &= (Y[j][2] == D[j][2] and Y[j][3] <= D[j][3] and D[j][2] == D[j][0] * D[j][1])
        if not last_full or theta < 1:
            # interior check of the whole legs: endpoints interior and the legs are axis-parallel inside
            # the open slab, so interior endpoints suffice (the open domain is convex in L and in A)
            legs_ok &= in_domain(Dbar[j], delta, P)[1] and in_domain(Y[j], delta, P)[1] and in_domain(D[j], delta, P)[1]
    rep['legs_ok'] = legs_ok
    # 2. segments [R_j, D_{j+1}] symbolically
    t = sp.symbols('t')
    worst_prod, seg_ok, rel_int_ok = Fr(0), True, True
    for j in range(M):
        p, q = R[j], D[j + 1]
        u = sp.Rational(p[0]) + t * sp.Rational(q[0] - p[0])
        v = sp.Rational(p[1]) + t * sp.Rational(q[1] - p[1])
        L = sp.Rational(p[2]) + t * sp.Rational(q[2] - p[2])
        A = sp.Rational(p[3]) + t * sp.Rational(q[3] - p[3])
        prod = sp.expand(u * v)
        assert sp.simplify(prod - t * sp.Rational(s) * (3 - 2 * t)) == 0
        # max of prod on [0,1]
        crit = [sp.Rational(0), sp.Rational(1)] + [r for r in sp.solve(sp.diff(prod, t), t) if 0 <= r <= 1]
        mx = max(prod.subs(t, r) for r in crit)
        worst_prod = max(worst_prod, Fr(int(sp.numer(mx / sp.Rational(s))), int(sp.denom(mx / sp.Rational(s)))))
        seg_ok &= bool(mx <= sp.Rational(delta))
        # g(t) = P^2 uv - L^2 must be >= 0 on [0,1] and > 0 on (0,1]
        g = sp.expand(sp.Rational(P) ** 2 * prod - L ** 2)   # = t*(...) ; check g/t > 0 on [0,1]
        h = sp.cancel(g / t)
        hcrit = [sp.Rational(0), sp.Rational(1)] + [r for r in sp.solve(sp.diff(h, t), t) if r.is_real and 0 <= r <= 1]
        seg_ok &= bool(min(h.subs(t, r) for r in hcrit) > 0)
        # relative interior: A(t) in (0,1) for t in (0,1)
        rel_int_ok &= bool(A.subs(t, 1) <= 1 and A.subs(t, 0) >= 0)
    rep['segments_ok'] = seg_ok
    rep['max_prod_over_s'] = worst_prod
    # 4. minimal B(D_0) from the inequalities, forward recursion (exact): b(R)=0, b(H)=0, b(Dbar_M)=0 if not last_full
    gains = {}
    for j, aj in a.items():
        u, v, Ltop, Atop = D[j]
        Lbot = Dbar[j][2]
        dpen = -d1 * (Ltop ** 2 - Lbot ** 2) / (2 * v)
        cgain = c * u * Ltop * (D[j][3] - Y[j][3])
        gains[j] = dpen + cgain
    b = {M: gains[M] + Fr(0)}  # b(Dbar_M) >= 0 (it is H when last_full)
    for j in range(M - 1, -1, -1):
        half = b[j + 1] / 2      # concavity on [R_j, D_{j+1}] and b(R_j) >= 0
        b[j] = half + gains[j] if j in a else half
    rep['min_B_D0'] = b[0]
    # closed form claimed in the proof
    kap = (1 - Fr(1, 2 ** m)) * (c * theta - d1 * (1 + Fr(1, 2 ** m)) / 2)
    if last_full:
        claimed = n * s * kap + s * (c - d1 / 2)
    else:
        claimed = (n + 1) * s * kap
    rep['closed_form_ok'] = (b[0] == claimed)
    if verbose:
        print(f"m={m} n={n} theta={theta} last_full={last_full}: closed={rep['closed_ok']} "
              f"charged_on_L=uv={rep['charged_on_L_eq_uv']} midpoints={rep['midpoints_ok']} legs={rep['legs_ok']} "
              f"segments={rep['segments_ok']} max uv/s={rep['max_prod_over_s']} minB(D0)={float(b[0]):.6f} "
              f"closed_form={rep['closed_form_ok']} boundary points compared={rep['boundary_points_compared'][:6]}"
              f"{'...' if len(rep['boundary_points_compared']) > 6 else ''}")
    return rep, (M, D, R, H, a, Dbar, Y, gains)


def lp_min_B_D0(m, n, s, c, d1, theta=Fr(1), last_full=True):
    """Minimise B(D_0) subject to exactly the constraints used in the proof (raw list), by an LP solver."""
    M, D, R, H, a, Dbar, Y = chain_points(m, n, s, theta, last_full)
    names = []
    def idx(key):
        if key not in names:
            names.append(key)
        return names.index(key)
    A_ub, b_ub = [], []
    def ge(lhs, rhs_const):  # sum coef*x >= const  ->  -sum <= -const
        row = {}
        for k, cf in lhs:
            row[idx(k)] = row.get(idx(k), 0) - float(cf)
        A_ub.append(row); b_ub.append(-float(rhs_const))
    # (a): B >= 0 at R_j, at H / Dbar_M ; B <= u everywhere (only D_0 matters for infeasibility)
    for j in range(M):
        ge([(('R', j), 1)], 0)
    ge([(('Dbar', M), 1)], 0)
    for j, aj in a.items():
        u, v, Ltop, Atop = D[j]
        Lbot = Dbar[j][2]
        ge([(('Y', j), 1), (('Dbar', j), -1)], -d1 * (Ltop ** 2 - Lbot ** 2) / (2 * v))       # (d)
        ge([(('D', j), 1), (('Y', j), -1)], c * u * Ltop * (D[j][3] - Y[j][3]))             # (c)
    for j in range(M):
        midkey = ('Dbar', j) if j in a else ('D', j)
        ge([(midkey, 1), (('D', j + 1), -Fr(1, 2)), (('R', j), -Fr(1, 2))], 0)               # (e)
    nv = len(names)
    import numpy as np
    Aub = np.zeros((len(A_ub), nv))
    for r, row in enumerate(A_ub):
        for k, cf in row.items():
            Aub[r, k] = cf
    cvec = np.zeros(nv); cvec[idx(('D', 0))] = 1.0
    res = linprog(cvec, A_ub=Aub, b_ub=np.array(b_ub), bounds=[(None, None)] * nv, method='highs')
    return res.fun if res.status == 0 else None


if __name__ == '__main__':
    s, P = Fr(1, 100), Fr(1, 2)
    delta = Fr(9, 8) * s + Fr(1, 10 ** 6)       # s < 8 delta / 9
    c, d1 = Fr(1), Fr(19, 10)
    print('--- constructor chain (theta = 1, a_M = 1) ---')
    for m, n in [(1, 3), (2, 4), (5, 3), (5, 6)]:
        check_chain(m, n, s, P, delta, c, d1)
    print('--- Fix A1: interior chain (theta < 1, a_M = 1 - 2^-m) ---')
    for m, n, th in [(5, 3, Fr(99, 100)), (6, 4, Fr(199, 200)), (2, 3, Fr(9, 10))]:
        rep, _ = check_chain(m, n, s, P, delta, c, d1 if m >= 5 else Fr(1, 2), theta=th, last_full=False)
        assert rep['boundary_points_compared'] == [], rep['boundary_points_compared']
    if HAVE_SCIPY:
        print('--- LP cross-check of the minimal B(D_0) (floating point) ---')
        for m, n, th, lf in [(5, 3, Fr(1), True), (6, 4, Fr(199, 200), False), (2, 3, Fr(9, 10), False)]:
            dd = d1 if m >= 5 else Fr(1, 2)
            rep, _ = check_chain(m, n, s, P, delta, c, dd, theta=th, last_full=lf, verbose=False)
            lp = lp_min_B_D0(m, n, s, c, dd, theta=th, last_full=lf)
            print(f"m={m} n={n} theta={th} last_full={lf}: exact recursion {float(rep['min_B_D0']):.10f}  LP {lp:.10f}")
    # how large must n be for an actual contradiction (d1 = 1.9 c): use m = 6, theta = 0.999
    m, th = 6, Fr(999, 1000)
    kap = (1 - Fr(1, 2 ** m)) * (c * th - d1 * (1 + Fr(1, 2 ** m)) / 2)
    n_needed = int(1 / (kap * s)) + 1
    print(f'Fix A1 with m=6, theta=0.999, d1=1.9c, s=0.01: kappa_theta={float(kap):.6g} > 0, n >= {n_needed} gives B(D_0) > 1')
    # actually run the exact recursion for that n (fast: no sympy segment checks beyond a few j)
    M, D, R, H, a, Dbar, Y = chain_points(m, n_needed, s, th, False)
    gains = {}
    for j, aj in a.items():
        u, v, Ltop, Atop = D[j]
        gains[j] = -d1 * (Ltop ** 2 - Dbar[j][2] ** 2) / (2 * v) + c * u * Ltop * (D[j][3] - Y[j][3])
    bval = gains[M]
    for j in range(M - 1, -1, -1):
        bval = bval / 2 + gains.get(j, 0)
    print(f'   exact minimal B(D_0) = {float(bval):.6f} > 1 = u(D_0): {bval > 1}')
