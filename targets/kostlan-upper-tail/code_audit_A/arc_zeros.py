"""Hostile-audit numerics (evidence only) for constructor_A.md, target kostlan-upper-tail: zeros on short great-circle arcs (Proposition E_K).

The restriction of Kostlan's f (any m) to a great circle is the one-variable Kostlan polynomial
    g(theta) = sum_{k=0}^n sqrt(binom(n,k)) xi_k cos^(n-k)(theta) sin^k(theta),   E g(theta) g(theta') = cos^n(theta - theta'),
so the joint law of the zero counts on arcs of ONE great circle is exact.  Arcs have length 1/sqrt(n) (the maximal length in E_K) and
centres spaced D/sqrt(n) apart (D = 1: consecutive arcs share endpoints; D = 2, 4: separated).  Zeros are counted as sign changes on a
grid of mesh (1/sqrt n)/50.  Reported: the single-arc law P(Z >= j); E exp(theta Z); and the per-arc exponential moment
    L_k(theta) = (1/k) log E exp(theta * sum_{e<k} Z_e)
for k up to 16 arcs.  Proposition E_K asserts E exp(theta_E sum Z_e) <= C_E^{|E|}, i.e. L_k(theta_E) bounded in k (theta_E small); the
numbers below show L_k bounded in k already for theta = 0.5 and 1 (evidence only; Monte Carlo, 20000 samples, n = 400).

Run:  OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 arc_zeros.py > arc_zeros.out
"""
import math
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(400)
n = 400
sq = math.sqrt(n)
ell = 1.0 / sq
sub = 50
h = ell / sub
KMAX = 16
DS = (1, 2, 4)
SAMPLES = 20000
BATCH = 1000

span_pts = (KMAX - 1) * max(DS) * sub + sub + 1
theta = -ell / 2 + h * np.arange(span_pts)
k = np.arange(n + 1)
logc = 0.5 * (gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1))
ct, st = np.cos(theta), np.sin(theta)
with np.errstate(divide="ignore", invalid="ignore"):
    t1 = np.where((n - k)[None, :] == 0, 0.0, (n - k)[None, :] * np.log(np.abs(ct))[:, None])
    t2 = np.where(k[None, :] == 0, 0.0, k[None, :] * np.log(np.abs(st))[:, None])
la = logc[None, :] + t1 + t2
sgn = np.sign(ct)[:, None] ** (n - k)[None, :] * np.sign(st)[:, None] ** k[None, :]
A = (sgn * np.exp(la)).T  # (n+1) x points
assert np.all(np.isfinite(A))
assert np.allclose((A * A).sum(axis=0), 1.0)  # unit variance: sum binom(n,k) cos^(2(n-k)) sin^(2k) = 1

counts = {D: [] for D in DS}
for b in range(SAMPLES // BATCH):
    xi = rng.standard_normal((BATCH, n + 1))
    g = xi @ A  # BATCH x points
    sc = (np.signbit(g[:, 1:]) != np.signbit(g[:, :-1])).astype(np.int32)  # sign change in grid cell i
    csum = np.concatenate([np.zeros((BATCH, 1), dtype=np.int64), np.cumsum(sc, axis=1)], axis=1)
    for D in DS:
        starts = np.arange(KMAX) * D * sub
        Z = csum[:, starts + sub] - csum[:, starts]  # BATCH x KMAX
        counts[D].append(Z)

print(f"n = {n}, arcs of length 1/sqrt(n) on one great circle, {SAMPLES} samples, grid mesh (1/sqrt n)/{sub}")
Z1 = np.concatenate(counts[1])[:, 0]
print(f"single arc: mean = {Z1.mean():.4f} (Kac-Rice 1/pi = {1 / math.pi:.4f}); max observed = {Z1.max()}")
for j in range(1, 6):
    print(f"  P(Z >= {j}) = {np.mean(Z1 >= j):.2e}")
for th in (0.5, 1.0, 2.0):
    print(f"  E exp({th} Z) = {np.mean(np.exp(th * Z1)):.4f}")
print()
print("per-arc exponential moment L_k(theta) = (1/k) log E exp(theta sum_{e<k} Z_e)  [bounded in k <=> C^k behaviour]")
for D in DS:
    Z = np.concatenate(counts[D])
    for th in (0.5, 1.0):
        row = []
        for kk in (1, 2, 4, 8, 16):
            row.append((1.0 / kk) * math.log(np.mean(np.exp(th * Z[:, :kk].sum(axis=1)))))
        print(f"  D = {D}, theta = {th}: " + "  ".join(f"k={kk}: {v:.4f}" for kk, v in zip((1, 2, 4, 8, 16), row)))
print()
print("max over samples of sum of Z_e over 16 arcs (D = 1, i.e. an arc of length 16/sqrt n):", int(np.concatenate(counts[1]).sum(axis=1).max()),
      "; mean:", f"{np.concatenate(counts[1]).sum(axis=1).mean():.3f}", "(Kac-Rice 16/pi =", f"{16 / math.pi:.3f})")
