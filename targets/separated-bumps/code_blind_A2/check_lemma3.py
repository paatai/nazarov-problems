"""Curated by Paata Ivanisvili

Two numerical checks for the blind reconstruction A2 (not part of any proof).

 1. Lemma 3 on random trees: the groups S_{m,i}, generations, pairs (Q*,Q') and jumps are computed literally from
    Section 2.1 and Section 3, and max over M, i, tau of  int V_M^tau du_M / [(1 + log(1/tau)/b) u_M(R)]  must be <= 1.
    The trees are 2^-9-thin; many cubes have equal averages, so that generations j+1 with j = 1, 2 occur.
 2. A chain R = P_0 > P_1 > ... > P_n, |P_k| = 4^-k, all mass on P_n, p = 2, v extremal:  LHS/u(R) for
    Phi = t(1+log t)^2 (I = 1: bounded) and Phi = t(1+log t) (I = oo: grows like log n).  This shows that the condition
    I < oo cannot be dropped in Theorem 2, and that the test is sensitive.
"""
import math
import random


def lemma3_trial(rng, n):
    par, size, lev, mass = [-1], [1.0], [], []
    target = [0.0]
    for j in range(1, n):
        q = rng.randrange(max(0, j - 4), j)
        par.append(q)
        size.append(size[q] * 2.0 ** (-10 - rng.random()))          # at most two children count: rescaled below
        s = rng.random()
        target.append(target[q] + (0.0 if s < 0.7 else rng.uniform(0, 14) if s < 0.95 else -rng.uniform(0, 4)))
    kids = [0.0] * n
    for j in range(1, n):
        kids[par[j]] += size[j]
    scale = [1.0] * n
    for j in range(1, n):
        q = par[j]
        scale[j] = scale[q] * min(1.0, 2.0 ** -9 * size[q] / kids[q])
    size = [a * b for a, b in zip(size, scale)]
    for j in range(n):                                               # own mass |Q| 2^target on one level M
        lev.append(int(math.floor(target[j])) + rng.choice((0, 0, 1, 2, 5, 9, 17)))
        mass.append(size[j] * 2.0 ** target[j])
    desc = [[] for _ in range(n)]
    anc = [[] for _ in range(n)]
    for j in range(n):
        q = j
        while q >= 0:
            desc[q].append(j)
            anc[j].append(q)
            q = par[q]
    um = [sum(mass[x] for x in d) for d in desc]
    avg = [a / b for a, b in zip(um, size)]
    mu = [max(avg[q] for q in anc[j]) for j in range(n)]
    m = [math.floor(math.log2(x)) for x in mu]
    i = [m[j] - math.floor(math.log2(avg[j])) for j in range(n)]
    worst, worst_half, pairs, jumps = 0.0, 0.0, 0, 0
    levels = sorted(set(lev))
    uM = {M: [sum(mass[x] for x in d if lev[x] == M) for d in desc] for M in levels}
    chain = [[q for q in anc[j] if (m[q], i[q]) == (m[j], i[j])] for j in range(n)]   # from Q upwards inside its group
    for jj in (1, 2):
        A, b = 2.0 ** (4 * jj), math.log(2.0 ** (4 * jj)) - 1
        P = [(chain[q][-1], q) for q in range(n) if len(chain[q]) == jj + 1]
        pairs += len(P)
        for ii in set(i[q] for _, q in P):
            for M in levels:
                J = [(uM[M][q] / um[q], q) for top, q in P
                     if i[q] == ii and uM[M][q] > 0 and uM[M][q] / um[q] > A * uM[M][top] / um[top]]
                jumps += len(J)
                for tau in set(t for t, _ in J):
                    lhs = sum(uM[M][q] for t, q in J if t >= tau)
                    quot = lhs / ((1 + math.log(1 / tau) / b) * uM[M][0])
                    worst = max(worst, quot)
                    if tau <= 0.5:
                        worst_half = max(worst_half, quot)
    return worst, worst_half, pairs, jumps


def chain(n, d):
    """u = 4^n on P_n, |P_k| = 4^-k, so <u>_{P_k} = 4^k and u(R) = 1.  With t = 4^n/||u||_{P_k}: Phi(t) = 4^{n-k}, and
    r_k = <u>_{P_k}/||u||_{P_k} = t/Phi(t).  Capacity v(P_k) <= |P_k|/||u||_{P_k} = r_k 4^{-2k}.  Greedy choice from inside;
    everything is measured in units of 4^{-2k}, so that nothing overflows."""
    lhs, used = 0.0, 0.0                                             # used = v(P_{k+1}) in units of 4^{-2k}
    for k in range(n, -1, -1):
        target = (n - k) * math.log(4)                               # log Phi(t)
        lo, hi = 0.0, target + 1e-9                                  # log t
        for _ in range(80):
            mid = (lo + hi) / 2
            if mid + d * math.log(1 + mid) <= target:
                lo = mid
            else:
                hi = mid
        r = math.exp(lo - target)
        x = max(0.0, r - used)                                       # v(P_k minus P_{k+1})
        g = (4 - 4.0 ** (-k)) / 3                                    # sum_{l<=k} 4^l in units of 4^k
        lhs += g * g * x
        used = (used + x) / 16
    return lhs


if __name__ == "__main__":
    rng = random.Random(2)
    W, H, P, JJ = 0.0, 0.0, 0, 0
    for t in range(400):
        w, h, pp, jj = lemma3_trial(rng, 60)
        W, H, P, JJ = max(W, w), max(H, h), P + pp, JJ + jj
    print(f"1. Lemma 3 on 400 random trees: {P} pairs, {JJ} jumps; largest quotient lhs/rhs minus 1 = {W - 1:.1e} (must be <= 0;"
          f" equality is possible for tau = 1); largest quotient for tau <= 1/2: {H:.4f}")
    print("2. chain, LHS/u(R):")
    for d in (2, 1):
        print(f"   Phi = t(1+log t)^{d}:  " + "  ".join(f"n={n}: {chain(n, d):.3f}" for n in (4, 16, 64, 256, 1024, 4096)))
