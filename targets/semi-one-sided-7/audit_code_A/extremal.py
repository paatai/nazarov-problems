# Curated by Paata Ivanisvili
# Hostile test of Theorem A by its extremal problem.
# Let D >= 0 have mean M, delta = exp(-2 sum_{q>=1} D^(q) z^q), d_q its coefficients, C_k = sum_{i<=k} conj(d_{k-i}) z^i, S = K u {0},
# G = Gram matrix of (C_k), k in S.  Then for every k in S
#     sup{ |f^(-k)| : f^(-l) = 0 for l >= 1, l not in K,  int |f|^2 e^{-2D} <= 1 } = e^M sqrt((G^{-1})_{kk}),
# and int log^+|f| <= M + 1/(2e) for these f.  Theorem A: log of this is <= C_A (n + M + 1/(2e)).
# Everything after the choice of the numbers D^(q) is done in ball arithmetic (Arb), so there is no loss of precision.
import flint, math, sys
from flint import acb, arb, acb_mat, acb_series, ctx
ctx.prec = 2000

def coeffs_from_atoms(atoms, L):
    """D = sum of point masses (x, m), x in [0,1): D^(q) = sum m e^{-2 pi i q x}."""
    out = []
    for q in range(L + 1):
        s = acb(0)
        for x, m in atoms:
            s += arb(m) * (acb(0, -2) * arb.pi() * q * arb(x)).exp()
        out.append(s)
    return out

def coeffs_from_arcs(arcs, L):
    """D = sum of l * indicator of [x0, x1] (normalized measure, x in [0,1))."""
    out = []
    pi = arb.pi()
    for q in range(L + 1):
        s = acb(0)
        for x0, x1, l in arcs:
            if q == 0:
                s += arb(l) * (arb(x1) - arb(x0))
            else:
                e0 = (acb(0, -2) * pi * q * arb(x0)).exp()
                e1 = (acb(0, -2) * pi * q * arb(x1)).exp()
                s += arb(l) * (e0 - e1) / (acb(0, 2) * pi * q)
        out.append(s)
    return out

def delta_series(c, L):
    ctx.cap = L + 1
    return acb_series([acb(0)] + [-2 * c[q] for q in range(1, L + 1)], L + 1).exp().coeffs()

def logsup(c, K):
    """returns (list of (k, log sup|f^(-k)|), M, log cost)"""
    K = sorted(K); L = K[-1]; S = [0] + K
    d = delta_series(c, L)
    d = d + [acb(0)] * (L + 1 - len(d))
    A = acb_mat(len(S), L + 1, [d[k - i].conjugate() if i <= k else acb(0) for k in S for i in range(L + 1)])
    B = acb_mat(L + 1, len(S), [d[k - i] if i <= k else acb(0) for i in range(L + 1) for k in S])
    G = A * B
    X = G.inv()
    M = float(c[0].real.mid())
    res = []
    for r, k in enumerate(S):
        v = X[r, r].real
        res.append((k, float((v.log() / 2).mid()) + M))
    return res, M, res[0][1] - M

def report(name, c, K):
    res, M, lc = logsup(c, K)
    n = len(K)
    k, v = max(res, key=lambda t: t[1])
    print(f"{name:58s} n={n:3d} M={M:7.2f} max_k log sup|f^(-k)| = {v:8.3f} (k={k:5d})  log cost={lc:8.3f}  ratio sup/(n+M)={v/(n+M):.3f}  cost/(n+M)={lc/(n+M):.3f}", flush=True)
    return v / (n + M)

def cantor_arcs(depth, keep, length=1.0):
    """arcs of a Cantor type set: at each level the parts in 'keep' of [0,1)/base are kept; base = max(keep)+something"""
    base, digits = keep
    arcs = [(0.0, length)]
    for _ in range(depth):
        new = []
        for a, b in arcs:
            h = (b - a) / base
            for t in digits:
                new.append((a + t * h, a + (t + 1) * h))
        arcs = new
    return arcs

if __name__ == "__main__" and len(sys.argv) > 1:      # second part: python3 extremal.py blocks
    ctx.prec = 700
    print("--- blocks in many scales: K = U {4^i .. 4^i + w - 1}")
    for scales in [1, 2, 3, 4]:
        for w in [2, 3, 4]:
            K = sorted({4**i + t for i in range(1, scales + 1) for t in range(w)})
            n = len(K); M = n
            for keep in [(4, [0, 1]), (4, [0, 2]), (4, [0]), (8, [0, 1])]:
                ar = cantor_arcs(4, keep)
                tot = sum(b - a for a, b in ar)
                report(f"scales={scales} w={w} Cantor {keep}", coeffs_from_arcs([(a, b, M / tot) for a, b in ar], K[-1]), K)
    sys.exit()

if __name__ == "__main__":
    print("--- point mass, block K = {1..n} (conjectured extremal case)")
    for n, M in [(4, 4), (8, 8), (16, 16), (8, 16), (16, 32), (32, 32)]:
        report("point mass, K={1..n}", coeffs_from_atoms([(0, M)], n), range(1, n + 1))
    print("--- clusters K = {k+1..k+n}")
    for k in [1, 10, 100, 1000]:
        report(f"point mass, cluster k={k}", coeffs_from_atoms([(0, 10)], k + 10), range(k + 1, k + 11))
        report(f"arc of length 1/k, cluster k={k}", coeffs_from_arcs([(0, 0.5 / k, 10 / (0.5 / k))], k + 10), range(k + 1, k + 11))
    print("--- lacunary K = {2^i}, and K = {3^i}")
    for n in [4, 7, 10]:
        for M in [n / 2, n, 2 * n]:
            K = [2**i for i in range(n)]
            report(f"point mass, K=2^i", coeffs_from_atoms([(0, M)], K[-1]), K)
            ar = cantor_arcs(6, (4, [0, 1]))
            tot = sum(b - a for a, b in ar)
            report(f"Cantor set (base 4, digits 0,1, depth 6), K=2^i", coeffs_from_arcs([(a, b, M / tot) for a, b in ar], K[-1]), K)
            ar = cantor_arcs(6, (4, [0, 2]))
            tot = sum(b - a for a, b in ar)
            report(f"Cantor set (base 4, digits 0,2, depth 6), K=2^i", coeffs_from_arcs([(a, b, M / tot) for a, b in ar], K[-1]), K)
