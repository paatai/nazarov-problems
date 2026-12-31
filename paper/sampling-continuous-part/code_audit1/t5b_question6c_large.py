# Curated by Paata Ivanisvili
# Section 6 (c), second search: larger n and structured sets of frequencies (products of
# arithmetic progressions, progressions with one term moved, squares, powers of 2, random
# sets), all measurable sets A of measure gamma, alternating minimization as in
# t5_question6c.py.  Stops after a fixed time.
import sys, time
import numpy as np
from t5_question6c import altmin, arcvalue
import t5_question6c as t5

seed = int(sys.argv[1]); limit = float(sys.argv[2])
rng = np.random.default_rng(1000 + seed)
t5.rng = rng
t0 = time.time()


def sets(n):
    out = []
    for n1 in range(2, n):
        if n % n1 == 0:
            n2 = n // n1
            for M in (n1 + 1, 2 * n1 + 1, 5 * n1 + 2):
                out.append(("product %dx%d step %d" % (n1, n2, M), sorted(a + M * b for a in range(n1) for b in range(n2))))
    ap = list(range(n))
    for k in (0, n // 2, n - 1):
        L = [x for x in ap if x != k] + [n]
        if len(set(L)) == n:
            out.append(("progression, term %d moved" % k, sorted(L)))
    out.append(("squares", [k * k for k in range(n)]))
    if n <= 9:
        out.append(("powers of 2", [2 ** k for k in range(n)]))
    for _ in range(4):
        D = int(rng.integers(n + 1, 5 * n))
        out.append(("random", sorted(rng.choice(D + 1, n, replace=False).tolist())))
    return out


stat = {}
count = 0
while time.time() - t0 < limit:
    n = int(rng.choice([7, 8, 9, 10, 12]))
    for name, L in sets(n):
        if time.time() - t0 > limit:
            break
        L = np.array(L) - min(L)
        g = np.gcd.reduce(L)
        L = L // max(g, 1)
        if L.max() == n - 1:
            continue
        gamma = float(rng.choice([0.3, 0.5, 0.7, 0.8, 0.9, 0.95]))
        G = 2048 if L.max() < 200 else 4096
        a = arcvalue(n, gamma, G)
        if a < 1e-10:
            continue
        q, A = altmin(L, gamma, 6, G)
        bound = 0.5 * (1 + 1 / np.tan(np.pi * gamma / 4) ** (2 * n))
        count += 1
        key = n
        r, s = q / a, 1 / q / bound
        old = stat.get(key, (9e9, None, 0, None))
        if r < old[0]:
            old = (r, (name, gamma), old[2], old[3])
        if s > old[2]:
            old = (old[0], old[1], s, (name, gamma))
        stat[key] = old
print("seed", seed, " pairs (Lam, gamma) tested:", count)
for n in sorted(stat):
    r, w, s, w2 = stat[n]
    print("  n = %d  smallest quotient/(quotient for consecutive integers and an arc) = %.4f %s ; largest constant/bound = %.4f %s" % (n, r, w, s, w2))
