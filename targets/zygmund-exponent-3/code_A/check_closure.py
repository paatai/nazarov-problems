# Curated by Paata Ivanisvili
"""Combinatorial check of Claim 0 and of the stages in the proof of Proposition 4: for random arc-sets and random
thin Cantor sets F, fill theta-thin gaps one at a time in random order (theta <= eps/8); the final set must be the
closure computed round by round, and every stage must add at most eps times the measure of its first set."""
import numpy as np
src = open(__file__.replace('check_closure.py', 'check_lemma1.py')).read().split("cnt = cl = 0")[0]
ns = {}
exec(src, ns)
norm, gaps, closure, measure = ns['norm'], ns['gaps'], ns['closure'], ns['measure']
rng = np.random.default_rng(8)


def cantor(J, rho, L):
    pieces = [(0.0, L)]
    for _ in range(J):
        nxt = []
        for a, l in pieces:
            g = rho * l
            c = a + (0.2 + 0.6 * rng.random()) * (l - g)
            nxt += [(a, c - a), (c + g, a + l - c - g)]
        pieces = nxt
    return norm(pieces)


def same(A, B, tol=1e-9):
    if A is None or B is None:
        return A is None and B is None
    return len(A) == len(B) and all(abs(a - c) < tol and abs(l - m) < tol for (a, l), (c, m) in zip(A, B))


stages = orders = 0
worst = 0.0
for t in range(4000):
    eps = rng.choice([1.0, 0.3, 0.1])
    th = min(1 / 16, eps / 8) * rng.random()
    if t % 2:
        F = cantor(int(rng.integers(1, 7)), th * (0.1 + rng.random()), rng.random() * 0.9)
    else:
        F = norm([(rng.random(), 1e-9 + rng.random() ** 3 * rng.choice([0.01, 0.1])) for _ in range(int(rng.integers(2, 12)))])
    if F is None:
        continue
    K = closure(F, th)
    H = F
    start = measure(F)
    while True:
        thin = [(g, i, j) for g, i, j in gaps(H) if g <= th * (H[i][1] + H[j][1])]
        if not thin:
            break
        g, i, j = thin[rng.integers(len(thin))]
        H = norm([(a, l) for a, l in H] + [(H[i][0] + H[i][1], g)])
        m = measure(H)
        if m >= (1 + eps / 2) * start or H is None or not [1 for q, i, j in gaps(H) if q <= th * (H[i][1] + H[j][1])]:
            stages += 1
            worst = max(worst, (m - start) / (eps * start))
            start = m
        if H is None:
            break
    assert same(H, K), (F, th, H, K)
    orders += 1
print(f"{orders} sets: one-at-a-time filling in random order always ends at the closure")
print(f"{stages} stages: largest |H_(j+1) minus H_j| / (eps |H_j|) = {worst:.4f} (claimed <= 1)")
assert worst <= 1
print("all assertions hold")
