# Curated by Paata Ivanisvili
# N203, hostile audit A. (W4) = the contour conversion of UB2 (Sections 3.4-3.5), tested for m = 1,2,3,4 factors.
# (A) the bent-contour identity prod W(l_r) e^{i t_r l_r} = int exp(sum c_r l_r) dnu(u): the integral over u_1..u_{m-1} at fixed Omega is
#     Gaussian and is done in closed form, the integral over Omega numerically on both sides of the kink Omega = 0 (sigma = 1).
# (B) inequality (3.23) and the bounds beta S' <= s' <= S', |Omega| <= 2.002 s' on the box |u_r| <= S'/16.
# (C) the combinatorial part: for random interleavings (with ties) the weights of the old tuples and endpoint links are reproduced by the
#     merged gaps; at most one factor per list and one added factor per gap; height <= H_f^m (1+1/b)^{m-1}.
# (D) the full identity (3.29) for two words, m = 3 factors, k = 1 and 2, n = 4.
import itertools, math
import numpy as np
rng = np.random.default_rng(5)
rho = 1 / 2.002

def bent(l, t, b, N=400001):
    """right side of (A) with sigma = 1; l sorted increasingly, l[-1] the largest."""
    m = len(l); tau = sum(t); d0 = 1 - m * rho**2
    Omax = math.sqrt(2 * m * 45 / max(d0, 1e-3)) + 10
    tot = 0
    xg, wg = np.polynomial.legendre.leggauss(16)
    cells = 6000
    edges = np.linspace(0, Omax, cells + 1); h = Omax / cells
    Om = (edges[:-1, None] + h * (xg + 1) / 2).ravel(); w = np.tile(wg * h / 2, cells)
    for sg in (1, -1):
        O = sg * Om; al = -m * b - rho * np.abs(O); Op = O - tau
        r = np.arange(m - 1); lr = np.array(l[:-1], float)
        L = 1j * (b + lr[None, :] - al[:, None] - l[-1]) + Op[:, None] if m > 1 else np.zeros((len(O), 0))
        quad = 0.5 * ((L**2).sum(1) - (L.sum(1))**2 / m)
        ex = quad + (m - 1) * b * b / 2 - Op**2 / 2 + 1j * (al + l[-1]) * Op + al**2 / 2 + b * lr.sum() + al * l[-1] + 1j * np.dot(t, l)
        tot += (np.exp(ex) * w).sum() * (1 + 1j * rho * sg)
    return tot * (2 * np.pi)**((m - 1) / 2) / math.sqrt(m) / (2 * np.pi)**(m / 2)

worst = {}
for m in (1, 2, 3, 4):
    e = 0
    for _ in range(60):
        b = rng.uniform(0.01, 0.25); t = rng.uniform(-3, 3, m); t[-1] = -t[:-1].sum() + rng.uniform(-b, b)
        l = np.sort(rng.integers(0, 7, m) * rng.uniform(0.1, 0.6))
        e = max(e, abs(bent(l, t, b) - np.prod(np.exp(-l**2 / 2 + 1j * t * l))))
    worst[m] = e
print("(A) largest error of the bent-contour identity:", {k: "%.1e" % v for k, v in worst.items()})

viol = 0; d0 = 1 - 4 * rho**2; c1 = d0 / 2; C4 = 3 + (4 + rho)**2 * (1 + 8 * rho**2 / d0); rmax = 0
for m in (1, 2, 3, 4):
    u = rng.standard_normal((200000, m)) * 10**rng.uniform(-3, 3, (200000, 1)); u[::3] = u[::3, :1] * (1 + .01 * rng.standard_normal((len(u[::3]), m)))
    b = 1.0; tau = rng.uniform(-1, 1, 200000); O = u.sum(1) + tau
    left = (m - 1) * b * b + (m * b + rho * np.abs(O))**2; right = (1 - c1) * (u**2).sum(1) + C4 * b * b
    viol += int((left > right * (1 + 1e-12)).sum()); rmax = max(rmax, (left / right).max())
    Sp = 1.0; be = 0.25 * rng.random(200000); u = rng.uniform(-1, 1, (200000, m)) / 16; O = u.sum(1) + be * rng.uniform(-1, 1, 200000); s = be + rho * np.abs(O)
    viol += int((s > 1).sum() + (np.abs(O) > 2.002 * s * (1 + 1e-14)).sum())
