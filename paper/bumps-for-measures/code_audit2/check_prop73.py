# Sanity check of Proposition 7.3 (testing inequality) and of the function psi~ in the proof of Proposition 7.1(b).
# Finite trees of cubes: each node Q has |Q|, mu(Q), nu(Q); the children are disjoint and cover at most half of Q (sparse).
# nu is chosen as large as the condition <mu>^{p-1} <nu> psi(<mu>) <= 1 on the cubes of the family allows (top down).
# Reported: the largest value of  LHS / (H_psi * M_1 * mu(R))  over random trees.  Evidence only, not a proof.
import random, math, sys
random.seed(20261222)
EPS = 0.05
psi = lambda t: (1 + abs(math.log2(t))) ** (1 + EPS)
H = 2 * sum(1 / (1 + k) ** (1 + EPS) for k in range(1, 200000)) + 1 + 2 * (200000 ** (-EPS)) / EPS

def tree(depth, vol, mu, mode):
    kids = []
    if depth > 0 and mu > 1e-280:
        m = random.choice([1, 1, 1, 2, 3])
        frac = 0.5 * random.random() if random.random() < .5 else 0.5
        g = random.choice([1, 1, 2, 4]) if mode == 'fast' else 1
        v = vol * frac * 2 ** (-(g - 1)) / m
        keep = {'dense': random.uniform(.6, 1), 'thin': random.uniform(.05, .6), 'fast': random.uniform(.5, 1), 'const': frac * random.uniform(.8, 1.0)}[mode]
        w = [random.random() + .05 for _ in range(m)]; s = sum(w)
        kids = [tree(depth - 1, v, mu * keep * x / s, mode) for x in w]
    return [vol, mu, kids, 0.0]

def cap(q, p):
    a = q[1] / q[0]
    return q[0] / (a ** (p - 1) * psi(a))

def fill(q, nu, p):
    q[3] = nu
    c = [min(cap(k, p), 1e300) for k in q[2]]; s = sum(c)
    f = 1.0 if s <= nu else nu / s
    for k, x in zip(q[2], c): fill(k, x * f, p)

def lhs(q, acc, p):
    acc += q[1] / q[0]
    own = q[3] - sum(k[3] for k in q[2])
    return max(own, 0) * acc ** p + sum(lhs(k, acc, p) for k in q[2])

def m1(q, p):
    a = q[1] / q[0]
    return max([a ** (p - 1) * q[3] / q[0] * psi(a) if q[3] > 0 else 0] + [m1(k, p) for k in q[2]])

for p in (1.1, 1.5, 2.0, 3.0, 6.0):
    best = 0
    for mode in ('dense', 'thin', 'fast', 'const'):
        for it in range(1500):
            R = tree(random.choice([6, 12, 25, 40]) if mode != 'thin' else 12, 1.0, 2.0 ** random.uniform(-40, 40), mode) if random.random() < .5 else tree(8, 1.0, 2.0 ** random.uniform(-10, 10), mode)
            fill(R, cap(R, p), p)
            M = m1(R, p); r = lhs(R, 0.0, p) / (H * M * R[1])
            best = max(best, r)
    print('p = %.1f   largest ratio %.4f   (ratio)^(1/p) %.4f' % (p, best, best ** (1 / p)))

# psi~ of the proof of Proposition 7.1(b): b^r a psi~(b) <= M^r whenever a^{p-1} b psi(a) <= M
bad = 0
for it in range(400000):
    p = random.uniform(1.02, 2); r = 1 / (p - 1); M = 2 ** random.uniform(0, 8)
    a = 2 ** random.uniform(-60, 60); b = M / (a ** (p - 1) * psi(a)) * random.choice([1, random.random()])
    if b > M: t = psi((M / b) ** r) if (M / b) ** r > 1e-300 else None
    elif b >= 1: t = 1
    else: t = min(psi(b ** (-r / 2)), b ** (-r / 2)) if -r / 2 * math.log2(b) < 1000 else None
    if t is None: continue
    if r * math.log2(b) + math.log2(a) + math.log2(t) > r * math.log2(M) + 1e-9: bad += 1
print('violations of b^r a psi~(b) <= M^r:', bad)
