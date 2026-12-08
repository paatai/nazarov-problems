"""Sanity check of the shadow lemma (blind reconstruction, H1).

Omega on [-1/2, 1) (left neighbour [-1/2,0) of length 1/2, block J = [0,1)) satisfies the one-sided condition
Omega(y) - Omega(x) <= kappa (y-x)^beta for x < y, y in J, x in [-1/2,1)  (mass lies to the LEFT of high values).
Such functions are generated as maxima of left cusps (H_i - kappa (t_i - x)^beta)_+ 1_{x <= t_i}, which satisfy the
condition exactly.  The right shadow on J is S(x) = max_{t in J, t <= x} (Omega(t) - kappa (x-t)^beta).
Claim of the lemma: int_J S <= 20 int_{[-1/2,1)} Omega.  We also check the one-sided condition and the two-sided
Hoelder bound |S(x)-S(x')| <= kappa |x-x'|^beta on the grid.
"""
import numpy as np

rng = np.random.default_rng(1)
n = 3000
x = np.linspace(-0.5, 1.0, n, endpoint=False)
dx = x[1] - x[0]
inJ = x >= 0.0
worst_ratio, worst_holder, worst_onesided = 0.0, 0.0, 0.0
for trial in range(200):
    beta = rng.uniform(0.1, 0.95)
    kappa = 10 ** rng.uniform(-1, 2)
    m = rng.integers(1, 30)
    t = rng.uniform(0.0, 1.0, m)            # cusp tips inside the block J
    H = 10 ** rng.uniform(-2, 1, m)
    om = np.zeros(n)
    for ti, Hi in zip(t, H):
        c = np.where(x <= ti, Hi - kappa * np.clip(ti - x, 0, None) ** beta, 0.0)
        om = np.maximum(om, np.clip(c, 0, None))
    xs = x[inJ]
    oj = om[inJ]
    D = xs[:, None] - xs[None, :]           # D[i,k] = x_i - t_k
    cand = np.where(D >= 0, oj[None, :] - kappa * np.clip(D, 0, None) ** beta, -np.inf)
    S = cand.max(axis=1)
    ratio = S.sum() * dx / max(om.sum() * dx, 1e-300)
    worst_ratio = max(worst_ratio, ratio)
    # one-sided condition on the generated function (y in J, x anywhere to the left within [-1/2,1))
    Dy = x[None, :] - x[:, None]            # Dy[a,b] = x_b - x_a  (b = y, a = x)
    mask = (Dy > 0) & inJ[None, :]
    viol = np.where(mask, om[None, :] - om[:, None] - kappa * np.clip(Dy, 0, None) ** beta, -np.inf).max()
    worst_onesided = max(worst_onesided, viol)
    # two-sided Hoelder of S on J
    DS = np.abs(S[:, None] - S[None, :]) - kappa * np.abs(D) ** beta
    worst_holder = max(worst_holder, DS.max())
print(f"max over 200 trials of int_J S / int Omega  = {worst_ratio:.4f}   (lemma: <= 20)")
print(f"max violation of one-sided condition by generated Omega = {worst_onesided:.2e} (should be <= ~0)")
print(f"max violation of two-sided Hoelder bound by S           = {worst_holder:.2e} (should be <= ~0)")
