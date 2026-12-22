# Curated by Paata Ivanisvili
# Hostile audit: Proposition 7 of supplement_A.md on simulated random sets A_n. The chains are built exactly as in the proof;
# every relation R_j is checked (sum 0, l^1-norm <= 8, support in S), the telescoping identity (7.1) is checked, and
# r_8^S(X) <= 2 is computed exactly over the rationals from the relations R_j and (7.1).
import math, random
import numpy as np, sympy as sp
random.seed(3); rng = np.random.default_rng(3)


def disjoint_pairs(A_set, D, n):
    """the disjoint family {t, t+D} of the proof, restricted to pairs inside A"""
    out = []
    if D <= n // 4:
        j = 0
        while (2 * j + 2) * D <= n:
            for t in range(2 * j * D + 1, (2 * j + 1) * D + 1):
                if t in A_set and t + D in A_set:
                    out.append((t, t + D))
            j += 1
    else:
        for t in range(1, min(D, n - D) + 1):
            if t in A_set and t + D in A_set:
                out.append((t, t + D))
    return out


for n, p, k in [(20000, 0.75, 3), (100000, 0.7, 4), (100000, 0.8, 6)]:
    N = int(n ** p)
    A = set(int(x) for x in rng.choice(np.arange(1, n + 1), N, replace=False))
    tau = next(t for t in range(1, n // 2) if t in A and t + 1 in A)
    xs = sorted(random.sample([a for a in A if a > n // 2], k))
    X = [tau, tau + 1] + xs
    S, used, rels = list(X), set(X), []
    for x in xs:
        m = x - tau
        J = m.bit_length() - 1
        D = [m >> (J - j) for j in range(J + 1)]
        assert D[0] == 1 and D[J] == m
        pairs = {0: (tau, tau + 1), J: (tau, x)}
        for j in range(1, J):
            fam = disjoint_pairs(A, D[j], n)
            free = [q for q in fam if q[0] not in used and q[1] not in used]
            assert free, 'no free pair: n too small for the asymptotic claim'
            q = free[0]
            pairs[j] = q
            used.update(q)
            S.extend(q)
        for j in range(J):
            R = {}
            for a, c in [(pairs[j + 1][1], 1), (pairs[j + 1][0], -1), (pairs[j][1], -2), (pairs[j][0], 2),
                         (tau + 1, -(D[j + 1] - 2 * D[j])), (tau, D[j + 1] - 2 * D[j])]:
                R[a] = R.get(a, 0) + c
            assert sum(c * a for a, c in R.items()) == 0
            assert sum(abs(c) for c in R.values()) <= 8 and set(R) <= set(S)
            rels.append(R)
        # telescoping: sum_j 2^{J-1-j} R_j = (e_x - e_tau) - m (e_{tau+1} - e_tau)
        tot = {}
        for j in range(J):
            for a, c in rels[len(rels) - J + j].items():
                tot[a] = tot.get(a, 0) + c * 2 ** (J - 1 - j)
        tot = {a: c for a, c in tot.items() if c}
        want = {}
        for a, c in [(x, 1), (tau, -1), (tau + 1, -m), (tau, m)]:
            want[a] = want.get(a, 0) + c
        assert tot == {a: c for a, c in want.items() if c}
    S = sorted(set(S))
    idx = {a: i for i, a in enumerate(S)}
    V = sp.zeros(k, len(X))                      # the vectors (7.1), supported in X
    xi = {a: i for i, a in enumerate(X)}
    for r, x in enumerate(xs):
        V[r, xi[x]] += 1
        V[r, xi[tau]] += (x - tau) - 1
        V[r, xi[tau + 1]] -= x - tau
    rk = V.rank()
    print(f'n = {n}, p = {p}, N = {N}, k = {k}: |S| = {len(S)} <= {(k + 2) * (2 * math.log2(n) + 1):.0f}; '
          f'{len(rels)} relations of length <= 8 in Lambda(S); dim(W_8(S) cap Q^X) >= {rk}, so r_8^S(X) <= {len(X) - rk}')
