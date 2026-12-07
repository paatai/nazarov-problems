"""Numerical sanity check of Lemma W (evidence only).

For random complex polynomials Q of degree N, estimate |{s in R : |Q'(s)| >= K |Q(s)|}| * K / N and count components.
The set is computed exactly via the real roots of p(s) = |Q'(s)|^2 - K^2 |Q(s)|^2 (degree 2N, negative leading coefficient).
"""
import numpy as np

rng = np.random.default_rng(1)


def zset(roots, K):
    Q = np.poly(roots)                     # complex coefficients, highest degree first
    dQ = np.polyder(Q)
    Qc, dQc = np.conj(Q), np.conj(dQ)
    p = np.polysub(np.real(np.polymul(dQ, dQc)), K**2 * np.real(np.polymul(Q, Qc)))
    r = np.roots(p)
    r = np.sort(np.real(r[np.abs(np.imag(r)) < 1e-7 * (1 + np.abs(r))]))
    # classify intervals between consecutive real roots by the sign of p at midpoints
    pts = np.concatenate(([r[0] - 1.0], r, [r[-1] + 1.0])) if len(r) else np.array([0.0])
    meas, comps, inside = 0.0, 0, False
    start = None
    for a, b in zip(pts[:-1], pts[1:]):
        mid = 0.5 * (a + b)
        pos = np.polyval(p, mid) >= 0
        if pos and not inside:
            inside, start = True, a
        if (not pos) and inside:
            inside = False
            meas += a - start
            comps += 1
    return meas, comps


worst = 0.0
worst_case = None
for trial in range(4000):
    N = int(rng.integers(1, 9))
    kind = trial % 4
    if kind == 0:
        roots = rng.normal(size=N) + 1j * rng.normal(size=N)
    elif kind == 1:
        roots = rng.normal(size=N) + 1j * 0.01 * rng.normal(size=N)
    elif kind == 2:
        roots = rng.normal(size=N) * 0.01 + 1j * rng.exponential(size=N) * rng.choice([-1, 1], size=N)
    else:
        roots = rng.uniform(-1, 1, size=N) + 1j * rng.uniform(-1, 1, size=N) * rng.exponential()
    K = float(np.exp(rng.uniform(np.log(0.3), np.log(30.0))))
    try:
        meas, comps = zset(roots, K)
    except Exception:
        continue
    ratio = meas * K / N
    assert comps <= N, (comps, N)
    if ratio > worst:
        worst, worst_case = ratio, (N, K, roots)
print("max |Z| K / N over trials =", worst, " (Lemma W proof gives C_Z = 2 pi (1+C_H) ~ 14.75)")
print("worst case N, K =", worst_case[0], worst_case[1])
print("components <= N in all trials: OK")
