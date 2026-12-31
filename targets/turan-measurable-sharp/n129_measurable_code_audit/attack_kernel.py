# Curated by Paata Ivanisvili
"""Hostile audit A of N129 (measurable sets): second numerical attack, larger N, E a union of m intervals.

For fixed frequencies Lambda (N+1 reals), E in I = [0,1] and x in I
    sup |p(x)|^2 / ((1/|E|) int_E |p|^2) = |E| v* G^{-1} v,   G = (int_E e^{i(l-m)t} dt),  v = (e^{i l x}).
So  A2(Lambda,E) = |E| * (|E| sup_x v*G^{-1}v)^{1/(2N)}  is, up to factors N^{O(1/N)}, the constant A in sup_I|p| <= (A|I|/|E|)^N sup_E|p| for this pair.
(sup_E|p| >= L2-mean, and sup_E|p| <= C N^2 ... for the extremal sets; the N-th root removes the difference.)
Hill climb over Lambda and over the positions and lengths of the m intervals, |E| = delta fixed.  Ball/high precision arithmetic of python-flint.
Compared with the polynomial value: sum_{k<=N}(2k+1)P_k(2/delta-1)^2 (one interval at the end of I, all frequencies equal).
"""
import sys
import math
import random
from flint import acb, acb_mat, arb, ctx

ctx.prec = 700
GAP = 1e-6      # smallest admitted distance of two frequencies (raised to 1e-3 together with 2000 bits for N >= 10)


def kernel(lam, E, x):
    n = len(lam)
    G = [[None] * n for _ in range(n)]
    ex = [[(acb(0, l * arb(a))).exp() for (a, b) in E for a in (a, b)] for l in [arb(l) for l in lam]]
    for i in range(n):
        for j in range(n):
            if i == j:
                G[i][j] = acb(sum((arb(b) - arb(a) for a, b in E), arb(0)))
            else:
                w = arb(lam[i]) - arb(lam[j])
                s = acb(0)
                for k in range(len(E)):
                    s += ex[i][2 * k + 1] * ex[j][2 * k + 1].conjugate() - ex[i][2 * k] * ex[j][2 * k].conjugate()
                G[i][j] = s / acb(0, w)
    M = acb_mat(G)
    v = acb_mat([[(acb(0, arb(l) * arb(x))).exp()] for l in lam])
    try:
        w = M.solve(v)
    except ZeroDivisionError:
        return None
    s = acb(0)
    for i in range(n):
        s += v[i, 0].conjugate() * w[i, 0]
    r = s.real
    if not (r > 0):
        return None
    return float(r.log())


def true_value(lam, E, x, delta, M=6000):
    """for the extremal function p = K_E(., x): delta * (sup_I|p| / q_delta(p))^{1/N}, q_delta = level with |{|p| <= q_delta}| = delta (grid of midpoints,
    refined near E).  This is a rigorous kind of lower bound for the constant A of sums with these frequencies (up to the grid error)."""
    n = len(lam)
    N = n - 1
    G = [[None] * n for _ in range(n)]
    ex = [[(acb(0, l * arb(a))).exp() for (a, b) in E for a in (a, b)] for l in [arb(l) for l in lam]]
    for i in range(n):
        for j in range(n):
            if i == j:
                G[i][j] = acb(sum((arb(b) - arb(a) for a, b in E), arb(0)))
            else:
                w = arb(lam[i]) - arb(lam[j])
                s = acb(0)
                for k in range(len(E)):
                    s += ex[i][2 * k + 1] * ex[j][2 * k + 1].conjugate() - ex[i][2 * k] * ex[j][2 * k].conjugate()
                G[i][j] = s / acb(0, w)
    v = acb_mat([[(acb(0, arb(l) * arb(x))).exp()] for l in lam])
    c = acb_mat(G).solve(v)
    # nodes: uniform midpoints on I and a finer uniform grid in the neighbourhood of E
    pts = [((k + 0.5) / M, 1.0 / M) for k in range(M)]
    logs = []
    zs = [acb(0, arb(l) / M).exp() for l in lam]
    cur = [c[i, 0].conjugate() * acb(0, arb(lam[i]) * arb(0.5) / M).exp() for i in range(n)]
    for k in range(M):
        t = acb(0)
        for i in range(n):
            t += cur[i]
            cur[i] *= zs[i]
        a = abs(t)
        logs.append(float(a.log()) if a > 0 else -1e9)
    mx = max(logs)
    logs.sort()
    pos = delta * M - 0.5
    i0 = int(pos)
    q = logs[i0] + (pos - i0) * (logs[i0 + 1] - logs[i0])
    return delta * math.exp((mx - q) / N)


def polyvalue(N, delta):
    X = 2 / delta - 1
    p0, p1 = 1.0, X
    s = 1.0 + 3 * X * X
    for k in range(1, N):
        p0, p1 = p1, ((2 * k + 1) * X * p1 - k * p0) / (k + 1)
        s += (2 * k + 3) * p1 * p1
    return math.log(s / delta)


