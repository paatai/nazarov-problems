"""Paper audit 2 (v2): (1) brute-force test of Lemma I2reduction on random finite configurations;
(2) independent LP recomputation of the two suprema of Remark hierarchy-values;
(3) the example of Proposition hierarchy(d) for the uniform distribution;
(4) the strictness claim of Lemma psi (omega = chi(w)/w increasing for kappa<1, constant for kappa=1)."""
import math
import warnings
warnings.filterwarnings('ignore', category=RuntimeWarning)
import random
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize

rng = random.Random(12345)


# ---------------------------------------------------------------- (1) Lemma I2reduction, exact rationals
def Bmeas(B, x, y):
    lo, hi = min(x, y), max(x, y)
    return sum(max(Fr(0), min(r, hi) - max(l, lo)) for l, r in B)


def sup_excess(B, x, y_end, d):
    """max over y strictly between x and y_end (and y = y_end) of |B cap [x,y]| - d|x-y|; the max of this
    piecewise linear function is attained at y_end or at an endpoint of a component of B in the range."""
    lo, hi = min(x, y_end), max(x, y_end)
    cands = [y_end] + [e for l, r in B for e in (l, r) if lo < e < hi]
    return max(Bmeas(B, x, y) - d * abs(x - y) for y in cands)


def test_once(d):
    # uniform measure on K = (0,1) with rational data: F = id, so T and centres are rational
    n = rng.randint(1, 5)
    pts = sorted(Fr(rng.randint(1, 999), 1000) for _ in range(2 * n))
    pts = sorted(set(pts))
    if len(pts) % 2:
        pts = pts[:-1]
    if len(pts) < 2:
        return None
    comps = [(pts[i], pts[i + 1] if rng.random() > 0.2 else pts[i]) for i in range(0, len(pts), 2)]
    if rng.random() < 0.3:
        comps[0] = (Fr(0), comps[0][1])
    if rng.random() < 0.3:
        comps[-1] = (comps[-1][0], Fr(1))
    s = sum(c1 - c0 for c0, c1 in comps)
    if s == 0 or s == 1:
        return None
    FC = lambda x: sum(max(Fr(0), min(c1, x) - c0) for c0, c1 in comps) / s
    T = lambda x: FC(x)                         # F^{-1} = id for the uniform measure on (0,1)
    gaps = []
    if comps[0][0] > 0:
        gaps.append((Fr(0), comps[0][0]))
    for (a0, a1), (b0, b1) in zip(comps, comps[1:]):
        if b0 > a1:
            gaps.append((a1, b0))
    if comps[-1][1] < 1:
        gaps.append((comps[-1][1], Fr(1)))
    # random B inside the gaps
    B = []
    for ga, gb in gaps:
        for _ in range(rng.randint(0, 3)):
            l = ga + (gb - ga) * Fr(rng.randint(0, 100), 100)
            r = l + (gb - l) * Fr(rng.randint(1, 100), 100)
            if r > l:
                B.append((l, r))
    # endpoint conditions (S_J), (P_J)
    endpoint_ok = True
    for ga, gb in gaps:
        z = T(ga) if ga > 0 else T(gb)
        if gb < 1 and z < gb:
            yend = max(z, Fr(0))
            if z <= 0:   # y ranges over (0, gb): sup at endpoints of B or y -> 0
                yend = Fr(0)
            if sup_excess(B, gb, yend, d) > 0:
                endpoint_ok = False
        if ga > 0 and z > ga:
            yend = min(z, Fr(1))
            if sup_excess(B, ga, yend, d) > 0:
                endpoint_ok = False
    # full (I_T): all x in C on a grid plus all endpoints/isolated points
    xs = set()
    for c0, c1 in comps:
        xs.update([c0, c1])
        for j in range(1, 40):
            xs.add(c0 + (c1 - c0) * Fr(j, 40))
    full_ok = True
    for x in xs:
        if x <= 0 or x >= 1:
            continue
        tx = T(x)
        if tx == x:
            continue
        if sup_excess(B, x, tx, d) > 0:
            full_ok = False
            break
    return endpoint_ok, full_ok


agree = disagree_grid = disagree_bad = 0
for trial in range(3000):
    d = Fr(rng.choice([1, 2, 3, 5, 7]), 8)
    r = test_once(d)
    if r is None:
        continue
    e, f = r
    if e == f:
        agree += 1
    elif e and not f:
        disagree_bad += 1          # endpoint conditions hold but (I_T) fails somewhere: contradicts the lemma
    else:
        disagree_grid += 1         # (I_T) holds on the grid but an endpoint condition fails: grid miss only