print("(B) violations of (3.23) and of the output sector: %d ; largest left/right = %.6f ; C4 = %.0f" % (viol, rmax, C4))

bad = 0
for _ in range(4000):
    m = int(rng.integers(1, 5)); k = int(rng.integers(1, 5)); n = int(rng.integers(k, 12)); b = rng.uniform(0.01, 1)
    T = [np.sort(rng.choice(np.arange(1, n + 1), k, replace=False)) for _ in range(m)]
    T.sort(key=lambda a: a[-1]); ends = [a[-1] for a in T]
    a_old = 10**rng.uniform(-3, 1, k - 1); th = rng.uniform(-3, 3, k - 1); sg = rng.choice([-1, 1], m); phi = rng.uniform(-3, 3, m - 1)
    edges = [(T[r][h], T[r][h + 1], a_old[h] - 1j * sg[r] * th[h], ("L", r)) for r in range(m) for h in range(k - 1)]
    edges += [(ends[r], ends[r + 1], (r + 1) * b + 1j * phi[r], ("N", 0)) for r in range(m - 1)]
    pos = np.unique(np.concatenate(T)); direct = sum(e[2] * (e[1] - e[0]) for e in edges); merged = 0; H = 1.0
    for g in range(len(pos) - 1):
        cr = [e for e in edges if e[0] <= pos[g] and e[1] >= pos[g + 1]]
        if not cr or len({e[3] for e in cr}) != len(cr): bad += 1
        c = sum(e[2] for e in cr); merged += c * (pos[g + 1] - pos[g]); H *= 1 + 1 / c.real
    if abs(direct - merged) > 1e-9 * (1 + abs(direct)) or H > np.prod(1 + 1 / a_old)**m * (1 + 1 / b)**(m - 1) * (1 + 1e-12): bad += 1
print("(C) 4000 random interleavings (m <= 4, k <= 4, ties included): failures %d" % bad)

# (D) full identity for two words; all m-tuples of old tuples are enumerated, the contour is chosen by the order of the end points
def full(x, y, k, z, sig, b, t, sg):
    n = len(x); d = next(i for i in range(n) if x[i] != y[i]) + 1; m = len(t)
    tup = list(itertools.combinations(range(1, n + 1), k)); W = lambda l: math.exp(-l * l / (2 * sig**2))
    def A(word, tt, s):
        v = sum(np.prod([word[i - 1] for i in q]) * np.prod([z[h]**(q[h + 1] - q[h]) for h in range(k - 1)]) * W(q[-1] - d) * np.exp(1j * tt * (q[-1] - d)) for q in tup)
        return v if s == 1 else np.conj(v)
    left = np.prod([A(y, t[r], sg[r]) for r in range(m)]) - np.prod([A(x, t[r], sg[r]) for r in range(m)])
    right = 0; memo = {}
    for Q in itertools.product(tup, repeat=m):
        allp = sorted(set(itertools.chain(*Q))); c = np.prod([y[i - 1] for i in allp]) - np.prod([x[i - 1] for i in allp])
        if c == 0: continue                                  # in particular all tuples with largest place < d (prefix agreement)
        o = sorted(range(m), key=lambda r: Q[r][-1]); l = tuple(Q[r][-1] - d for r in o)
        key = (l, tuple(o))
        if key not in memo: memo[key] = bent(np.array(l) / sig, np.array([sg[r] * t[r] for r in o]) * sig, b * sig)
        w = np.prod([np.prod([(z[h] if sg[r] == 1 else np.conj(z[h]))**(Q[r][h + 1] - Q[r][h]) for h in range(k - 1)]) for r in range(m)])
        right += c * w * memo[key]
    return left, right
for k in (1, 2):
    x, y = [1, 0, 1, 1], [1, 1, 0, 1]
    L, R = full(x, y, k, [np.exp(-0.3 + 0.8j)], 1.7, 0.08, [1.1, 0.7, 0.45], [1, -1, -1])
    print("(D) k=%d, m=3: Delta[product] = %s, contour side = %s, difference %.1e" % (k, np.round(L, 8), np.round(R, 8), abs(L - R)))