def sets(pos, wts, delta):
    # m intervals inside [0,1] with total length delta; pos in (0,1) are normalised gaps
    m = len(wts)
    W = [w / sum(wts) * delta for w in wts]
    g = [p / sum(pos) * (1 - delta) for p in pos]   # m + 1 gaps
    E, t = [], g[0]
    for k in range(m):
        E.append((t, t + W[k]))
        t += W[k] + g[k + 1]
    return E


def climb(N, delta, m, fam, rnd, steps, Smin=0.0):
    if fam == 'small':
        lam = [rnd.uniform(0, 3) for _ in range(N + 1)]
    elif fam == 'progression':
        st = math.exp(rnd.uniform(math.log(0.5), math.log(25)))
        lam = [st * j * (1 + 0.01 * rnd.gauss(0, 1)) for j in range(N + 1)]
    elif fam == 'clusters':
        S = math.exp(rnd.uniform(math.log(5), math.log(400)))
        c = rnd.choice([2, 3])
        lam = [S * (j % c) + 3 * rnd.random() for j in range(N + 1)]
    else:
        S = math.exp(rnd.uniform(math.log(5), math.log(400)))
        lam = [S * rnd.random() for _ in range(N + 1)]
    pos = [rnd.random() + 1e-3 for _ in range(m + 1)]
    if rnd.random() < 0.7:
        pos[0] = 1e-6
    wts = [rnd.uniform(0.3, 1) for _ in range(m)]
    x = 1.0

    def val(lam, pos, wts, x):
        # avoid coinciding frequencies
        ls = sorted(lam)
        if min(b - a for a, b in zip(ls, ls[1:])) < GAP or ls[-1] - ls[0] < Smin:
            return None
        return kernel(lam, sets(pos, wts, delta), x)
    if max(lam) - min(lam) < Smin:
        f = 1.02 * Smin / (max(lam) - min(lam))
        lam = [l * f for l in lam]
    cur = val(lam, pos, wts, x)
    if cur is None:
        return None
    sig, fail = 0.3, 0
    for _ in range(steps):
        l2, p2, w2, x2 = lam[:], pos[:], wts[:], x
        r = rnd.random()
        if r < 0.45:
            j = rnd.randrange(N + 1)
            l2[j] += sig * rnd.gauss(0, 1) * rnd.choice([1.0, 1 + abs(l2[j] - l2[0])])
        elif r < 0.6:
            f = math.exp(sig * rnd.gauss(0, 1))
            l2 = [l * f for l in l2]
        elif r < 0.8:
            k = rnd.randrange(m + 1)
            p2[k] *= math.exp(sig * 2 * rnd.gauss(0, 1))
        elif r < 0.92:
            k = rnd.randrange(m)
            w2[k] *= math.exp(sig * rnd.gauss(0, 1))
        else:
            x2 = min(1.0, max(0.0, x + sig * rnd.gauss(0, 0.5))) if rnd.random() < 0.7 else rnd.choice([0.0, 1.0])
        v = val(l2, p2, w2, x2)
        if v is not None and v > cur:
            cur, lam, pos, wts, x, fail = v, l2, p2, w2, x2, 0
        else:
            fail += 1
            if fail > 30:
                sig *= 0.7
                fail = 0
                if sig < 1e-3:
                    sig = 0.3
    return cur, lam, sets(pos, wts, delta), x


def main():
    N, delta, m, seed, starts, steps = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    Smin = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
    if N >= 10:
        global GAP
        ctx.prec = 2000
        GAP = 1e-3
    rnd = random.Random(seed)
    pv = polyvalue(N, delta)
    A = lambda lk: delta * math.exp((lk + math.log(delta)) / (2 * N))
    T = delta * math.exp(math.log(math.cosh(N * math.acosh(2 / delta - 1))) / N)
    print('N=%d delta=%g m=%d Smin=%g  polynomials: A2 = %.5f, sup-norm value delta*T_N(2/delta-1)^(1/N) = %.5f, limit 4*2^(-1/N) = %.5f' % (N, delta, m, Smin, A(pv), T, 4 * 2 ** (-1.0 / N)))
    for fam in ('small', 'progression', 'clusters', 'uniform'):
        best = None
        for _ in range(starts):
            r = climb(N, delta, m, fam, rnd, steps, Smin)
            if r and (best is None or r[0] > best[0]):
                best = r
        if best is None:
            continue
        lk, lam, E, x = best
        l0 = min(lam)
        print('  %-12s A2 = %.5f  A(true sublevel set) = %.5f  K/K_poly = %.4g  x = %.3f  spread = %.4g  E = %s  lam-min = %s' % (
            fam, A(lk), true_value(lam, E, x, delta), math.exp(min(lk - pv, 50)), x, max(lam) - l0,
            ' '.join('[%.3f,%.3f]' % e for e in E), ' '.join('%.3g' % (l - l0) for l in sorted(lam))))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
