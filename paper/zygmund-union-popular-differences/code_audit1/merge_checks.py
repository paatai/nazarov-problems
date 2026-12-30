# Curated by Paata Ivanisvili
# Merge of the two paper audits: finite checks of the changed places (they prove nothing).
import random, itertools, math
from collections import defaultdict
random.seed(3012)

def mult(X, Y):
    c = defaultdict(int)
    for x in X:
        for y in Y:
            c[x - y] += 1
    return c

def R(S):
    c = mult(S, S); c.pop(0, None)
    return max(c.values(), default=0)

# 1. Remark after Proposition 7.1: A u B in J translates of Gamma; for i <= j only
#    k = s_j - s_i has more than R(Gamma) representations k = l' - l, l in part i, l' in part j.
bad = 0; popular = 0
for _ in range(300):
    J = random.randint(2, 5)
    G = random.sample(range(1, 4000), random.randint(5, 25)); r = max(1, R(G))
    s = random.sample(range(-60, 60), J)
    parts = []; used = set()
    for j in range(J):
        P = [g + s[j] for g in G if g + s[j] not in used and random.random() < .9]
        used |= set(P); parts.append(P)
    for i in range(J):
        for j in range(i, J):
            for k, m in mult(parts[j], parts[i]).items():
                if k != 0 and m > r:
                    popular += 1
                    if k != s[j] - s[i]: bad += 1
print('1. translates: popular differences', popular, ', not equal to s_j - s_i:', bad)

# 2. Proposition 7.2(c)(iv): number of elements of s + Sigma in [1,H], ratios >= 2D+2 only for j >= j0.
worst = 0
for _ in range(400):
    D = random.randint(1, 2); d = random.randint(1, 3); j0 = random.randint(1, 4); H = random.choice([50, 300, 2000])
    N = [random.randint(1, 3)]
    while len(N) < j0 - 1 + 7:
        j = len(N)                       # N[j-1] = N_j is the last one
        N.append(N[-1] + random.randint(1, 3) if j < j0 else (2 * D + 2) * N[-1] + random.randint(0, 5))
    s = random.randint(-H, H); S = set()
    for e in range(d + 1):
        for idx in itertools.combinations(range(len(N)), e):
            for k in itertools.product([x for x in range(-D, D + 1) if x], repeat=e):
                S.add(s + sum(a * N[i] for a, i in zip(k, idx)))
    count = sum(1 for x in S if 1 <= x <= H)
    h = 1 + math.log2((2 * D + 1) * H)
    worst = max(worst, count / ((2 * D + 1) ** j0 * (1 + 2 * D * h) ** d))
print('2. (iv): largest quotient count / bound', round(worst, 4))

# 3. Example of audit 2: D = d = 2, N_j = 2^j - j has ratios >= 2, and N_(j+1) - 2N_j = j - 1.
N = [2 ** j - j for j in range(1, 40)]
print('3. N_j = 2^j - j: ratios >= 2:', all(b >= 2 * a for a, b in zip(N, N[1:])), ', differences 0,1,2,...:', all(N[j] - 2 * N[j - 1] == j - 1 for j in range(1, 39)))

# 4. Issue 1 of audit 1: with empty blocks one cluster A u B with the blocks A, {}, {}, B satisfies the old definition.
A, B = [1, 10, 100], [5, 50, 500]
blocks = [A, [], [], B]
print('4. old definition satisfied by A, {}, {}, B:', all(x < y for i in range(3) for x in blocks[i] for y in blocks[i + 1]), ', A < B:', max(A) < min(B))
