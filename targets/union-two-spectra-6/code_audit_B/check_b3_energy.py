# Curated by Paata Ivanisvili
# Tests for the supplement (Section 5 of the audit): A a B_3-set, B arbitrary.
# (i)  every z not in A has at most two a in A with z-a in A-A;
# (ii) S = sum_b t(b) <= 4 n^2/l^2 + n and X_l = sum_{l<=nu_r<2l} nu_r^2 <= 8 n^2/l + 2 l n for all l>=2.
# For comparison the same quantities for the B_2-sets (not B_3) of the F_p^3 example of the sheet, item (xix).
import random, itertools
from collections import Counter, defaultdict

random.seed(7)


def is_Bh(S, h):
    seen = set()
    for t in itertools.combinations_with_replacement(sorted(S), h):
        s = sum(t)
        if s in seen:
            return False
        seen.add(s)
    return True


def greedy_random_Bh(h, n, M):
    S = []
    while len(S) < n:
        x = random.randrange(M)
        if x in S:
            continue
        if is_Bh(S + [x], h):
            S.append(x)
    return S


def max_partners(A):
    A = list(A); As = set(A)
    D = {a - b for a in A for b in A if a != b}
    cnt = Counter()
    for a in A:
        for d in D:
            z = a + d
            if z not in As:
                cnt[z] += 1          # each a counted once per z, because d = z-a is determined
    return max(cnt.values())


def energy_classes(A, B, sub=lambda x, y: x - y):
    nu = Counter(sub(a, b) for a in A for b in B)
    n = max(len(A), len(B))
    worst = 0.0
    l = 2
    while l <= n:
        rs = [v for v in nu.values() if l <= v < 2 * l]
        S = sum(rs); X = sum(v * v for v in rs)
        worst = max(worst, S / (4 * n * n / l ** 2 + n), X / (8 * n * n / l + 2 * l * n))
        l += 1
    tot = {}
    for K in (2, 3, 4, 6, 8, 12):
        tot[K] = sum(v * v for v in nu.values() if K <= v <= n / K) / n ** 2
    return worst, tot


print("(i) B_3-sets, max number of a in A with z-a in A-A, z not in A:",
      max(max_partners(greedy_random_Bh(3, 12, 6000)) for _ in range(30)))
print("    B_2-sets:", max(max_partners(greedy_random_Bh(2, 14, 500)) for _ in range(30)))

# (ii) adversarial B for a B_3-set A: unions of many translates A'-r (B need not be a B_2-set in the counting lemma)
w = 0
for _ in range(200):
    A = greedy_random_Bh(3, 14, 12000)
    B = set()
    for _ in range(random.randint(1, 6)):
        r = random.randint(-3000, 3000)
        B |= {a - r for a in A if random.random() < 0.9}
    if random.random() < 0.5:
        s = random.randint(-3000, 3000); B |= {s - a for a in A}
    B = random.sample(sorted(B), min(len(B), random.randint(8, 60)))
    w = max(w, energy_classes(A, B)[0])
print("(ii) B_3-sets with adversarial B: max ratio to the bounds:", round(w, 3), "(must be <= 1)")

# comparison: V_l={(s,ls,ls^2)}+e_l, U_l={(-t,lt,lt^2)}+e_l in F_p^3 x Z^(p-1) (B_2-sets, not B_3): grids of positive energy
for p in (5, 7, 11, 13):
    A = [(s, l * s % p, l * s * s % p, l) for l in range(1, p) for s in range(p)]
    B = [(-t % p, l * t % p, l * t * t % p, l) for l in range(1, p) for t in range(p)]
    def sub(x, y):
        lab = (0, 0) if x[3] == y[3] else (x[3], y[3])      # e_l - e_m, zero if l = m
        return tuple((x[i] - y[i]) % p for i in range(3)) + lab
    RA = max(Counter(sub(a, b) for a in A for b in A if a != b).values())
    RB = max(Counter(sub(a, b) for a in B for b in B if a != b).values())
    fr = energy_classes(A, B, sub)[1]
    print("    F_%d^3 example: R(A)=%d, R(B)=%d, energy fractions" % (p, RA, RB), {k: round(v, 3) for k, v in fr.items()})
