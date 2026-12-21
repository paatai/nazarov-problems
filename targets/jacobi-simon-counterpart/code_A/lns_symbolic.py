# Curated by Paata Ivanisvili
"""Exact symbolic check (sympy) of the diagonals l, l-1, l-2 of T_l(J), T_l(2cos f) = 2cos(l f), l = 2,3,4,5,
for a two-sided Jacobi matrix J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1}:

 (T_l(J))_{n,n+l}   = p_{n+1}...p_{n+l}
 (T_l(J))_{n,n+l-1} = p_{n+1}...p_{n+l-1} (q_n+...+q_{n+l-1})
 (T_l(J))_{n,n+l-2} = p_{n+1}...p_{n+l-2} [ sum_{i=n}^{n+l-1}(p_i^2-1) + h2(q_n,...,q_{n+l-2}) ],
 h2(q) = (sum q_i^2 + (sum q_i)^2)/2.

Also: the linear part of every entry (n,n+d), |d| <= l, is c times a sum of l consecutive dp's or dq's or
a sum of two overlapping such sums (l-dependence of the linear part factors through 1+S+...+S^{l-1}),
and the identity H_A = (1/2l) tr(T_l(J)^2 - T_l(J_0)^2) - 2 sum log p_n for A = U_l^2 is checked numerically.
"""
import sympy as sp


def run(l):
    n = 2 * l + 2                     # base row, far from the ends
    size = 4 * l + 6
    p = sp.symbols(f"p0:{size + 1}")
    q = sp.symbols(f"q0:{size}")
    J = sp.zeros(size, size)
    for i in range(size):
        J[i, i] = q[i]
        if i + 1 < size:
            J[i, i + 1] = p[i + 1]
            J[i + 1, i] = p[i + 1]
    # only row n is needed: r_k = e_n^T T_k(J)
    r0 = sp.zeros(1, size); r0[0, n] = 2
    r1 = J[n, :]
    for _ in range(2, l + 1):
        r2 = (r1 * J - r0).applyfunc(sp.expand)
        r0, r1 = r1, r2
    row = r1 if l > 1 else J[n, :]
    P = lambda a, b: sp.prod([p[i] for i in range(a, b + 1)]) if b >= a else sp.Integer(1)
    d_l = P(n + 1, n + l)
    d_l1 = P(n + 1, n + l - 1) * sum(q[i] for i in range(n, n + l))
    qs = [q[i] for i in range(n, n + l - 1)]
    h2 = (sum(x ** 2 for x in qs) + sum(qs) ** 2) / 2
    d_l2 = P(n + 1, n + l - 2) * (sum(p[i] ** 2 - 1 for i in range(n, n + l)) + h2)
    ok = [sp.expand(row[0, n + l] - d_l) == 0,
          sp.expand(row[0, n + l - 1] - d_l1) == 0,
          sp.expand(row[0, n + l - 2] - d_l2) == 0]
    # linear parts
    u = sp.symbols(f"u0:{size + 1}"); e = sp.symbols("e")
    lin_ok = True
    sub = {p[i]: 1 + e * u[i] for i in range(size + 1)}
    sub.update({q[i]: e * q[i] for i in range(size)})
    for d in range(-l, l + 1):
        ent = sp.expand(row[0, n + d].subs(sub, simultaneous=True))
        lin = ent.coeff(e, 1)
        # expected: diagonals with l-d odd: sum of l consecutive q's; l-d even: combination of sums of l consecutive u's
        lo = (n + d - l + 1 + n) // 2 if (l - d) % 2 else None
        if (l - d) % 2:
            start = n + (d - l + 1) // 2
            lin_ok &= sp.expand(lin - sum(q[start + i] for i in range(l))) == 0
        else:
            start = n + 1 + (d - l) // 2
            s1 = sum(u[start + i] for i in range(l))
            c = 1 if abs(d) == l else 2
            lin_ok &= sp.expand(lin - c * s1) == 0
    return ok, lin_ok


if __name__ == "__main__":
    for l in (2, 3, 4, 5):
        ok, lin = run(l)
        print("l =", l, "diagonals l, l-1, l-2:", ok, " linear part factors through l consecutive terms:", lin)
    import numpy as np
    from numpy.polynomial import polynomial as P
    from check_limit import cos_coeffs, H
    rng = np.random.default_rng(3)
    for l in (2, 3, 4, 5):
        # U_l(2cos f) = sin(l f)/sin f, ascending coefficients in x
        U = [np.array([0.0]), np.array([1.0])]
        for _ in range(2, l + 1):
            U.append(P.polysub(P.polymulx(U[-1]), U[-2]))
        A = P.polymul(U[l], U[l])
        s = cos_coeffs(A)
        N = 12
        dp = 0.3 * rng.uniform(-1, 1, N); dq = 0.3 * rng.uniform(-1, 1, N)
        val = H(dp, dq, s)
        pad = 4 * l + 6
        L = N + 2 * pad
        p = np.ones(L + 1); p[pad:pad + N] += dp
        q = np.zeros(L); q[pad:pad + N] = dq
        J = np.diag(q) + np.diag(p[1:L], 1) + np.diag(p[1:L], -1)
        J0 = np.diag(np.ones(L - 1), 1) + np.diag(np.ones(L - 1), -1)
        def T(M):
            a, b = 2 * np.eye(L), M
            for _ in range(2, l + 1):
                a, b = b, b @ M - a
            return b
        D = np.diag(T(J) @ T(J) - T(J0) @ T(J0))[l + 1:-(l + 1)].sum() / (2 * l) - 2 * np.sum(np.log(p))
        print("l =", l, "H_A two ways:", val, D)
