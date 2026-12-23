# Curated by Paata Ivanisvili
# Proposition 2 of constructor_A2.md, checked with ball arithmetic (python-flint, 120 bits).
# Written before the constructor's program was opened.
#
# The scheme is different from the one in the text. The law nu_s is an exponential family in
# theta = log s <= 0 with the statistic Y = D(x)+D(x'). For
#     F(theta) = (d/2) H(nu) - (d-1) H(mu)
# one has   dH(nu)/dtheta = -theta Var(Y),   dH(mu)/dtheta = -Cov(Y, log mu(x)).
# On an interval with midpoint c and radius r:  F >= F(c) - r sup |F'|, and F' is enclosed on the
# whole interval with ball arithmetic. Range: theta in [-20, 0]; the rest by the elementary bound tail().
# The counts N_ij are found by listing all pairs (x, x'), not from a formula.
import itertools, sys, time
from fractions import Fraction
from flint import arb, ctx
ctx.prec = 120

def types(m, k):
    """classes of [k]^m under permutations of colours and coordinates: size, D, pair counts"""
    def typ(x):
        c = {}
        for a in x: c[a] = c.get(a, 0) + 1
        return tuple(sorted(c.values(), reverse=True))
    D = lambda x: sum(1 for i in range(m) for j in range(i) if x[i] != x[j])
    X = list(itertools.product(range(k), repeat=m))
    T = sorted({typ(x) for x in X}, reverse=True)
    size = [0] * len(T); dist = [None] * len(T)
    for x in X:
        i = T.index(typ(x)); size[i] += 1
        assert dist[i] in (None, D(x)); dist[i] = D(x)
    # the number of allowed x' of each type must be constant on the types (uniformity of mu inside a type)
    row = [None] * len(T)
    idx = {x: T.index(typ(x)) for x in X}
    for x in X:
        r = [0] * len(T)
        for y in itertools.product(*[[c for c in range(k) if c != a] for a in x]): r[idx[y]] += 1
        i = idx[x]
        assert row[i] in (None, r), "not uniform inside a type"
        row[i] = r
    N = [[size[i] * row[i][j] for j in range(len(T))] for i in range(len(T))]
    assert all(N[i][j] == N[j][i] for i in range(len(T)) for j in range(len(T)))
    assert sum(map(sum, N)) == (k * (k - 1)) ** m
    return T, size, dist, N

def F_and_derivative(theta, d, size, dist, N):
    n = len(size)
    w = [[arb(N[i][j]) * (theta * (dist[i] + dist[j])).exp() for j in range(n)] for i in range(n)]
    Z = sum((w[i][j] for i in range(n) for j in range(n)), arb(0))
    mu = [sum(w[i], arb(0)) / Z for i in range(n)]
    lg = [(mu[i] / size[i]).log() for i in range(n)]
    EY = 2 * sum((mu[i] * dist[i] for i in range(n)), arb(0))
    # conditional mean of Y given the type of x
    cond = [sum((w[i][j] * (dist[i] + dist[j]) for j in range(n)), arb(0)) / sum(w[i], arb(0)) for i in range(n)]
    Hnu = Z.log() - theta * EY
    Hmu = -sum((mu[i] * lg[i] for i in range(n)), arb(0))
    F = arb(d) / 2 * Hnu - (d - 1) * Hmu
    var = sum((w[i][j] / Z * (dist[i] + dist[j] - EY) ** 2 for i in range(n) for j in range(n)), arb(0))
    cov = sum((mu[i] * (cond[i] - EY) * lg[i] for i in range(n)), arb(0))
    dF = arb(d) / 2 * (-theta * var) + (d - 1) * cov
    overlap = 1 - 2 * sum((mu[i] * dist[i] for i in range(n)), arb(0)) / (MM * (MM - 1))
    return F, dF, overlap

def tail(theta0, d, k, size, dist, N):
    """lower bound of F for all theta <= theta0"""
    s0 = arb(theta0).exp(); n = len(size)
    q = [sum((arb(N[i][j]) * s0 ** (dist[i] + dist[j]) for j in range(n)), arb(0)) / N[0][0] for i in range(n)]
    up = arb(k).log()
    for i in range(1, n):
        assert q[i] < arb(1) / 3
        up += -q[i] * q[i].log() + q[i] * arb(size[i]).log() + q[i]
    return arb(d) / 2 * arb(N[0][0]).log() - (d - 1) * up

if __name__ == '__main__':
    TH = -20
    for (d, k) in [(5, 3), (8, 4), (9, 4), (11, 5), (12, 5), (13, 5)]:
        for MM in (2, 3):
            t0 = time.time()
            T, size, dist, N = types(MM, k)
            c1 = arb(k).log() + arb(d) / 2 * (1 - arb(1) / k).log()
            assert c1 > 0
            target = c1 / 2
            assert tail(TH, d, k, size, dist, N) > target
            stack = [(Fraction(TH), Fraction(0))]; cells = 0; low = None; where = None
            while stack:
                a, b = stack.pop(); c, r = (a + b) / 2, (b - a) / 2
                ball = arb(arb(c.numerator) / c.denominator, arb(r.numerator) / r.denominator * (1 + arb(2) ** -60))
                mid = arb(c.numerator) / c.denominator
                F, _, _ = F_and_derivative(mid, d, size, dist, N)
                _, dF, _ = F_and_derivative(ball, d, size, dist, N)
                bound = F - (arb(r.numerator) / r.denominator) * abs(dF)
                if bound > target:
                    cells += 1
                    v = float(F.mid())
                    if low is None or v < low: low, where = v, float(c)
                else:
                    if r < Fraction(1, 10 ** 7): print('FAIL', d, k, MM, float(c)); sys.exit(1)
                    stack += [(a, c), (c, b)]
            _, _, o1 = F_and_derivative(arb(0), d, size, dist, N)
            print(f"(d,k)=({d},{k}) m={MM}: types {T} sizes {size} D {dist}; verified F >= c/2 = {float(target):.6f} on (0,1]; "
                  f"{cells} cells; smallest midpoint value {low:.6f} at theta={where:.3f}; c={float(c1):.6f}; "
                  f"overlap at s=1: {float(o1):.6f}; {time.time()-t0:.1f}s", flush=True)
