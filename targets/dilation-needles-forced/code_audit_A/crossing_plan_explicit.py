# Curated by Paata Ivanisvili
"""Explicit plan for the uniform measure on K=[-20,20]^2, kappa=1/2, delta=1/2, that is sufficient for the
sharp inequality although every decomposition along its segments with the right value has crossing needles.

G2=(1,2)x(0,1), G1=(0,l)^2, C=K\\(G1 u G2), c=(1-delta)/2=1/4, D=diam(G)/delta.
Plan: identity on most of C;  excess of mu_C near G is moved vertically away from G by D'=2D+2 (up for y>0,
down for y<=0);  the excess of three thin strips goes along G:  left of the lower quarter of G1 (horizontal),
below the left quarter of G1 (vertical), left of G2 (horizontal);  the rest of G is filled from points at
distance >= D from G, whose segments carry no information, because mes(G n [x,z]) <= diam G <= delta|x-z|.
The program checks the masses, samples pairs of the plan, and tests the density condition for the optimal
beta (primal) and the lower bound for families of pairwise disjoint needles.
"""
import numpy as np

rng = np.random.default_rng(5)
delta, L, b = 0.5, 20.0, 1.0
c = (1 - delta) / 2
area = 4 * L * L
w1, wd = (1 - c) ** 2 + 2 * delta * c, 1 - c + delta * c
v2 = b * b / area
# solve (w1) v1 + delta v2 = 1-phi(1-v1-v2)
lo, hi = 0.0, v2
one_minus_phi = lambda v: 1 - (delta * np.sqrt(1 - v) + 1 - delta) ** 2
for _ in range(200):
    m = 0.5 * (lo + hi)
    if w1 * m + delta * v2 <= one_minus_phi(m + v2):
        lo = m
    else:
        hi = m
v1 = lo
ell = np.sqrt(v1 * area)
u = 1 - v1 - v2
diamG = np.hypot(2.0, 1.0)
D = diamG / delta
Dp = 2 * D + 2
print(f"l={ell:.6f}, v1={v1:.4e}, v2={v2:.4e}, mu(C)={u:.8f}")
print(f"value of the plan w1 v1+delta v2 = {w1*v1+delta*v2:.12e}, 1-phi(mu(C)) = {one_minus_phi(v1+v2):.12e}")
print(f"pairwise disjoint needles: value >= wd v1 + delta v2 = {wd*v1+delta*v2:.12e} (larger by {(wd-w1)*v1:.2e})")
print(f"D={D:.3f}, shift D'={Dp:.3f}, largest coordinate after the shift {2+D+Dp:.2f} < L={L}: {2+D+Dp < L}")
q = 1 / u - 1            # excess density of mu_C relative to mu on C
om = ell / 10
print(f"excess density ratio q={q:.3e} (<=1), strips of width {om:.2e} are sent to strips of width {om*q:.2e}")


def inG(x, y):
    return ((0 < x) & (x < ell) & (0 < y) & (y < ell)) | ((1 < x) & (x < 1 + b) & (0 < y) & (y < b))


def distG(x, y):
    d1 = np.hypot(np.maximum(np.maximum(-x, x - ell), 0), np.maximum(np.maximum(-y, y - ell), 0))
    d2 = np.hypot(np.maximum(np.maximum(1 - x, x - 1 - b), 0), np.maximum(np.maximum(-y, y - b), 0))
    return np.minimum(d1, d2)


def beta(x, y):
    """optimal density: 1 on (cl,l)^2, delta/(1-c) on the two arms of the L, 0 on (0,cl)^2, delta on G2"""
    in1 = (0 < x) & (x < ell) & (0 < y) & (y < ell)
    a, bb = x > c * ell, y > c * ell
    v = np.where(in1, np.where(a & bb, 1.0, np.where(a | bb, delta / (1 - c), 0.0)), 0.0)
    return np.where((1 < x) & (x < 1 + b) & (0 < y) & (y < b), delta, v)


# mass of the optimal beta
mb = ((1 - c) ** 2 + 2 * c * (1 - c) * delta / (1 - c)) * v1 + delta * v2
print(f"int beta dmu = {mb:.12e}")


def mean_beta(x, y, X, Y, N=4001):
    t = (np.arange(N) + 0.5) / N
    return beta(x + t * (X - x), y + t * (Y - y)).mean()


worst = {}
n = 1500
# (1) far pairs
k = 0
mx = -1
while k < n:
    x, y = rng.uniform(-L, L, 2)
    if distG(x, y) < D:
        continue
    X, Y = (rng.uniform(1, 2), rng.uniform(0, 1)) if rng.random() < 0.5 else tuple(rng.uniform(0, ell, 2))
    s = 1 + rng.random() * 0.0
    mx = max(mx, mean_beta(x, y, X * s, Y * s) - delta)
    k += 1
worst["far pairs"] = mx
# (2) vertical shifts of near points never meet G
bad = 0
x = rng.uniform(-D, 2 + D, 200000); y = rng.uniform(-D, 1 + D, 200000)
ok = ~inG(x, y) & (distG(x, y) < D)
x, y = x[ok], y[ok]
Y = np.where(y > 0, y + Dp, y - Dp)
bad = int((distG(x, Y) < D).sum())
hit = 0
for t in np.linspace(0, 1, 400):
    hit += int(inG(x, y + t * (Y - y)).sum())
print(f"vertical shifts: {len(x)} pairs, end points closer than D to G: {bad}, sample points inside G: {hit}")
# (3) the strips: all initial pieces
mh = mv = -1.0
for _ in range(400):
    a, h = rng.random() * om * rng.integers(0, 2), rng.random() * c * ell
    z = rng.random() * (ell - q * a)
    mh = max(mh, mean_beta(-a, h, z, h) - delta)
    mv = max(mv, mean_beta(h, -a, h, z) - delta)
worst["horizontal pieces in G1"], worst["vertical pieces in G1"] = mh, mv
print("max of (average of beta over [x,z]) - delta:", {k: float(f"{v:.2e}") for k, v in worst.items()},
      "(discretisation error of the averages <= 1e-3); G2: beta=delta, exact")
