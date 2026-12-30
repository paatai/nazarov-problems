# Curated by Paata Ivanisvili
# Hostile audit of Theorem L: growth for k blocks of ONE progression, with and without resonance. L^2 upper bound of the sup-norm extremal value:
# sup|p(x)|/sup_E|p| <= K(x)|E|^{1/2}, K(x)^2 = v^* G^{-1} v (Gram matrix on E), 500 to 3000 bit arithmetic. I=[0,1].
# Printed: rate = max_x log(K(x)|E|^{1/2})/(N-k) - log(4/|E|). Since sup_E|p| <= N min|E_i|^{-1/2}||p||_{L^2(E)} (E_i the components), Theorem L allows
# [4(k-1)log(15(N+S)/d) + log 8 (k>1) + log(N(|E|/min|E_i|)^{1/2})]/(N-k), which tends to 0 like log N/N.
import random, math, sys
from multiprocessing import Pool
from flint import arb, acb, acb_mat, ctx
ctx.prec = 500; I_ = acb(0, 1)
def val(A, h, E, xs):
    for pr in (500, 1200, 3000):
        ctx.prec = pr
        try:
            r = val0(A, h, E, xs)
            if r is not None: return r
        except (ZeroDivisionError, ValueError): pass
    return None
def val0(A, h, E, xs):
    n = len(A); d = {}
    for i in A:
        for j in A:
            m = i - j
            if m not in d:
                w = arb(h) * m; d[m] = sum((acb(arb(b) - arb(a)) if m == 0 else ((I_ * w * arb(b)).exp() - (I_ * w * arb(a)).exp()) / (I_ * w)) for a, b in E)
    G = acb_mat([[d[A[i] - A[j]] for j in range(n)] for i in range(n)]).inv(); best = -1e9; L = sum(b - a for a, b in E)
    for x in xs:
        v = [(I_ * arb(h) * m * arb(x)).exp() for m in A]; s = acb(0)
        for i in range(n):
            t = acb(0)
            for j in range(n): t += G[i, j] * v[j]
            s += v[i].conjugate() * t
        m = abs(s)
        if not (float(m.rad()) < 1e-3 * abs(float(m.mid()))): return None      # reject inaccurate balls, go to higher precision
        r = float(m.log().mid()) / 2 + .5 * math.log(L); best = max(best, r)
    return best, L
def job(a):
    N, k, l, seed = a; rng = random.Random(seed * 1000 + N * 10 + k + int(l * 7)); best = None
    for _ in range(5):
        cut = sorted(rng.sample(range(1, N), k - 1)) if k > 1 else []; sz = [b - a for a, b in zip([0] + cut, cut + [N])]; A = []; p = 0
        for s in sz: A += list(range(p, p + s)); p += s + rng.randint(1, 3 * N)
        q = rng.randint(1, 3); c = sorted(rng.random() for _ in range(2 * q)); E = [(c[2 * i], c[2 * i + 1]) for i in range(q)]
        if l > 6.3 and rng.random() < .5:  # E adapted to the period
            P = 2 * math.pi / l; w = rng.uniform(.15, .7) * P; E = [(j * P + P / 2 - w / 2, min(1., j * P + P / 2 + w / 2)) for j in range(int(1 / P) + 1) if j * P + P / 2 - w / 2 < .98]
        if min(b - a for a, b in E) < .02: continue
        V = val(A, l, E, [i / 24 for i in range(25)])
        if V is None or not math.isfinite(V[0]): continue
        r, L = V; d = min(1., L); rate = r / (N - k) - math.log(4 / d); allow = (4 * (k - 1) * math.log(15 * (N + l * (max(A) - min(A))) / d) + math.log(8 if k > 1 else 1) + math.log(N * math.sqrt(L / min(b - a for a, b in E)))) / (N - k)
        if best is None or rate > best[0]: best = (rate, allow, round(d, 3), sz)
    return (N, k, l, best)
if __name__ == "__main__":
    jobs = [(N, k, l, s) for N in (8, 16, 28) for k in (1, 2, 4) for l in (1., 3., 8., 20.) for s in range(int(sys.argv[1]))]
    with Pool(8) as P: R = [r for r in P.map(job, jobs, chunksize=1) if r[3]]
    print("largest (rate of growth) - log(4|I|/|E|) found; Theorem L allows the number in brackets")
    for k in (1, 2, 4):
        for l in (1., 3., 8., 20.):
            print("k=%d h|I|=%4.1f " % (k, l), "; ".join("N=%d: %.3f [%.2f]" % ((N,) + max((r[3] for r in R if r[0] == N and r[1] == k and r[2] == l), key=lambda t: t[0])[:2]) for N in (8, 16, 28)))
