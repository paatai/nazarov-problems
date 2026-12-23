# Curated by Paata Ivanisvili
# Checks of Lemmas 7.1, 7.2, 7.3, 7.4 of constructor_A.md in dimensions m = 1, 2, 3 (evidence only).
import mpmath as mp, random, math, sys

mp.mp.dps = 260
rng = random.Random(7)


def K(x, y):
    return mp.e ** (-sum((a - b) ** 2 for a, b in zip(x, y)) / 2)


def gram(pts, m):
    """covariance of (F, grad F) at the points; K = exp(-|x-y|^2/2)"""
    n = len(pts)
    N = n * (m + 1)
    G = mp.matrix(N, N)
    for a in range(n):
        for b in range(n):
            d = [pts[a][i] - pts[b][i] for i in range(m)]
            k = mp.e ** (-sum(t * t for t in d) / 2)
            G[a * (m + 1), b * (m + 1)] = k
            for i in range(m):
                G[a * (m + 1) + 1 + i, b * (m + 1)] = -d[i] * k
                G[a * (m + 1), b * (m + 1) + 1 + i] = d[i] * k
                for j in range(m):
                    G[a * (m + 1) + 1 + i, b * (m + 1) + 1 + j] = ((1 if i == j else 0) - d[i] * d[j]) * k
    return G


def logdet_pts(pts, m):
    """log det of the covariance matrix; the precision is raised until the Cholesky factorisation succeeds and is stable"""
    old, res = mp.mp.dps, None
    for dps in (300, 900, 2000, 4000):
        mp.mp.dps = dps
        try:
            G = gram(pts, m)
            L = mp.cholesky(G)
            v = 2 * sum(mp.log(L[i, i]) for i in range(G.rows))
        except ValueError:
            continue
        if min(L[i, i] for i in range(G.rows)) ** 2 > mp.mpf(10) ** (-dps + 40):
            res = v
            break
    mp.mp.dps = old
    return res


def dist(x, y):
    return mp.sqrt(sum((a - b) ** 2 for a, b in zip(x, y)))


def conf(kind, k, r, m):
    R = lambda s=1: [mp.mpf(rng.uniform(-1, 1)) * s for _ in range(m)]
    if kind == "uniform":
        return [R(r / math.sqrt(m)) for _ in range(k)]
    if kind == "line":
        return [[mp.mpf(rng.uniform(-1, 1)) * r] + [mp.mpf(0)] * (m - 1) for _ in range(k)]
    if kind == "circle" and m >= 2:
        out = []
        for i in range(k):
            t = mp.mpf(rng.uniform(0, 2 * math.pi))
            out.append([r * mp.cos(t), r * mp.sin(t)] + [mp.mpf(0)] * (m - 2))
        return out
    if kind == "tiny cluster":
        return [R(mp.mpf(10) ** -8) for _ in range(k)]
    if kind == "tiny line":
        return [[mp.mpf(i + rng.random() / 3) * mp.mpf(10) ** -8] + [mp.mpf(0)] * (m - 1) for i in range(k)]
    if kind == "multi-scale":
        out, s = [], mp.mpf(r) / 2
        for i in range(k):
            out.append(R(s))
            s /= rng.choice([2, 5, 30])
        return out
    if kind == "Cantor":
        out = []
        for i in range(k):
            x = [mp.mpf(0)] * m
            for lev in range(12):
                for q in range(m):
                    x[q] += rng.choice([0, 1]) * mp.mpf(r) / m * mp.mpf(10) ** -lev
            out.append([t + mp.mpf(rng.random()) * mp.mpf(10) ** -14 for t in x])
        return out
    return None


def check71():
    print("Lemma 7.1: X = (-1/2 log det Cov - 2(m+1) sum l_r - (m+1) k^2 log(1+k/r^2))/k^2 must stay bounded above (= log C_1)")
    for m in (1, 2, 3):
        worst = {}
        for k in (2, 4, 8, 12) if m < 3 else (2, 4, 8):
            for kind in ("uniform", "line", "circle", "tiny cluster", "tiny line", "multi-scale", "Cantor"):
                pts = conf(kind, k, math.sqrt(k), m)
                if pts is None:
                    continue
                ld = -logdet_pts(pts, m) / 2
                for r in (0.05, 0.5, math.sqrt(k), 10 * math.sqrt(k)):
                    s = sum(mp.log(1 + 3 * r / dist(pts[a], pts[b])) for a in range(k) for b in range(a))
                    X = (ld - 2 * (m + 1) * s - (m + 1) * k * k * mp.log(1 + k / mp.mpf(r) ** 2)) / k ** 2
                    if kind not in worst or X > worst[kind]:
                        worst[kind] = X
        print("  m=%d " % m + "; ".join(f"{a}: {float(b):.2f}" for a, b in worst.items()))
        sys.stdout.flush()


