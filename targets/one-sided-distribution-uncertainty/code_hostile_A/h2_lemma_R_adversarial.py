"""Hostile audit A, script h2: adversarial tests of Lemma R (constructor_A.md section 1) and of its use in Step 6.

Lemma R: w non-increasing on (c,d), h >= 0, psi non-decreasing with |{h < psi(s)}| <= s for all s > 0
  ==>  int w h >= int w(x) psi(x-c) dx.
All computations are exact for step functions: h and w are constant on cells of width dx, and psi is a
non-decreasing step function with arbitrary (off-grid) jump points, integrated exactly piece by piece.
Tests:
 A. random h, w and the maximal admissible psi (the increasing rearrangement h_sharp) and random
    admissible psi <= h_sharp with off-grid jumps; h may take the value +inf on cells;
 B. equality case h = psi(x-c); sharpness: the shift x-c cannot be replaced by x-c+eta, and w must be
    non-increasing;
 C. hypothesis check: psi slightly above h_sharp is NOT admissible (the hypothesis is tight);
 D. the Step-6 configuration: (c,d)=(1,R), weight m_R, psi_0(s) = max(0, B' s^q - log C0) for s >= t0;
    exceptional sets concentrated at r=1 (worst case), spread out far, or random; the coefficient of log U.
"""
import numpy as np

rng = np.random.default_rng(20261210)
PI = np.pi


def step_integral_against_cells(w_cells, dx, c, brk, vals):
    """int_c^{c+M dx} w(x) psi(x-c) dx, w constant on cells, psi = vals[j] on [brk[j], brk[j+1]) (brk[0]=0)."""
    M = len(w_cells)
    edges = np.arange(M + 1) * dx
    total = 0.0
    for j in range(len(vals)):
        lo, hi = brk[j], (brk[j + 1] if j + 1 < len(brk) else np.inf)
        if lo >= edges[-1]:
            break
        a = np.clip(edges[:-1], lo, hi)
        b = np.clip(edges[1:], lo, hi)
        ov = np.maximum(0.0, b - a)
        if vals[j] == np.inf:
            if np.any(ov * w_cells > 0):
                return np.inf
            continue
        total += vals[j] * np.sum(w_cells * ov)
    return total


def sharp_rearrangement(h_cells, dx):
    """Increasing right-continuous rearrangement as a step function: value sorted[k] on [k dx, (k+1) dx)."""
    srt = np.sort(h_cells)
    brk = np.arange(len(srt)) * dx
    return brk, srt


def admissible(h_cells, dx, brk, vals):
    """Check |{h < psi(s)}| <= s for all s > 0 (enough at s = each breakpoint, and s -> 0+)."""
    for j, v in enumerate(vals):
        s = brk[j]
        meas = np.sum(h_cells < v) * dx
        if meas > s + 1e-12:
            return False
    return True


def min_step(brk1, v1, brk2, v2):
    b = np.unique(np.concatenate([brk1, brk2]))
    i1 = np.searchsorted(brk1, b, side="right") - 1
    i2 = np.searchsorted(brk2, b, side="right") - 1
    return b, np.minimum(v1[i1], v2[i2])


print("A. random instances (exact step-function arithmetic)")
nA, worst_slack, n_inf = 0, np.inf, 0
for trial in range(3000):
    M = rng.integers(5, 80)
    dx = rng.uniform(0.05, 2.0)
    h = rng.exponential(1.0, M) * rng.choice([0.0, 1.0, 5.0], M, p=[0.15, 0.7, 0.15])
    if trial % 7 == 0:
        h[rng.integers(0, M)] = np.inf
        n_inf += 1
    w = np.sort(rng.exponential(1.0, M))[::-1]
    if trial % 5 == 0:
        w[rng.integers(1, M):] = 0.0
    brk, srt = sharp_rearrangement(h, dx)
    if trial % 2 == 1:
        K = rng.integers(1, 12)
        gb = np.concatenate([[0.0], np.sort(rng.uniform(0, M * dx * 1.2, K))])
        gv = np.sort(rng.exponential(2.0, K + 1))
        brk, srt = min_step(brk, srt, gb, gv)
    assert admissible(h, dx, brk, srt)
    finite = np.isfinite(h)
    lhs = np.sum(w[finite] * h[finite]) * dx + (np.inf if np.any(w[~finite] > 0) else 0.0)
    rhs = step_integral_against_cells(w, dx, 0.0, brk, srt)
    if np.isfinite(lhs) and np.isfinite(rhs):
        worst_slack = min(worst_slack, lhs - rhs)
        ok = lhs >= rhs - 1e-9 * (1 + abs(rhs))
    else:
        ok = (lhs == np.inf)
    nA += (not ok)
print(f"   3000 instances ({n_inf} with h=+inf on a cell): violations = {nA}, minimal finite slack = {worst_slack:.3e}")

