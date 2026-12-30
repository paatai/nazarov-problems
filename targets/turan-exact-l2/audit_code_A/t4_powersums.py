# Curated by Paata Ivanisvili
# Hostile audit A, test of Theorem 5 of constructor_A.md (power sums).  Independent of code_A.
# (1) K_z = sup |S_0|^2 / sum_{k=m+1}^{m+N} |S_k|^2 (Gram matrix, multiplicities allowed) against kappa (polynomials of degree < n)
# (2) the function F_z of Section 6: coefficients of u^0..u^m vanish, degree <= m+N, F_z(z_j)=1, sum |h_z(k)|^2 <= kappa, and
#     F_z(u) = simplex mean of F(b_theta(u)) at random points of the disc
# (3) control: |z_j| < 1 violates the inequality
# usage: t4_powersums.py trials seed
import sys, random
from math import comb
from flint import acb, arb, acb_mat, arb_mat, ctx, fmpq
ctx.dps = 100
J = acb(0, 1)


def rat(x, d=2**17): return fmpq(int(round(x * d)), d)


def mag(z): return float(abs(z).upper())


def gram_sup(rows, v):
    n = len(rows); G = acb_mat(n, n)
    for i in range(n):
        for j in range(n):
            G[i, j] = sum((x * y.conjugate() for x, y in zip(rows[j], rows[i])), acb(0))
    x = G.solve(acb_mat(n, 1, v))
    return sum((v[i].conjugate() * x[i, 0] for i in range(n)), acb(0)).real


def K(z, mult, m, N):
    """space of S_k = sum over (z,i), i < mult, of c k^i z^k"""
    rows, v = [], []
    for w, mu in zip(z, mult):
        for i in range(mu):
            rows.append([w**k * (k**i) for k in range(m + 1, m + N + 1)]); v.append(acb(1 if i == 0 else 0))
    return gram_sup(rows, v)


def kappa_h(n, m, N):
    """kappa and the representing vector h(k)"""
    ks = list(range(m + 1, m + N + 1))
    G = arb_mat(n, n, [arb(sum(k**(i + j) for k in ks)) for i in range(n) for j in range(n)])
    x = G.solve(arb_mat(n, 1, [arb(1)] + [arb(0)] * (n - 1)))
    h = [sum((x[i, 0] * k**i for i in range(n)), arb(0)) for k in ks]
    return x[0, 0], h


def Fz(z, h, m, N):
    """coefficients of F_z (list index = power of u) from beta_k"""
    n = len(z); D = m + N
    c = [arb(0)] * (m + 1) + h                       # F(u) = sum c_k u^k
    # expand in powers of (1-u): F(1-w) = sum c_k (1-w)^k
    beta = [sum((c[k] * comb(k, j) * (-1)**j for k in range(j, D + 1)), arb(0)) for j in range(D + 1)]
    assert abs(beta[0] - 1) < 1e-30 and all(abs(beta[j]) < 1e-30 for j in range(1, n))
    # polynomials in u: X_j = 1 - u/z_j; h_r(X_1..X_n) by the recursion h_r(X_1..X_j) = h_r(X_1..X_{j-1}) + X_j h_{r-1}(X_1..X_j)
    def mul(p, q):
        r = [acb(0)] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for k, y in enumerate(q): r[i + k] += x * y
        return r

    def add(p, q):
        L = max(len(p), len(q)); return [(p[i] if i < len(p) else acb(0)) + (q[i] if i < len(q) else acb(0)) for i in range(L)]
    R = D - n
    H = [[acb(1)]] + [[acb(0)] for _ in range(R)]
    X = [[acb(1), -1 / w] for w in z]
    for Xj in X:
        for r in range(1, R + 1):
            H[r] = add(H[r], mul(Xj, H[r - 1]))
    S = [acb(0)]
    for k in range(n, D + 1):
        S = add(S, [x * beta[k] / comb(k - 1, n - 1) for x in H[k - n]])
    P = [acb(1)]
    for Xj in X: P = mul(P, Xj)
    r = add([acb(1)], mul(P, S))
    return r, beta


def simplex_nodes(n, M):
    g = [((1 + x) / 2, w / 2) for x, w in (arb.legendre_p_root(M, k, weight=True) for k in range(M))]
    nodes = [((), arb(1), arb(1))]
    for d in range(n - 1):
        k = n - 2 - d
        nodes = [(th + (rem * (1 - x),), rem * x, w * v * (k + 1) * x**k) for th, rem, w in nodes for x, v in g]
    return [(th + (rem,), w) for th, rem, w in nodes]