def check72(n_ex=1500):
    """|P(tau)| <= n (|tau|/s)^{n-1} e^{Lam(s+|tau|)} max_{|z|<=s}|P|, P(tau) = divided difference type and random combinations"""
    worst = 0
    mp.mp.dps = 60
    for _ in range(n_ex):
        n = rng.randint(1, 7)
        Lam = rng.choice([0.01, 0.3, 1, 3])
        cl = rng.choice([1, 1e-2, 1e-5])
        c0 = mp.mpc(rng.uniform(-1, 1), rng.uniform(-1, 1)) * Lam / 2
        mu = [c0 + mp.mpc(rng.uniform(-1, 1), rng.uniform(-1, 1)) * Lam / 4 * cl for _ in range(n)]
        A = max(abs(x) for x in mu)
        # coefficients: near worst case, vanish to high order at 0 (divided difference) or random
        if rng.random() < 0.6:
            co = [1 / mp.fprod(mu[i] - mu[j] for j in range(n) if j != i) for i in range(n)]
        else:
            co = [mp.mpc(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
        P = lambda t: mp.fsum(c * mp.e ** (x * t) for c, x in zip(co, mu))
        s = mp.mpf(rng.choice([0.2, 1, 2]))
        t = s * rng.choice([1, 1.5, 3, 10])
        ms = max(abs(P(s * mp.expjpi(2 * mp.mpf(i) / 48))) for i in range(48))
        th = mp.expjpi(2 * rng.random())
        lhs = abs(P(t * th))
        rhs = n * (t / s) ** (n - 1) * mp.e ** (A * (s + t)) * ms
        if ms > 0:
            worst = max(worst, lhs / rhs)
    print("Lemma 7.2: worst ratio lhs/rhs over %d examples: %.4f (max over 48 points of the circle in place of the maximum, so slightly above 1 would not contradict)" % (n_ex, worst))
    mp.mp.dps = 260


def check74():
    """several boxes of different sizes with clustered points: extreme eigenvalues of I+E and det(I+E) against 2^{-n}"""
    print("Lemma 7.4: smallest eigenvalue of I+E, boxes of different radii (m = 1, 2), clustered nodes")
    mp.mp.dps = 120
    for m in (1, 2):
        for L in (1.0, 1.5, 2.0, 3.0, 4.0):
            worst = None
            for rep in range(3):
                radii = [2.0, 1.0, 1.0] if m == 2 else [3.0, 1.0, 1.5]
                cs = [0.0, L * (radii[0] + radii[1]), -L * (radii[0] + radii[2])]
                blocks = []
                for r, c in zip(radii, cs):
                    k = min(int(2 * r * r), 6)
                    sc = rng.choice([1.0, 0.1, 1e-3])
                    base = [mp.mpf(c) + mp.mpf(rng.uniform(-1, 1)) * r] + [mp.mpf(rng.uniform(-1, 1)) * r for _ in range(m - 1)]
                    blocks.append([[b + mp.mpf(rng.uniform(-1, 1)) * r * sc for b in base] for _ in range(k)])
                pts = sum(blocks, [])
                G = gram(pts, m)
                N = G.rows
                # block Cholesky normalisation
                T = mp.matrix(N, N)
                off = 0
                for b in blocks:
                    n = len(b) * (m + 1)
                    Lb = mp.cholesky(G[off:off + n, off:off + n])
                    inv = Lb ** -1
                    for i in range(n):
                        for j in range(n):
                            T[off + i, off + j] = inv[i, j]
                    off += n
                M = T * G * T.T
                ev = mp.eigsy(M, eigvals_only=True)
                lo = min(ev)
                worst = lo if worst is None else min(worst, lo)
            print(f"  m={m} L={L}: {float(worst):.6f}")
            sys.stdout.flush()


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili -- output of density_checks.py (evidence only)")
    check72()
    sys.stdout.flush()
    check74()
    mp.mp.dps = 260
    check71()


def scaling71():
    """growth in k of the constant in Lemma 7.1 (m = 2, r = sqrt(k)): X must stay bounded above"""
    print("Lemma 7.1, m=2, r=sqrt(k): X for growing k")
    for k in (8, 16, 24, 32):
        out = []
        for kind in ("uniform", "line", "circle", "tiny line"):
            pts = conf(kind, k, math.sqrt(k), 2)
            ld = -logdet_pts(pts, 2) / 2
            r = math.sqrt(k)
            s = sum(mp.log(1 + 3 * r / dist(pts[a], pts[b])) for a in range(k) for b in range(a))
            X = (ld - 6 * s - 3 * k * k * mp.log(2)) / k ** 2
            out.append(f"{kind}: {float(X):.2f} (-1/2 log det = {float(ld):.0f}, 6 sum l = {float(6 * s):.0f})")
        print(f"  k={k}: " + "; ".join(out))
        sys.stdout.flush()


if __name__ == "__main__":
    mp.mp.dps = 260
    scaling71()