print("B. equality and sharpness")
M, dx = 60, 0.1
x = (np.arange(M) + 0.5) * dx
psi_b = np.concatenate([[0.0], np.sort(rng.uniform(0, M * dx, 9))])
psi_v = np.concatenate([[0.0], np.sort(rng.exponential(1.0, 9)).cumsum()])
cell_edges = np.arange(M + 1) * dx
# h = psi(x - c) exactly is not cell-constant when jumps are off-grid; use on-grid jumps for the equality case
psi_b_grid = np.round(psi_b / dx) * dx
h_eq = psi_v[np.searchsorted(psi_b_grid, cell_edges[:-1], side="right") - 1]
w_dec = np.sort(rng.exponential(1.0, M))[::-1]
lhs = np.sum(w_dec * h_eq) * dx
rhs = step_integral_against_cells(w_dec, dx, 0.0, psi_b_grid, psi_v)
print(f"   equality case h = psi(x-c): lhs - rhs = {lhs - rhs:.2e}")
for eta in [0.05, 0.2]:
    rhs_sh = step_integral_against_cells(w_dec, dx, 0.0, np.maximum(psi_b_grid - eta, 0.0), psi_v)
    print(f"   shift x-c -> x-c+{eta}: lhs - rhs = {lhs - rhs_sh:.3e}  (negative = the shift cannot be improved)")
w_inc = w_dec[::-1].copy()
h_inc = h_eq[::-1].copy()
brk, srt = sharp_rearrangement(h_inc, dx)
lhs_i = np.sum(w_inc * h_inc) * dx
rhs_i = step_integral_against_cells(w_inc, dx, 0.0, brk, srt)
print(f"   increasing weight (hypothesis violated): lhs - rhs = {lhs_i - rhs_i:.3e}  (negative = monotonicity of w is needed)")

print("C. tightness of the hypothesis")
h = rng.exponential(1.0, 40)
brk, srt = sharp_rearrangement(h, 0.25)
bumped = srt.copy()
bumped[10] = 0.5 * (srt[10] + srt[11]) + 1e-9 if srt[11] > srt[10] else srt[10] + 1e-6
print(f"   h_sharp admissible: {admissible(h, 0.25, brk, srt)};  h_sharp raised on one step admissible: {admissible(h, 0.25, brk, bumped)}")

print("D. Step-6 configuration: (1,R), weight m_R, psi_0; minimal versus spread-out exceptional sets")
# h = log^-|fhat(-r)|.  The exceptional sets of (H2) are where |fhat| is large, i.e. where h is small.
# The minimal admissible h is psi_0(r-1) (exceptional sets packed at r = 1).  A "spread-out" h is obtained
# from it by measure-preserving block swaps: the block of small values at [1+a, 1+a+l] is exchanged with
# the block of large values at [X, X+l], X far out.  Every such h satisfies (H2) with the same psi_0.
from scipy.integrate import quad as _quad


def m_R(r, q, R):
    return (q / PI) * max(0.0, r ** (q - 1) * (1 / (1 + r ** (2 * q)) - 1 / R ** (2 * q)))


def psi0f(s, q, Bp, C0, t0):
    return max(0.0, Bp * s ** q - np.log(C0)) if s >= t0 else 0.0


def Q(f, a, b):
    pts = [p for p in np.geomspace(max(a, 1.0), b, 40)[1:-1]]
    return _quad(f, a, b, points=pts, limit=4000, epsabs=1e-11, epsrel=1e-12)[0]


for q, Bp, C0, t0 in [(2.0, PI, 3.0, 1.0), (1.5, 2.0, 1.0, 0.5), (3.0, 0.7, 10.0, 2.0)]:
    rows = []
    for U in [1e4, 1e6, 1e8]:
        R = U ** (1 / q)
        I_min = Q(lambda r: m_R(r, q, R) * psi0f(r - 1, q, Bp, C0, t0), 1, R)
        I_pw = Q(lambda r: m_R(r, q, R) * max(0.0, Bp * r ** q - np.log(C0)), 1, R)
        swaps = [(0.0, 2.0, 0.3 * R), (0.0, 1.0, 0.9 * R), (3.0, 5.0, 0.5 * R), (0.0, 0.5, 10.0)]
        I_sw = []
        for a, l, X in swaps:
            D = X - 1 - a
            dA = Q(lambda r: m_R(r, q, R) * (psi0f(r - 1 + D, q, Bp, C0, t0) - psi0f(r - 1, q, Bp, C0, t0)), 1 + a, 1 + a + l)
            dF = Q(lambda r: m_R(r, q, R) * (psi0f(r - 1 - D, q, Bp, C0, t0) - psi0f(r - 1, q, Bp, C0, t0)), X, min(X + l, R))
            I_sw.append(I_min + dA + dF)
        rows.append((U, I_min, I_pw, I_sw))
    for (U, I_min, I_pw, I_sw) in rows:
        print(f"   q={q}, B'={Bp:.3f}, U={U:.0e}: minimal={I_min:10.4f}  pointwise={I_pw:10.4f}  "
              f"spread-out swaps={[round(v, 4) for v in I_sw]}  (all >= minimal: {all(v >= I_min - 1e-8 for v in I_sw)})")
    (U1, a1, b1, c1), (U3, a3, b3, c3) = rows[0], rows[-1]
    L = np.log(U3 / U1)
    print(f"      slopes d/dlogU between U=1e4 and 1e8: minimal={(a3-a1)/L:.4f}, pointwise={(b3-b1)/L:.4f}, "
          f"swaps={[round(float((y-x)/L), 4) for x, y in zip(c1, c3)]};  B'/pi={Bp/PI:.4f}")