print(f"(1) Lemma I2reduction: {agree} agreements, {disagree_bad} counterexamples to 'endpoint => (I_T)', "
      f"{disagree_grid} cases where the finite grid of x missed a violation (endpoints are in the grid, so 0 expected)")


# ---------------------------------------------------------------- (2) Remark hierarchy-values
lam_cut = 10.0
Fx = lambda x: (1 - math.exp(-x)) / (1 - math.exp(-lam_cut))
Finv = lambda u: -math.log(1 - u * (1 - math.exp(-lam_cut)))
d = 0.5
s = 1 - (Fx(3) - Fx(2))
z = Finv(Fx(2) / s)
chi1s = 1 - math.sqrt(s)
print(f"(2) exponential on (0,10), C=(0,2]u[3,10): s={s:.12f}, centre z={z:.8f}, chi(1-s)={chi1s:.12f}")


def lp_twosided(lo, hi, d, N, left_anchor=True, right_anchor=True):
    h = (hi - lo) / N
    edges = lo + h * np.arange(N + 1)
    m = np.diff([Fx(x) for x in edges])
    A, bvec = [], []
    for k in range(1, N + 1):
        if left_anchor:               # |B cap (lo, lo+kh)| <= d k h
            row = np.zeros(N); row[:k] = h; A.append(row); bvec.append(d * k * h)
        if right_anchor:              # |B cap (hi-kh, hi)| <= d k h
            row = np.zeros(N); row[N - k:] = h; A.append(row); bvec.append(d * k * h)
    res = optimize.linprog(-m, A_ub=np.array(A), b_ub=np.array(bvec), bounds=[(0, 1)] * N, method="highs")
    return -res.fun


for N in (400, 1600):
    sup_i = lp_twosided(2.0, 3.0, d, N)                     # (i): (P_2) and (S_3) on the whole gap
    sup_ii = lp_twosided(2.0, z, d, N, True, False) + lp_twosided(z, 3.0, d, N, False, True)
    print(f"    N={N}: LP sup under (i) / chi = {sup_i / chi1s:.6f}   LP sup under (ii) / chi = {sup_ii / chi1s:.6f}")
print(f"    closed forms: delta mu((2,3))/chi = {d * (Fx(3) - Fx(2)) / chi1s:.9f};  "
      f"[delta mu((2,z)) + mu((z, z+delta(3-z)))]/chi = {(d * (Fx(z) - Fx(2)) + Fx(z + d * (3 - z)) - Fx(z)) / chi1s:.9f}")

# ---------------------------------------------------------------- (3) Proposition hierarchy(d), uniform on (0,1)
for (a, b, dd) in ((0.01, 0.5, 0.5), (0.001, 0.3, 0.2), (0.05, 0.9, 0.7)):
    s1 = 1 - (b - a)
    zz = a / s1
    yprime = zz + dd * (b - zz)
    lhs = dd * (b - zz)
    rhs = dd * (yprime - a)
    print(f"(3) a={a}, b={b}, delta={dd}: z={zz:.6f} (formula a/(1-b+a)={a / (1 - b + a):.6f}), a<z<b: {a < zz < b}; "
          f"|B cap (a,y')|={lhs:.6f} > delta(y'-a)={rhs:.6f}: {lhs > rhs}" + ("  => a not in the closed core" if lhs > rhs else "  (condition (1-delta)(b-z)>z-a fails here; (ii) still holds)"))

# ---------------------------------------------------------------- (4) Lemma psi
def phi(k, dd, u):
    return u**dd if k == 0 else (dd * u**k + 1 - dd)**(1 / k)


ok = True
for k in (-3.0, -1.0, -0.2, 0.0, 0.3, 0.8, 0.99):
    for dd in (0.1, 0.5, 0.9):
        w = np.linspace(1e-4, 1, 4000)
        om = (1 - np.array([phi(k, dd, 1 - x) for x in w])) / w
        ok &= bool(np.all(np.diff(om) > 0))
om1 = [(1 - phi(1.0, 0.3, 1 - x)) / x for x in (0.1, 0.5, 0.9)]
print(f"(4) Lemma psi: omega strictly increasing on a grid for kappa<1: {ok}; kappa=1 values {om1} (constant = delta)")
