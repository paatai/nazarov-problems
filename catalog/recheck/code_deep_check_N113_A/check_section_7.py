# Curated by Paata Ivanisvili
"""Section 7 and the completion of Proposition 4.1 of arXiv:2612.41857v1, dimensions 23 <= n <= 57
(and the second part 0 <= 1-gamma <= .004 for 47 <= n <= 52).
Not in the text: the blocks "extra" treat n = 20, 21, 22 in the same way, as a second proof for these dimensions.
The witnesses in certificates_section_7.txt (first line: a comment, then JSON) were found by our own linear programs; the author's archive
was not available.  Every inequality below is certified with exact rationals or Arb balls.
usage: check_section_7.py [first_n last_n], default 20 57"""
import json, sys, os
from common_bp8 import *
HERE = os.path.dirname(os.path.abspath(__file__))
TAU, CS, KAP, LL = Q("1.35"), Q("1.16"), Q(".37868"), Q("1.04")
US = [Q(s) for s in (".09", ".13", ".17", ".21", ".25", ".30")]
def constants(n):
    D = CS**n - 1 - n * (CS - 1)
    eps = Q(3 + (10**5 * (2 * n + 1 + n * (CS - 1)) * (CS - 1) ** 2 / D).__floor__(), 10**5)
    L0, D0 = Q(8 * (n + 1), (n + 2) * (n + 3)), Q(4 * n + 2, (n + 2) * (n + 3)); rho = Q((n + 2) ** 2, n * (n + 4))
    C = 1 - (rho * (1 + D0) - 1) / (rho * L0); assert C > 0 and L0 > D0
    # (s^2-tau) w s^n <= (1-tau)T+2(s-1)+eps D on [0,u_n]:  at s=c_* the two pieces need the next two lines;
    # d_{n+2}/d_n is increasing and (s-1)^2(1+n(s+1))/D(s) is decreasing for s>=c_* because (n-2)/3>1.
    q = (1 + 2 * n + n * (CS - 1)) * (CS - 1) ** 2 / D
    assert CS**2 - 1 + q <= TAU - 1 + eps and q <= eps and n * (1 - TAU) + 2 < 0
    return eps, L0, D0, rho, C
_cache = {}
def XHpolys(n):
    if n not in _cache:
        Mu = upper_rational(M_(n)); L2 = Mu * Mu * Q((n + 1) ** 2, n * n * (n + 2)); h = Q(n + 4, 3 * (n + 2)); P = [pjpoly(n, j) for j in (1, 2, 4)]
        _cache[n] = (L2, h, [[A(c) for c in p] for p in P], [[A(c) for c in der(p)] for p in P], L2 * sum(P[0]) ** 2 / sum(P[1]))
    return _cache[n]
def hor(p, z):
    s = A(0)
    for c in reversed(p): s = s * z + c
    return s
def pair_test(n, k, beta, t, mu):
    """(6.3) with l=1.04: P_{k,beta}(r)+t(1-r^2)+mu(r^4(2-H_v)-1) > 0 for all admissible (r,H_v)"""
    assert mu >= 0
    cm, cp = Q(1, (n + 1) * (n + 3)), Q(3, (n + 1) * (n + 3) * (n + 5)); L2, h, P, dP, X1 = XHpolys(n)
    r1 = upper_rational((A(k * k * X1)).sqrt())
    p = [Q(0)] * (n + 5); p[3] += 1 / k; p[1] -= 1; p[0] += t - mu; p[2] -= t
    c = 1 / (4 * beta * LL); p[n + 4] -= c * (cm + cp); p[n + 3] -= c * 2 * LL * (cp - cm); p[n + 2] -= c * LL**2 * (cm + cp)
    cnt = poly_nonneg(padd(p, [-Q(1, 10**10)]), 0, r1)
    kA, tA, mA, cA, cmA, cpA, lA, L2A, hA = map(A, (k, t, mu, c, cm, cp, LL, L2, h))
    def f(z, want):
        p1, p2, p4 = (hor(x, z) for x in P); X = L2A * p1 * p1 / p2; H = hA * p4 / (p2 * p2); r = kA * X.sqrt()
        if not want: return r**3 / kA - r - cA * r ** (n + 2) * (cmA * (r - lA) ** 2 + cpA * (r + lA) ** 2) + tA * (1 - r * r) + mA * (r**4 * (2 - H) - 1)
        d1, d2, d4 = (hor(x, z) for x in dP)
        dr = r * (d1 / p1 - d2 / (2 * p2)); dH = H * (d4 / p4 - 2 * d2 / p2)
        dPr = 3 * r * r / kA - 1 - cA * r ** (n + 1) * ((n + 2) * (cmA * (r - lA) ** 2 + cpA * (r + lA) ** 2) + 2 * r * (cmA * (r - lA) + cpA * (r + lA)))
        return (dPr - 2 * tA * r + 4 * mA * r**3 * (2 - H)) * dr - mA * r**4 * dH
    stack = [(Q(0), Q(1), 0)]
    while stack:
        lo, hi, dep = stack.pop(); m = (lo + hi) / 2
        if f(A(m), 0) - A((hi - lo) / 2) * abs(f(ball(lo, hi), 1)) > 0: cnt += 1; continue
        if dep > 26: raise SystemExit(f"FAIL pair n={n} k={float(k)} z={float(m)}")
        stack += [(lo, m, dep + 1), (m, hi, dep + 1)]
    return cnt
