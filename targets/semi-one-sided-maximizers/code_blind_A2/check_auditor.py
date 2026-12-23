# Curated by Paata Ivanisvili
# Check of the counterexamples in audit_hostile_A2.md, Section 2, with own code (ball arithmetic, 400 bits).
# K, two atoms of mass M/2 at 1 and exp(2 pi i x). Psi_n(||v||^2) is bounded from above by Lambda(tau,n)^2 for a tau with D(tau,n)^2 > ||v||^2.
from flint import arb, acb, acb_mat, arb_mat, ctx
ctx.prec = 400
def E(t, n):
    e = [arb(1)]
    for k in range(1, n + 1): e.append(2 * t * sum((l * e[k - l] for l in range(1, k + 1)), arb(0)) / k)
    return e
def upper_tau(s, n):                                   # smallest dyadic tau (up to 2^-60 relative) with D(tau,n)^2 > s, certified
    lo, hi = arb(0), arb(1)
    D2 = lambda t: sum((e * e for e in E(t, n)), arb(0))
    while not D2(hi) > s: hi = hi * 2
    for _ in range(90):
        mid = ((lo + hi) / 2).mid()
        if D2(mid) > s: hi = mid
        else: lo = mid
    return hi
def general(M, x, K):
    """from the definition, complex; atoms at 1 and exp(2 pi i x)"""
    M, x = arb(M), arb(x); at = [acb(1), acb(2 * x).exp_pi_i()]; N = max(K)
    mo = [sum((M / 2 * w.conjugate() ** q for w in at), acb(0)) for q in range(N + 1)]
    d = [acb(1)]
    for k in range(1, N + 1): d.append(sum((q * mo[q] * d[k - q] for q in range(1, k + 1)), acb(0)) * (-2) / k)
    ks = [0] + list(K); C = [[d[k - i].conjugate() if i <= k else acb(0) for i in range(N + 1)] for k in ks]; L = len(ks)
    G = acb_mat([[sum((C[c][i] * C[r][i].conjugate() for i in range(N + 1)), acb(0)) for c in range(L)] for r in range(L)])
    co = G.solve(acb_mat([[1 if r == 0 else 0] for r in range(L)]))
    v = [sum((co[c, 0] * C[c][i] for c in range(L)), acb(0)) for i in range(N + 1)]
    a2 = lambda w: w.real * w.real + w.imag * w.imag
    n2 = sum((a2(w) for w in v), arb(0)); vals = [a2(sum((v[i] * w ** i for i in range(N + 1)), acb(0))) for w in at]
    tau = upper_tau(n2, len(K)); up = sum(E(tau, len(K)), arb(0)) ** 2; DM = sum((e * e for e in E(M, len(K))), arb(0))
    return n2, vals, up, DM
def quick(M, x, K):                                    # real version for scans: atoms at exp(+- i pi x)
    M, x = arb(M), arb(x); N = max(K); cs = [(x * q).cos_pi() for q in range(N + 1)]
    d = [arb(1)]
    for k in range(1, N + 1): d.append(sum((q * M * cs[q] * d[k - q] for q in range(1, k + 1)), arb(0)) * (-2) / k)
    ks = [0] + list(K); C = [[d[k - i] if i <= k else arb(0) for i in range(N + 1)] for k in ks]; L = len(ks)
    G = arb_mat([[sum((p * q for p, q in zip(C[r], C[c])), arb(0)) for c in range(L)] for r in range(L)])
    co = G.solve(arb_mat([[1 if r == 0 else 0] for r in range(L)]))
    v = [sum((co[c, 0] * C[c][i] for c in range(L)), arb(0)) for i in range(N + 1)]
    n2 = sum((w * w for w in v), arb(0)); val = sum((v[i] * v[j] * cs[abs(i - j)] for i in range(N + 1) for j in range(N + 1)), arb(0))
    return n2, val
def quot(M, x, K):
    n2, val = quick(M, x, K); t = upper_tau(n2, len(K)); return float((val / sum(E(t, len(K)), arb(0)) ** 2).mid())
if __name__ == "__main__":
    print("K = {2,3}, the two certified examples and the remark on the narrow window:")
    for M, x in (("403.4", "0.5155"), ("150", "0.52505"), ("400", "0.5159")):
        n2, vals, up, DM = general(M, x, [2, 3])
        print(f"  M={M}, x={x}: |v|^2 at the atoms {vals[0].str(12)}, {vals[1].str(12)}; ||v||^2 {n2.str(10)}; upper bound for Psi_2 {up.str(12)}; quotient {(vals[0]/up).str(8)}; "
              f"certified violation: {bool(vals[0] > up and vals[1] > up)}; D(M,2)^2 = {DM.str(5)}")
    print("other sets K, certified in the same way:")
    for K, M, x in (([2, 3, 4], "300", "0.5312"), ([2, 5], "6000", "0.502622"), ([4, 5], "6000", "0.503559")):
        n2, vals, up, DM = general(M, x, K)
        print(f"  K={K} M={M}, x={x}: |v|^2 {vals[0].str(12)}, {vals[1].str(12)}; upper bound for Psi_{len(K)} {up.str(12)}; quotient {(vals[0]/up).str(8)}; certified violation: {bool(vals[0] > up and vals[1] > up)}")
    def scan(K, M, lo, hi, n):                         # x = 1/2 + s M^(-1/2)
        best = (0, 0)
        for i in range(n + 1):
            s = lo + (hi - lo) * i / n; q = quot(M, 0.5 + s / M ** 0.5, K); best = max(best, (q, s))
        w = (hi - lo) / n
        for _ in range(3):
            c = best[1]
            for i in range(-10, 11): best = max(best, (quot(M, 0.5 + (c + i * w / 10) / M ** 0.5, K), c + i * w / 10))
            w /= 10
        return best
    print("largest quotient over x for given M (scan around x = 1/2):")
    for K, Ms, lo, hi, n in (([2, 3], (110, 115, 120, 650), 0.2, 0.45, 120), ([2, 3, 4], (120, 126, 132, 300), 0.05, 0.9, 400), ([2, 5], (2500, 3200, 6000), 0.02, 1.2, 700), ([4, 5], (2500, 3200, 6000), 0.02, 1.2, 700)):
        for M in Ms:
            q, s = scan(K, M, lo, hi, n); print(f"  K={K} M={M}: {q:.6f} at x = {0.5 + s / M ** 0.5:.6f}  ((x-1/2) sqrt(M) = {s:.5f})", flush=True)
