# Curated by Paata Ivanisvili
# Hostile audit A of constructor_A.md (N032). Exact (rational) checks of the averaging identities.
#  (a) identity (5.1)/(5.2) of the report;
#  (b) identity (10.2) of the report;
#  (c) dictionary with the randomization lemma of the preprint arXiv:2608.24802 (Lemma 2.4 in v1, Lemma 3.4 in v2):
#      with G = {k : eps_k = -1}:  m_eps f = 2 f_G - f_[m],  n_eps psi = 2 psi_G,  so E L(m_eps f, n_eps psi) IS (10.2),
#      and E[n_eps(x) T(m_eps f)(x)] for x in W_k IS (5.2);
#  (d) the sublinear version of (5.2): |T(g 1_{(3W_k)^c})| <= 2 avg_{G ni k} |T g_G| + |T g_[m]| for T = max_i |T_i|.
# Run: nice -n 10 python3 check_identities.py
import itertools
import random
from fractions import Fraction as F

random.seed(20261222)


def rnd():
    return F(random.randint(-9, 9), random.randint(1, 5))


def apply(T, v):
    return [sum(t * x for t, x in zip(row, v)) for row in T]


def subsets(m):
    for r in range(m + 1):
        for s in itertools.combinations(range(m), r):
            yield frozenset(s)


bad = 0
for trial in range(40):
    m = random.randint(1, 5)
    n = 14
    triple = [random.randint(-1, m - 1) for _ in range(n)]          # triple[x] = i if x in 3W_i, else -1
    inner = [t if t >= 0 and random.random() < 0.6 else -1 for t in triple]  # W_i inside 3W_i
    g = [rnd() for _ in range(n)]
    psi0 = [rnd() if inner[x] >= 0 else F(0) for x in range(n)]     # psi = sum psi_k, psi_k supported in W_k
    T = [[rnd() for _ in range(n)] for _ in range(n)]
    T2 = [[rnd() for _ in range(n)] for _ in range(n)]
    allset = frozenset(range(m))

    def g_G(G):
        return [F(0) if triple[x] in G else g[x] for x in range(n)]

    def psi_G(G):
        return [psi0[x] if inner[x] in G else F(0) for x in range(n)]

    TG = {G: apply(T, g_G(G)) for G in subsets(m)}
    T2G = {G: apply(T2, g_G(G)) for G in subsets(m)}
    for k in range(m):
        gk = [F(0) if triple[x] == k else g[x] for x in range(n)]
        Gk = [G for G in subsets(m) if k in G]
        # (a)
        rhs = [F(2, 2 ** (m - 1)) * sum(g_G(G)[x] for G in Gk) - g_G(allset)[x] for x in range(n)]
        bad += rhs != gk
        lhsT = apply(T, gk)
        rhsT = [F(4, 2 ** m) * sum(TG[G][x] for G in Gk) - TG[allset][x] for x in range(n)]
        bad += lhsT != rhsT
        # (d) sublinear operator S g = max(|T g|, |T2 g|)
        lhsS = [max(abs(a), abs(b)) for a, b in zip(lhsT, apply(T2, gk))]
        rhsS = [F(4, 2 ** m) * sum(max(abs(TG[G][x]), abs(T2G[G][x])) for G in Gk)
                + max(abs(TG[allset][x]), abs(T2G[allset][x])) for x in range(n)]
        bad += any(a > b for a, b in zip(lhsS, rhsS))
    # (b)
    lhs = F(0)
    for k in range(m):
        gk = [F(0) if triple[x] == k else g[x] for x in range(n)]
        lhs += sum(a * b for a, b, i in zip(apply(T, gk), psi0, inner) if i == k)
    rhs = F(4, 2 ** m) * sum(sum(a * b for a, b in zip(TG[G], psi_G(G))) for G in subsets(m)) \
        - sum(a * b for a, b in zip(TG[allset], psi0))
    bad += lhs != rhs
    # (c)
    acc = F(0)
    accx = [F(0)] * n
    for eps in itertools.product([1, -1], repeat=m):
        G = frozenset(k for k in range(m) if eps[k] == -1)
        me = [1 + (eps[triple[x]] if triple[x] >= 0 else 0) for x in range(n)]
        ne = [1 - (eps[inner[x]] if inner[x] >= 0 else 0) for x in range(n)]
        mf = [a * b for a, b in zip(me, g)]
        bad += mf != [2 * a - b for a, b in zip(g_G(G), g_G(allset))]
        npsi = [a * b for a, b in zip(ne, psi0)]
        bad += npsi != [2 * a for a in psi_G(G)]
        Tm = apply(T, mf)
        acc += sum(a * b for a, b in zip(Tm, npsi)) / 2 ** m
        accx = [c + a * b / F(2 ** m) for c, a, b in zip(accx, Tm, ne)]
    bad += acc != lhs
    for x in range(n):
        if inner[x] >= 0:
            gk = [F(0) if triple[y] == inner[x] else g[y] for y in range(n)]
            bad += accx[x] != sum(t * y for t, y in zip(T[x], gk))
print("violations of (a)-(d) in exact arithmetic:", bad, "(expected 0)")
