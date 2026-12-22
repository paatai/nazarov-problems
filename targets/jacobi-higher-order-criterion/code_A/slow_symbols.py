# Curated by Paata Ivanisvili
# Exact computation (rational arithmetic) of the symbols of the homogeneous parts T_d of the
# functional H_A for A = (2-x)^4, near the slow frequencies (0,...,0) and near (0,...,0,pi).
#
# H_A(x) = - s_0 sum log p_n - (1/2) sum_k (s_k/k) tr(T_k(J)-T_k(J_0)),  p_n = 1+x_{2n}/2, q_n = x_{2n+1},
# where 4 sin^2(phi) A(2cos phi) = sum_k s_k cos(k phi), T_k(2cos phi) = 2cos(k phi).
# For x_j = sum_l xi_l e^{theta_l j} (theta_l = i phi_l formal, sum theta_l = 0, or one mode with an
# extra factor (-1)^j), the coefficient of xi_1...xi_d in the n = 0 density is d! c_d(phi).
# Everything is expanded in total theta-degree <= D.  Output: for each homogeneous degree, the
# restriction of d! c_d to the plane sum theta_l = 0.
import sys
from math import factorial
from sympy import QQ, ring

def cheb_coeffs_A():
    # 4 sin^2 phi (2-2cos phi)^4 = sum s_k cos(k phi), exact
    # use z = e^{i phi}: 4 sin^2 = 2 - z^2 - z^-2, 2-2cos = 2 - z - z^-1
    from collections import defaultdict
    def mul(p, q):
        r = defaultdict(int)
        for a, ca in p.items():
            for b, cb in q.items():
                r[a + b] += ca * cb
        return r
    p = {0: 2, 2: -1, -2: -1}
    q = {0: 2, 1: -1, -1: -1}
    for _ in range(4):
        p = mul(p, q)
    K = max(p)
    s = {0: p[0]}
    for k in range(1, K + 1):
        assert p[k] == p[-k]
        s[k] = 2 * p[k]
    return s, K

def truncated(poly, R, d, D):
    # keep terms multilinear in xi (first d gens) and of theta-degree <= D (last d gens)
    return R({mon: c for mon, c in poly.terms()
              if all(m <= 1 for m in mon[:d]) and sum(mon[d:]) <= D})

def symbol(d, D, pi_mode=None):
    names = [f"x{l}" for l in range(1, d + 1)] + [f"t{l}" for l in range(1, d + 1)]
    R, *gens = ring(",".join(names), QQ)
    xi, th = gens[:d], gens[d:]
    s, K = cheb_coeffs_A()

    def expo(l, j):
        # truncated exp(theta_l j) times (-1)^j if l is the pi mode
        e = R.one
        for m in range(1, D + 1):
            if j != 0:
                e += (th[l] * j) ** m * QQ(1, factorial(m))
        if pi_mode == l and j % 2:
            e = -e
        return e

    cache = {}
    def xj(j):
        if j not in cache:
            cache[j] = truncated(sum((xi[l] * expo(l, j) for l in range(d)), R.zero), R, d, D)
        return cache[j]
    p = lambda n: R.one + xj(2 * n) * QQ(1, 2)
    q = lambda n: xj(2 * n + 1)

    def J(v):
        out = {}
        for m, c in v.items():
            for mm, coef in ((m, q(m)), (m - 1, p(m)), (m + 1, p(m + 1))):
                out[mm] = out.get(mm, R.zero) + coef * c
        return {m: truncated(c, R, d, D) for m, c in out.items() if c != 0}

    # h = -s_0 log p_0 - (1/2) sum_k (s_k/k) <T_k(J)e_0,e_0>
    total = {}
    def add(mon, c):
        total[mon] = total.get(mon, QQ(0)) + c
    # log part: coefficient of xi_1...xi_d in -s_0 log(1+x_0/2) is s_0 (-1)^d (d-1)!/2^d (theta-free)
    full = R.one
    for l in range(d):
        full *= xi[l]
    for mon, c in (full * QQ(s[0] * (-1) ** d * factorial(d - 1), 2 ** d)).terms():
        add(mon, c)
    vprev = {0: R.one * 2}
    v = {0: q(0), -1: p(0), 1: p(1)}
    v = {m: truncated(c, R, d, D) for m, c in v.items()}
    for k in range(1, K + 1):
        diag = v.get(0, R.zero)
        for mon, c in diag.terms():
            if all(m == 1 for m in mon[:d]):
                add(mon, -QQ(s[k], 2 * k) * c)
        w = J(v)
        for m, c in vprev.items():
            w[m] = w.get(m, R.zero) - c
        vprev, v = v, w
    # restrict to sum theta = 0: substitute t_d = -(t_1+...+t_{d-1})
    sub = -sum(th[:-1], R.zero)
    res = {}
    for mon, c in total.items():
        if c == 0:
            continue
        term = R.one * c
        for l in range(d - 1):
            if mon[d + l]:
                term = term * th[l] ** mon[d + l]
        if mon[2 * d - 1]:
            term = term * sub ** mon[2 * d - 1]
        for mon2, c2 in term.terms():
            deg = sum(mon2[d:])
            res.setdefault(deg, R.zero)
            res[deg] = res[deg] + R({mon2: c2})
    return res, th

if __name__ == "__main__":
    s, K = cheb_coeffs_A()
    print("s_k:", s)
    tasks = [(3, 6, None), (3, 3, 2), (4, 4, None), (4, 1, 3), (5, 2, None), (6, 0, None)]
    if len(sys.argv) > 1:
        tasks = [tasks[int(i)] for i in sys.argv[1].split(",")]
    for d, D, pm in tasks:
        res, th = symbol(d, D, pm)
        label = "slow" if pm is None else "slow^%d x pi" % (d - 1)
        print(f"d={d} ({label}), degrees <= {D}:")
        for deg in range(D + 1):
            r = res.get(deg)
            print(f"   degree {deg}: d!*c_d =", 0 if not r else r.as_expr())
        sys.stdout.flush()