def Kq(q, x):
    s = A(0)
    if q > 0: s += A(q) * (A(q) / x).log()
    if q < 1: s += A(1 - q) * (A(1 - q) / (1 - x)).log()
    return s
def dual_check(p, pp, ell_, z, a1, b1, c1, e1, dus, C):
    """(7.9) on (0,1): tangent of the convex right side against the secant of -log(x+ell)"""
    cnt = 0; cuts = sorted({Q(0), Q(1), p, pp} | {p + C * u for u in US if p + C * u < 1})
    stack = [(cuts[i], cuts[i + 1], 0) for i in range(len(cuts) - 1)]
    while stack:
        lo, hi, dep = stack.pop(); m = (lo + hi) / 2
        v = a1 + b1 * (m - z) + c1 * (m - z) ** 2; s = b1 + 2 * c1 * (m - z)
        for u, d in dus:
            y = p + C * u - m
            if y > 0: v += d * y * y; s -= 2 * d * y
        v, s = A(v), A(s)
        q = p if hi <= p else (pp if lo >= pp and pp < 1 else None)
        if q is not None and e1 > 0:
            kv = Kq(q, A(m)) - A(KAP)
            if kv > 0: v += A(e1) * kv; s += A(e1) * (A((1 - q) / (1 - m)) - A(q / m))
        hA = A((hi - lo) / 2)
        if v - s * hA + A(lo + ell_).log() > 0 and v + s * hA + A(hi + ell_).log() > 0: cnt += 1; continue
        if dep > 40: raise SystemExit(f"FAIL dual at x={float(m)}")
        stack += [(lo, m, dep + 1), (m, hi, dep + 1)]
    return cnt
def q_test(p, pp, t):
    ft = A(t) - 1 + A(-t).exp()
    ok = pp < 1 and A(t) > -A(p).log() and ft < A((1 - pp) * t) and (A(t) - 2 + A(t + 2) * A(-t).exp()) / ft <= 1 + A(pp) * A(pp).log() / A(1 - pp)
    return ok, A(1 - p) ** 2 * ((A(t * t) - 2 * ft) / (ft * ft) - 1)
