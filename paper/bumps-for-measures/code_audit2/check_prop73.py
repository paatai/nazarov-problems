# Sanity check of Proposition 7.3 (testing inequality) and of the function psi~ in the proof of Proposition 7.1(b).
# Finite trees of cubes: each node Q has |Q|, mu(Q), nu(Q); the children are disjoint and cover at most half of Q (sparse).
# nu is chosen as large as the condition <mu>^{p-1} <nu> psi(<mu>) <= 1 on the cubes of the family allows (top down).
# Reported: the largest value of  LHS / (H_psi * M_1 * mu(R))  over random trees.  Evidence only, not a proof.
import random, math
random.seed(20261222)
EPS = 0.05
psi = lambda t: (1 + abs(math.log2(t))) ** (1 + EPS)
H = 1 + 2 * (sum((1 + k) ** (-1 - EPS) for k in range(1, 20000)) + 20000 ** (-EPS) / EPS)
NODES = 400

def tree(depth, mode):
    """list of nodes [vol, mu, children, nu], root first, children after parents"""
    T = [[1.0, 2.0 ** random.uniform(-40, 40), [], 0.0]]; i = 0; lev = {0: 0}
    while i < len(T):
        vol, mu, kids, _ = T[i]
        if lev[i] < depth and len(T) < NODES and mu > 1e-60 and vol > 1e-60:
            m = random.choice([1, 1, 1, 1, 2, 3]) if depth < 20 else (1 if random.random() < .93 else 2)
            frac = 0.5 if random.random() < .5 else 0.5 * random.random()
            v = vol * frac / m
            if mode == 'fast': v *= 2.0 ** (-random.choice([0, 1, 3]))
            keep = {'dense': random.uniform(.6, 1), 'thin': random.uniform(.05, .6), 'fast': random.uniform(.5, 1), 'const': frac * random.uniform(.8, 1)}[mode]
            w = [random.random() + .05 for _ in range(m)]; s = sum(w)
            for x in w:
                kids.append(len(T)); lev[len(T)] = lev[i] + 1; T.append([v, mu * keep * x / s, [], 0.0])
        i += 1
    return T

def ratio(T, p):
    cap = [q[0] / ((q[1] / q[0]) ** (p - 1) * psi(q[1] / q[0])) for q in T]
    acc = [0.0] * len(T); T[0][3] = cap[0]; L = 0.0; M = 0.0
    for i, q in enumerate(T):
        a = q[1] / q[0]; acc[i] += a
        s = sum(cap[k] for k in q[2]); f = 1.0 if s <= q[3] else q[3] / s
        for k in q[2]: T[k][3] = cap[k] * f; acc[k] = acc[i]
        L += max(q[3] - min(s, q[3]), 0.0) * acc[i] ** p
        M = max(M, a ** (p - 1) * q[3] / q[0] * psi(a))
    return L / (H * M * T[0][1])

for p in (1.1, 1.5, 2.0, 3.0, 4.0):
    best = max(ratio(tree(random.choice([4, 10, 30, 80]), mode), p) for mode in ('dense', 'thin', 'fast', 'const') for _ in range(400))
    print('p = %.1f   largest ratio %.4f   (ratio)^(1/p) %.4f' % (p, best, best ** (1 / p)), flush=True)

bad = n = 0
for it in range(200000):
    p = random.uniform(1.02, 2); r = 1 / (p - 1); M = 2 ** random.uniform(0, 8); la = random.uniform(-60, 60)
    lb = math.log2(M) - (p - 1) * la - math.log2(psi(2.0 ** la)) + (0 if random.random() < .5 else math.log2(random.random() + 1e-12))
    lpsi = lambda e: (1 + EPS) * math.log2(1 + abs(e))          # log2 psi(2^e)
    if lb > math.log2(M): lt = lpsi(r * (math.log2(M) - lb))
    elif lb >= 0: lt = 0.0
    else: lt = min(lpsi(-lb * r / 2), -lb * r / 2)
    n += 1; bad += (r * lb + la + lt > r * math.log2(M) + 1e-9)
print('psi~: %d samples, violations of b^r a psi~(b) <= M^r: %d' % (n, bad))
