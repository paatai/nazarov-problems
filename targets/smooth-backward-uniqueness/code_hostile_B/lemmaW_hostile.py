"""Hostile checks of Lemma W of constructor_B.md (evidence only).

(W)  m_l * prod_i m_{a_i} * prod_{i != i*} lambda_{a_i}^{1/2} <= m_2^{l-1} * m_j,
     m log-convex, m_0 = m_1 = 1, lambda_k = m_{k+1}/m_k, a a composition of j into l >= 2 parts, i* a maximal part.

Part 1 (exact): integer ratios lambda_0 = 1 <= lambda_1 <= ..., all COMPOSITIONS (ordered tuples) of j <= JEX,
        i* = smallest index of a maximal part (the choice used in Lemma R_M).  Squared form, integer arithmetic:
        m_l^2 prod m_{a_i}^2 prod_{i!=i*} lambda_{a_i} <= m_2^{2(l-1)} m_j^2.
Part 2 (adversarial, float): hill-climbing on nondecreasing increments d (d_0 = 0) to maximize
        max_{j <= J, partitions} [log LHS - log RHS]; Lemma W predicts <= 0.
Part 3 (control): the same search with d NOT required to be nondecreasing; a positive value shows the test can fail.
"""
import itertools
import math
import random


def compositions(j, l):
    for cuts in itertools.combinations(range(1, j), l - 1):
        prev, out = 0, []
        for c in cuts + (j,):
            out.append(c - prev)
            prev = c
        yield out


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield []
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield [p] + rest


def part1(JEX=15):
    rng = random.Random(2026)
    seqs = []
    seqs.append(("analytic lambda=1", [1] * (JEX + 2)))
    seqs.append(("lambda_k=k+1 (m=k!)", [k + 1 for k in range(JEX + 2)]))
    seqs.append(("late kink 1,1,1000,...", [1, 1] + [1000] * JEX))
    seqs.append(("early kink 1,7,7,...", [1] + [7] * (JEX + 1)))
    seqs.append(("staircase 1,1,2,2,3,3", [1 + k // 2 for k in range(JEX + 2)]))
    seqs.append(("squares 1,1,4,9,16", [max(1, k * k) for k in range(JEX + 2)]))
    for t in range(6):
        lam = sorted(rng.randint(1, 50) for _ in range(JEX + 1))
        seqs.append((f"random int #{t}", [1] + lam))
    worst_all = None
    lines = []
    for name, lam in seqs:
        lam = lam[: JEX + 2]
        assert lam[0] == 1 and all(lam[k] <= lam[k + 1] for k in range(len(lam) - 1))
        m = [1]
        for k in range(JEX + 1):
            m.append(m[-1] * lam[k])
        viol = 0
        best = None  # max of LHS^2/RHS^2 as a Fraction-free float of log
        for j in range(2, JEX + 1):
            for l in range(2, j + 1):
                for a in compositions(j, l):
                    istar = a.index(max(a))
                    lhs = m[l] ** 2
                    for x in a:
                        lhs *= m[x] ** 2
                    for i, x in enumerate(a):
                        if i != istar:
                            lhs *= lam[x]
                    rhs = m[2] ** (2 * (l - 1)) * m[j] ** 2
                    if lhs > rhs:
                        viol += 1
                    r = (math.log(lhs) - math.log(rhs)) / 2
                    if best is None or r > best[0]:
                        best = (r, j, tuple(a))
        lines.append(f"  {name:28s} violations={viol}  max log(LHS/RHS)={best[0]:+.6f} at j={best[1]}, a={best[2]}")
        worst_all = best[0] if worst_all is None else max(worst_all, best[0])
    print(f"Part 1 (exact integer arithmetic, all compositions, j <= {JEX}):")
    print("\n".join(lines))
    print(f"  overall max log(LHS/RHS) = {worst_all:+.6f}  (Lemma W: <= 0)")


def score(d, J):
    logm = [0.0]
    for k in range(J + 1):
        logm.append(logm[-1] + d[k])
    worst = -1e300
    for j in range(2, J + 1):
        for p in partitions(j):
            l = len(p)
            if l < 2:
                continue
            lhs = logm[l] + sum(logm[x] for x in p) + 0.5 * sum(d[x] for x in p[1:])
            rhs = (l - 1) * logm[2] + logm[j]
            worst = max(worst, lhs - rhs)
    return worst


def search(J, monotone, trials, steps, seed):
    rng = random.Random(seed)
    best_overall = -1e300
    for _ in range(trials):
        d = sorted(rng.expovariate(1.0) * rng.choice([0.01, 0.3, 3.0]) for _ in range(J + 1))
        d[0] = 0.0
        if not monotone:
            d = [0.0] + [rng.uniform(0, 3) for _ in range(J)]
        cur = score(d, J)
        for _ in range(steps):
            e = list(d)
            k = rng.randrange(1, J + 1)
            e[k] = max(0.0, e[k] + rng.gauss(0, 0.5))
            if monotone:
                e = [0.0] + sorted(e[1:])
            s = score(e, J)
            if s >= cur:
                d, cur = e, s
        best_overall = max(best_overall, cur)
    return best_overall


def main():
    part1()
    J = 14
    b = search(J, True, trials=12, steps=150, seed=7)
    print(f"Part 2 (adversarial hill-climbing, log-convex m, partitions of j <= {J}): best max[log LHS - log RHS] = {b:+.6f} (<= 0 predicted)")
    c = search(J, False, trials=4, steps=60, seed=8)
    print(f"Part 3 (control, increments not monotone, j <= {J}): best max[log LHS - log RHS] = {c:+.6f} (> 0 expected: test is sensitive)")


if __name__ == "__main__":
    main()
