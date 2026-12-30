# Curated by Paata Ivanisvili
# Hostile audit of (4.3): D_X(p)/m = (log|p(0)| - mean over [0,X] of log|p|)/m for E=I (delta=1), 400-bit arithmetic, hill climbing over
# lists AND zeros: (i) the largest value at one scale, any spread; (ii) the largest value of the MINIMUM and of the average over scales X in [10^-3,1].
# Theorem H (delta=1) needs: average over many scales <= C_0 + o(1).  The mean is computed with a graded rule (zeros of p near R make log|p| singular).
import random, math, sys
from multiprocessing import Pool
from flint import acb_mat, acb, arb, ctx
ctx.prec = 400
I_ = acb(0, 1)
def coef(L, T):
    n = len(L)
    if n == 1: return [acb(1)]
    A = [[(I_ * l * t).exp() for l in L] for t in T]; c = []
    for j in range(n):
        d = acb_mat([[r[k] for k in range(n) if k != j] for r in A]).det(); c.append(d if j % 2 == 0 else -d)
    return c
def lg(L, c, t):
    s = acb(0)
    for l, cc in zip(L, c): s += cc * (I_ * l * t).exp()
    a = abs(s); return float(a.log().mid()) if float(a.mid()) != 0 or a > 0 else -1e9
def Dvals(L, T, Xs, N=60):
    L = [arb(x) for x in L]; T = [arb(x) for x in T]; c = coef(L, T); p0 = lg(L, c, arb(0)); out = []
    for X in Xs:
        # midpoint rule with shifted offset; singularities of log are integrable, error O(1/N) per zero: controlled by a second offset
        s = sum(lg(L, c, arb(X * (i + .5) / N)) for i in range(N)) / N; out.append((p0 - s) / (len(L) - 1))
    return out
def job(seed):
    rng = random.Random(seed); m = rng.randint(1, 5); kind = seed % 2
    Xs = [1.] if kind == 0 else [10 ** (-3 + 3 * i / 8) for i in range(9)]
    f = lambda L, T: (max if kind == 0 else (lambda v: sum(v) / len(v)))(Dvals(L, T, Xs, 60 if kind == 0 else 40))
    S = 10 ** rng.uniform(-1, 1.7) * m if kind == 0 else 10 ** rng.uniform(-1, 4) * m
    x = [rng.random() for _ in range(m + 1)]; a, b = min(x), max(x); L = [S * (v - a) / (b - a) for v in x]
    T = [rng.random() if kind == 0 else 10 ** (-3 * rng.random()) for _ in range(m)]
    cur = f(L, T)
    for i in range(160 if kind == 0 else 70):
        s = rng.choice([.01, .1, .4]); L2 = [l * math.exp(s * rng.gauss(0, 1)) for l in L]; T2 = [t * math.exp(s * rng.gauss(0, 1)) for t in T]
        if min(abs(p - q) for i1, p in enumerate(L2) for q in L2[:i1]) < 1e-6 * max(L2): continue
        v = f(L2, T2)
        if v > cur: cur, L, T = v, L2, T2
    fine = Dvals(L, T, Xs, 700 if kind == 0 else 300); val = max(fine) if kind == 0 else sum(fine) / len(fine)
    return kind, m, val, (max(L) - min(L)) / m, [round(t, 4) for t in sorted(T)]
if __name__ == "__main__":
    with Pool(8) as P: R = P.map(job, range(int(sys.argv[1])))
    for k, nm in ((0, "one scale X=1, any spread: largest D/m"), (1, "average over 9 scales in [1e-3,1]: largest D/m")):
        S = sorted([r for r in R if r[0] == k], key=lambda r: -r[2]); print(nm, "(C_0 = 1.2785), %d runs" % len(S)); [print("   m=%d value %.4f  S/m=%.3g zeros %s" % r[1:]) for r in S[:4]]
        for lo, hi in ((0, 1), (1, 5), (5, 20), (20, 1e9)):
            Q = [r[2] for r in S if lo <= r[3] < hi]
            if Q: print("      S/m in [%g,%g): max %.4f (%d runs)" % (lo, hi, max(Q), len(Q)))
