"""Auditor 1 (v2): LP stress test of Theorem 1.4 (Theorem R) and of the per-piece bound (8.2).

For a kappa-concave density on a bounded interval K = (al, be) and a relatively closed C (finite union
of intervals, possibly with isolated points between gaps), we compute the monotone plan's centres
z_J = F^{-1}(F_C(a)) and maximize mu(B) over profiles 0 <= x <= 1, constant on the cells of a grid of
each piece, subject ONLY to the one-sided conditions inside the gaps used in the proof:
  piece estimated from its right endpoint b:  |B cap (y,b)| <= delta (b-y),  y in piece,
  piece estimated from its left endpoint a:   |B cap (a,y)| <= delta (y-a),  y in piece.
This is a relaxation of (I_T) (Lemma 8.3 adds conditions reaching past the gap), and a restriction of
the profile class (cells), so the LP value must not exceed the proof's bounds:
  piece:  LP_P <= mu(H_P) chi(mu(P)/mu(H_P)) <= mu(P) omega(1-s);   total:  sum_P LP_P <= 1 - phi(s).
Also: equality examples of Prop. 8.6 and the numbers of Remark 8.8.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

rng = np.random.default_rng(20261209)


def phi(u, k, d):
    u = np.asarray(u, dtype=float)
    if k == 0:
        return u ** d
    if k == 1:
        return d * u + 1 - d
    with np.errstate(divide="ignore"):
        return (d * u ** k + 1 - d) ** (1 / k)


def chi(w, k, d):
    return 1 - phi(1 - w, k, d)


class Measure:
    def __init__(self, dens, al, be, n=400001):
        self.al, self.be = al, be
        X = np.linspace(al, be, n)
        p = dens(X)
        F = np.concatenate([[0.0], np.cumsum((p[1:] + p[:-1]) / 2 * np.diff(X))])
        self.X, self.F = X, F / F[-1]

    def cdf(self, x):
        return np.interp(x, self.X, self.F)

    def inv(self, t):
        return np.interp(t, self.F, self.X)


def piece_lp(mu, p0, p1, side, delta, M):
    """max mu(B cap (p0,p1)) under one-sided conditions from the right ('R') or left ('L') endpoint."""
    edges = np.linspace(p0, p1, M + 1)
    masses = np.diff(mu.cdf(edges))
    ell = (p1 - p0) / M
    if side == "L":  # prefix sums from p0: sum_{i<=k} ell x_i <= delta (k+1) ell
        Aub = csr_matrix(np.tril(np.ones((M, M)))) * ell
    else:  # suffix sums from p1
        Aub = csr_matrix(np.triu(np.ones((M, M)))) * ell
        # row k: sum_{i>=k} ell x_i <= delta (M-k) ell
    bub = delta * ell * (np.arange(1, M + 1) if side == "L" else np.arange(M, 0, -1))
    res = linprog(-masses, A_ub=Aub, b_ub=bub, bounds=(0, 1), method="highs")
    assert res.status == 0, res.message
    return -res.fun, masses.sum()


def theorem_R_lp(mu, gaps, delta, kappa, M=300):
    """gaps: list of (a,b) with al <= a < b <= be, disjoint, sorted; C = K minus the union of the gaps."""
    al, be = mu.al, mu.be
    mJ = [mu.cdf(b) - mu.cdf(a) for a, b in gaps]
    s = 1 - sum(mJ)
    assert 0 < s < 1
    total, worst_piece, worst_share, cases = 0.0, -np.inf, -np.inf, []
    left_mass = 0.0
    for (a, b), m in zip(gaps, mJ):
        t = (mu.cdf(a) - left_mass) / s
        z = mu.inv(min(max(t, 0.0), 1.0))
        left_mass += m
        if z <= a:
            assert b < be, "Case 1 with b = beta should be impossible"
            pieces, case = [(a, b, "R")], 1
        elif z >= b:
            assert a > al, "Case 2 with a = alpha should be impossible"
            pieces, case = [(a, b, "L")], 2
        else:
            pieces, case = [(a, z, "L"), (z, b, "R")], 3
        cases.append(case)
        for p0, p1, side in pieces:
            val, mP = piece_lp(mu, p0, p1, side, delta, M)
            mH = (1 - mu.cdf(p0)) if side == "R" else mu.cdf(p1)
            bound_piece = mH * chi(mP / mH, kappa, delta)
            bound_share = mP * chi(1 - s, kappa, delta) / (1 - s)
            worst_piece = max(worst_piece, val - bound_piece)
            worst_share = max(worst_share, bound_piece - bound_share)
            total += val
    return total, 1 - float(phi(s, kappa, delta)), s, worst_piece, worst_share, cases


def random_density(kappa):
    k = rng.integers(1, 4)
    sl = rng.normal(0, 4, size=k)
    ic = rng.normal(0, 1, size=k)
    if kappa == 1:
        return lambda x: np.ones_like(x)
    if kappa == 0:
        return lambda x: np.exp(np.min([a * x + c for a, c in zip(sl, ic)], axis=0))
    grid = np.linspace(0, 1, 2001)
    if kappa > 0:  # p^(kappa/(1-kappa)) = g concave and positive
        g = lambda x: np.min([a * x + c for a, c in zip(sl, ic)], axis=0)
        shift = 0.05 + rng.exponential(0.5) - g(grid).min()
        return lambda x: (g(x) + shift) ** ((1 - kappa) / kappa)
    h = lambda x: np.max([a * x + c for a, c in zip(sl, ic)], axis=0)  # convex
    shift = 0.05 + rng.exponential(0.5) - h(grid).min()
    return lambda x: (h(x) + shift) ** ((1 - kappa) / kappa)


def random_gaps():
    g = int(rng.integers(1, 5))
    pts = np.sort(rng.uniform(0, 1, size=2 * g))
    gaps = [(pts[2 * j], pts[2 * j + 1]) for j in range(g)]
    if rng.random() < 0.25:
        gaps[0] = (0.0, gaps[0][1])
    if rng.random() < 0.25:
        gaps[-1] = (gaps[-1][0], 1.0)
    if g >= 2 and rng.random() < 0.3:  # isolated point of C between two gaps
        j = int(rng.integers(0, g - 1))
        gaps[j] = (gaps[j][0], gaps[j + 1][0])
    return gaps


print("== random stress test (in-gap relaxation of (I_T)), cells per piece M = 300")
stats = {}
worst = (-np.inf, None)
ntr = 0
for kappa in [1.0, 0.75, 0.5, 0.2, 0.0, -0.3, -1.0, -4.0]:
    rmax, pmax, smax, caseset = -np.inf, -np.inf, -np.inf, set()
    for trial in range(30):
        mu = Measure(random_density(kappa), 0.0, 1.0)
        gaps = random_gaps()
        mJ = [mu.cdf(b) - mu.cdf(a) for a, b in gaps]
        if not (0.02 < 1 - sum(mJ) < 0.98) or min(mJ) < 1e-6:
            continue
        delta = float(rng.uniform(0.05, 0.95))
        tot, bnd, s, wp, ws, cases = theorem_R_lp(mu, gaps, delta, kappa)
        ntr += 1
        rmax = max(rmax, tot / bnd)
        pmax, smax = max(pmax, wp), max(smax, ws)
        caseset |= set(cases)
        if tot - bnd > worst[0]:
            worst = (tot - bnd, (kappa, delta, gaps, s))
    print(f"kappa={kappa:5.2f}: max LP/(1-phi(s)) = {rmax:.6f}; max (LP_P - piece bound) = {pmax:.2e}; "
          f"max (piece bound - share bound) = {smax:.2e}; cases seen = {sorted(caseset)}")
print(f"trials: {ntr}; max over all trials of LP - (1-phi(s)) = {worst[0]:.3e}")

print("\n== equality examples of Prop. 8.6 (two-sided model), B = (-dL,0) u (0,dL)")
for kappa, X in [(0.5, 2.0), (0.0, 40.0), (0.25, 4.0)]:
    if kappa == 0:
        dens = lambda x: 0.5 * np.exp(-np.abs(x))
    else:
        dens = lambda x, k=kappa: 0.5 * np.clip(1 - k * np.abs(x), 0, None) ** (1 / k - 1)
    mu = Measure(dens, -X, X, n=800001)
    for delta, L in [(0.3, 0.6), (0.7, 1.2)]:
        for name, gaps in [("one gap", [(-L, L)]), ("two gaps", [(-L, 0.0), (0.0, L)])]:
            tot, bnd, s, wp, ws, cases = theorem_R_lp(mu, gaps, delta, kappa, M=600)
            muB = mu.cdf(delta * L) - mu.cdf(-delta * L)
            print(f"kappa={kappa}, delta={delta}, L={L}, {name}: s={s:.6f}, 1-phi(s)={bnd:.8f}, "
                  f"mu(B)={muB:.8f}, LP={tot:.8f}, LP/(1-phi)={tot / bnd:.6f}, cases={cases}")

print("\n== Remark 8.8: exponential on (0,10), delta = 1/2, C = (0,2] u [3,10)")
mu = Measure(lambda x: np.exp(-x), 0.0, 10.0, n=1000001)
delta = 0.5
s = 1 - (mu.cdf(3) - mu.cdf(2))
z = mu.inv(mu.cdf(2) / s)
chi1 = 1 - np.sqrt(s)
closed_ii = delta * (mu.cdf(z) - mu.cdf(2)) + (mu.cdf(z + delta * (3 - z)) - mu.cdf(z))
closed_i = delta * (mu.cdf(3) - mu.cdf(2))
tot, bnd, *_ = theorem_R_lp(mu, [(2.0, 3.0)], delta, 0.0, M=2000)
M = 1000
edges = np.linspace(2, 3, M + 1)
masses = np.diff(mu.cdf(edges))
ell = 1 / M
Aub = np.vstack([np.tril(np.ones((M, M))), np.triu(np.ones((M, M)))]) * ell
bub = delta * ell * np.concatenate([np.arange(1, M + 1), np.arange(M, 0, -1)])
res = linprog(-masses, A_ub=Aub, b_ub=bub, bounds=(0, 1), method="highs")
print(f"z = {z:.10f} (paper: 2.91064...)")
print(f"(ii): closed form / chi(1-s) = {closed_ii / chi1:.9f}; LP / chi(1-s) = {tot / chi1:.9f} (paper 0.979322...)")
print(f"(i):  closed form / chi(1-s) = {closed_i / chi1:.9f}; LP / chi(1-s) = {-res.fun / chi1:.9f} (paper 0.978134...)")