if __name__ == '__main__':
    trials = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
    worst = {}
    for t in range(trials):
        nd = rng.randint(1, 4); mult = [rng.choice([1, 1, 2]) for _ in range(nd)]; n = sum(mult)
        m = rng.randint(0, 8); N = n + rng.choice([0, 0, 1, 2, 5, 12])
        sp = rng.choice([1e-3, 0.03, 0.3, 1, 3.14159]); base = rng.uniform(-3, 3)
        ang = [base + rng.uniform(-1, 1) * sp for _ in range(nd)]
        for typ in ('|z|=1', '|z|>=1'):
            z = [(J * arb(rat(x, 2**40))).exp() * (1 if typ == '|z|=1' else 1 + arb(rat(rng.random() * rng.choice([0.01, 0.3, 2])))) for x in ang]
            kap, _ = kappa_h(n, m, N)
            q = K(z, mult, m, N) / kap
            assert q.rel_accuracy_bits() > 30, (n, m, N, q)
            key = (typ, 'N=n' if N == n else 'N>n')
            if n >= 2 and (key not in worst or q > worst[key][0]): worst[key] = (q, n, m, N, sp)
    for k in sorted(worst):
        q, n, m, N, sp = worst[k]
        print('(1) %-7s %-4s max K_z/kappa = %.12f, 1 - max = %s (n=%d m=%d N=%d spread %g)' % (*k, float(q.mid()), (1 - q).str(4), n, m, N, sp))
    e = [0.0] * 4; mx = 0.0
    for t in range(max(6, trials // 40)):
        n = [2, 3][t % 2]; m = rng.randint(0, 5); N = n + rng.choice([0, 1, 4])
        z = [(J * arb(rat(rng.uniform(-3, 3)))).exp() * (1 + arb(rat(rng.choice([0, 0.4]) * rng.random()))) for _ in range(n)]
        if t % 4 == 3: z[1] = z[0]
        kap, h = kappa_h(n, m, N)
        c, beta = Fz(z, h, m, N)
        e[0] = max([e[0]] + [mag(c[k]) for k in range(m + 1)] + [mag(x) for x in c[m + N + 1:]])
        for w in z:
            s = acb(0)
            for x in reversed(c): s = s * w + x
            e[1] = max(e[1], mag(s - 1))
        nr = sum((abs(x)**2 for x in c), arb(0)); mx = max(mx, float((nr / kap).mid()))
        nod = simplex_nodes(n, 60 if n == 2 else 24)
        u = acb(rat(0.5 * rng.random()), 0) * (J * arb(rat(rng.uniform(-3, 3)))).exp()
        s = acb(0); bm = 0.0
        for th, w in nod:
            W = sum((a / (1 - u / x) for a, x in zip(th, z)), acb(0)); y = 1 / W          # 1 - b_theta(u)
            bm = max(bm, mag(1 - y) / mag(u))
            v = acb(0)
            for x in reversed(beta): v = v * y + x
            s += w * v
        s2 = acb(0)
        for x in reversed(c): s2 = s2 * u + x
        e[2] = max(e[2], mag(s - s2)); e[3] = max(e[3], bm)
    print('(2) F_z: coefficients outside m+1..m+N: %.1e; F_z(z_j)-1: %.1e; |F_z - simplex mean|: %.1e; max |b_theta(u)|/|u| = %.6f; max sum|h_z|^2/kappa = %.9f' % (*e, mx))
    kap, _ = kappa_h(2, 2, 3)
    q = K([acb(arb(rat(0.7))), acb(arb(rat(0.9)))], [1, 1], 2, 3) / kap
    print('(3) control with |z_j| < 1: K_z/kappa = %.4f (must exceed 1)' % float(q.mid()))
    # literal reading z_1=...=z_n=1 gives S_k = const: sup = 1/N, not kappa
    kap, _ = kappa_h(3, 2, 5)
    print('(4) literal case z_1=..=z_n=1 with constant coefficients: sup = 1/N = %.4f, kappa(n=3,m=2,N=5) = %.4f: kappa is the confluent (polynomial) value' % (1 / 5, float(kap.mid())))