def check_row(n, row, kind, dn):
    eps, L0, D0, rho, C = constants(n); di, do, beta, w0, Rs, el = (Q(row[x]) for x in ("di", "do", "beta", "w0", "Rs", "l"))
    k = 1 - di; g = g_(n); stats = [0, 0, 0, 0]
    b1_ = A(1 - do) ** (n * (1 + g) / 5)
    certainly(A(w0) <= b1_ or (kind != "near" and A(w0) <= A((1 - do) / (1 - dn)) ** n), f"w0 n={n}")
    certainly(A(Rs) >= A(k) * R_(n), f"R* n={n}")
    if di == 0: certainly(A(Q("-2.30") if kind == "near" else Q("-2.51")).exp() < A(beta) and (n <= 46 or kind == "near"), "beta0")
    else: stats[2] += pair_test(n, k, beta, Q(row["t"]), Q(row["mu"]))
    J = lambda q: w0 + eps * (1 - w0) + TAU * (q - w0) + el * (1 + Q("2.15") * (1 - w0))
    assert n * w0 * (TAU + eps - 1) > 2 * J(Q(1)) and el > 0
    pos = w0; worst = None
    for cell in row["cells"]:
        p, pp = Q(cell["p"]), Q(cell["pp"]); assert p == pos and p < pp <= 1; pos = pp
        a1, b1, c1, e1 = (Q(cell[x]) for x in ("a1", "b1", "c1", "e1")); dus = [(u, Q(d)) for u, d in zip(US, cell.get("du", [])) if Q(d) != 0]
        assert c1 >= 0 and e1 >= 0 and all(d > 0 for _, d in dus); z = 1 - Rs**2 * (1 - p); eta = None
        if dus:
            ok, eta = q_test(p, pp, Q(cell["t"])); certainly(ok, f"(7.7) n={n}"); stats[3] += 1
        stats[1] += dual_check(p, pp, el, z, a1, b1, c1, e1, dus, C); stats[0] += 1
        Y = pp - p; J0 = J(p); r2 = Rs**2
        for y in (Q(0), Y): assert b1 + 2 * c1 * r2 * y - 2 * c1 * L0 / D0 * (z + r2 * y - p - y) <= 0
        lin = A(J0).log() + A(Q(2, n)) * A(beta * w0).log() + A(a1) + A(2 * e1 / n) * (-A(p) * A(p).log() - A(1 - p) * A(1 - p).log())
        for u, d in dus: lin += A(d) * (A(rho * L0) * eta + A(C * u * u))
        Hp = (A(1 - p) / A(p)).log(); quad = c1 * (r2**2 - L0 - L0 / D0 * (r2 - 1) ** 2)
        for y in (Q(0), Y):
            v = lin + A(TAU * y / J0 + b1 * r2 * y + c1 * (r2**2 * y * y + L0 * (p + y) * (1 - p - y) - L0 / D0 * (z - p + (r2 - 1) * y) ** 2) - (quad * y * y if quad < 0 else 0)) + A(2 * e1 / n * y) * Hp
            certainly(v < 0, f"bound for (7.3), n={n} q in [{float(p)},{float(pp)}]", str(v)); worst = max(worst, float(v)) if worst is not None else float(v)
    assert pos == 1
    return stats, worst
if __name__ == "__main__":
    data = json.loads(open(os.path.join(HERE, "certificates_section_7.txt")).read().split("\n", 1)[1]); lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (20, 57)
    done = set(); tot = [0] * 5; ww = None
    for blk in data:
        n, kind = blk["n"], blk["kind"]
        if not lo <= n <= hi: continue
        dn = d_n(n) if kind == "main" else Q(0); pos = dn
        certainly(Bcal(n) < A(Q("2.15")), "B")
        if kind == "extra":       # (5.7) with the second exponent and A_0 = exp(-2.51), and (6.2) with k = .974
            certainly(first_exclusion(n, 5 / (n * (1 + g_(n)) * (n * Bcal(n) / 2 - 1)), A(Q("-2.51")).exp())[0], "(5.7)"); fourth_moment(n, Q(".974"))
        for row in blk["rows"]:
            assert Q(row["di"]) == pos and Q(row["do"]) > pos; pos = Q(row["do"])
            st, w = check_row(n, row, kind, dn); tot = [tot[0] + 1] + [a + b for a, b in zip(tot[1:], st)]; ww = max(ww, w) if ww is not None else w
        assert pos == (Q(".004") if kind == "near" else Q(".026"))
        if kind == "near":        # gamma < .996, then (6.3) with k=.996 gives A < exp(-3.37)
            be = Q(blk["beta337"]); certainly(A(be) <= A(Q("-3.37")).exp(), "3.37"); pair_test(n, Q(".996"), be, Q(blk["t337"]), Q(blk["mu337"]))
        done.add((n, kind)); print(f"n={n} {kind}: {len(blk['rows'])} intervals for 1-gamma, {sum(len(r['cells']) for r in blk['rows'])} for q: PASS", flush=True)
    need = {(n, "main") for n in range(max(lo, 23), min(hi, 57) + 1)} | {(n, "near") for n in range(max(lo, 47), min(hi, 52) + 1)}
    assert need <= done, need - done
    print(f"ALL PASS n={lo}..{hi}: {tot[0]} intervals for 1-gamma, {tot[1]} for q ({tot[4]} with (7.8)), {tot[2]} x-intervals, {tot[3]} pieces in (6.3); largest value of the bound for (7.3): {ww:.5f}")
