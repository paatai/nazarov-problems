# Curated by Paata Ivanisvili
"""m <= s <= 2m for the least norm m of the solutions of X U1 - U2 X = K (part (a)).

U1, U2 are diagonal with q-th roots of unity, so S_n has the period q in n and s is a maximum over
n <= q.  If they have common eigenvalues, the solutions X + Y are not unique and m is found by
convex optimization over the intertwiners Y.  Needs cvxpy (PYTHONPATH).
"""
import numpy as np
import cvxpy as cp

rng = np.random.default_rng(5)


def data(q, e1, e2):
    return np.exp(2j * np.pi * np.array(e1) / q), np.exp(2j * np.pi * np.array(e2) / q)


def s_of(X, z1, z2, q):
    return max(np.linalg.norm(np.outer(z2 ** -n, z1 ** n) * X - X, 2) for n in range(1, q + 1))


def m_of(X, z1, z2):
    mask = (abs(z2[:, None] - z1[None, :]) < 1e-9).astype(float)
    if mask.sum() == 0:
        return np.linalg.norm(X, 2)
    Y = cp.Variable(X.shape, complex=True)
    p = cp.Problem(cp.Minimize(cp.norm(X + cp.multiply(mask, Y), 2)))
    p.solve(solver=cp.CLARABEL)
    return p.value


lo, hi, cnt, avg_ok = 9.0, 0.0, 0, 0.0
for trial in range(150):
    q = int(rng.integers(2, 9))
    N1, N2 = rng.integers(1, 6, size=2)
    z1, z2 = data(q, rng.integers(0, q, N1), rng.integers(0, q, N2))
    X = rng.normal(size=(N2, N1)) + 1j * rng.normal(size=(N2, N1))
    s = s_of(X, z1, z2, q)
    m = m_of(X, z1, z2)
    if s < 1e-9:       # K = 0
        assert m < 1e-6
        continue
    assert m <= s * (1 + 1e-6) and s <= 2 * m * (1 + 1e-6), (m, s)
    # the averaged solution of the proof: -(1/q) sum_{k=1}^q S_k = X - mean of the orbit
    mask = abs(z2[:, None] - z1[None, :]) < 1e-9
    avg_ok = max(avg_ok, np.linalg.norm(np.where(mask, 0, X), 2) / s)
    lo, hi, cnt = min(lo, s / m), max(hi, s / m), cnt + 1
print(f'{cnt} random cases: s/m in [{lo:.4f}, {hi:.4f}] (claimed range [1, 2]);')
print(f'norm of the averaged solution / s <= {avg_ok:.4f} (claimed <= 1)')

# extremal cases
print('s = 2m:        U1 = 1, U2 = -1 (dimension one): S_n = ((-1)^n - 1)X')
print('s = sqrt(2) m: H1 = C, U1 = 1, H2 = L^2(dm), U2 = mult. by zeta, X1 = 1: S_n = zeta^{-n} - 1')

# how small can s/m be?  random restarts + local search over X, no common eigenvalues (then m = ||X||)
best = 9.0
for (q, e1, e2) in ((3, [0], [1, 2]), (5, [0, 1], [2, 3, 4]), (7, [0, 1, 3], [2, 4, 5, 6]), (8, [0, 2, 4, 6], [1, 3, 5, 7]),
                    (12, [0, 1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11])):
    z1, z2 = data(q, e1, e2)
    loc = 9.0
    for restart in range(12):
        X = rng.normal(size=(len(e2), len(e1))) + 1j * rng.normal(size=(len(e2), len(e1)))
        X /= np.linalg.norm(X, 2)
        val, step = s_of(X, z1, z2, q), 0.3
        for it in range(2500):
            X1 = X + step * (rng.normal(size=X.shape) + 1j * rng.normal(size=X.shape)) / np.sqrt(X.size)
            X1 /= np.linalg.norm(X1, 2)
            v1 = s_of(X1, z1, z2, q)
            if v1 < val:
                X, val = X1, v1
            else:
                step = max(step * 0.995, 1e-4)
        loc = min(loc, val)
    print(f'  q={q:2d}, dims {len(e1)}->{len(e2)}: smallest s/m found {loc:.4f}')
    best = min(best, loc)
print(f'smallest value found: {best:.4f}  (consistent with m <= s; the value 1 was not reached)')
