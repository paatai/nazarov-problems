# Curated by Paata Ivanisvili
# Random and structured tests of Theorem 3 (two level sets), of Theorem 1(b) (the convolution)
# and of the counting lemmas. Evidence only; the proofs are checked by hand in the report.
import numpy as np
rng = np.random.default_rng(1)


def measure_below(logabs, x, lev):
    """measure of {logabs <= lev} by linear interpolation on the (nonuniform) grid x"""
    y = logabs - lev
    m = 0.0
    y0, y1 = y[:-1], y[1:]
    dx = np.diff(x)
    both = (y0 <= 0) & (y1 <= 0)
    m += dx[both].sum()
    cr = (y0 <= 0) != (y1 <= 0)
    a, b, d = y0[cr], y1[cr], dx[cr]
    frac = np.where(a <= 0, -a / (b - a), -b / (a - b))
    m += (frac * d).sum()
    return m


def grid(zs, base=20001):
    xs = [np.linspace(0, 2 * np.pi, base)]
    r = np.concatenate([[0], np.logspace(-14, 0, 500)])
    for z in zs:
        xs += [z + r, z - r]
    x = np.unique(np.mod(np.concatenate(xs), 2 * np.pi))
    return np.concatenate([x, [2 * np.pi]])


worst_a, worst_b, na, nb = -np.inf, np.inf, 0, 0
for trial in range(400):
    N = int(rng.integers(1, 12))
    kind = trial % 4
    if kind == 0:
        z = rng.uniform(0, 2 * np.pi, 2 * N)
    elif kind == 1:
        c = rng.uniform(0, 2 * np.pi)
        z = c + rng.normal(0, 10.0 ** rng.uniform(-6, 0), 2 * N)
    elif kind == 2:
        c = rng.uniform(0, 2 * np.pi, 2)
        z = c[rng.integers(0, 2, 2 * N)] + 10.0 ** rng.uniform(-8, -1) * rng.integers(0, 2, 2 * N)
    else:
        z = np.full(2 * N, 3.0)
    z = np.mod(z, 2 * np.pi)
    x = grid(np.unique(z))
    with np.errstate(divide='ignore'):
        la = sum(np.log(np.abs(np.sin((x - t) / 2))) for t in z)
    la = np.maximum(la, -1e6)
    la -= la.max()
    for _ in range(12):
        s = 5 + rng.exponential(10)
        lam = s * (1 + rng.exponential(3))
        eps = rng.uniform(0.05, 1)
        # f in T_N, so E_N(f)=0 and N can be taken as the degree or larger
        NN = N * int(rng.integers(1, 4))
        for ee in (eps, 1.0):
            h = min(1.0, ee * s / (4 * NN))
            p = (lam - 1) / ((1 + ee) * (s + 2))
            Ls, LL = measure_below(la, x, -s), measure_below(la, x, -lam)
            if Ls <= h / 4 and Ls > 1e-9 and LL > 1e-11:
                na += 1
                worst_a = max(worst_a, np.log(LL) - np.log(2 * h) - p * np.log(2 * Ls / h))
            if ee == 1.0 and p >= 2 and Ls > 1e-9:
                nb += 1
                worst_b = min(worst_b, (Ls + 1e-10) / (LL + min(LL, h / 32) + 1e-300))
print('Theorem 3(a): %d tests, largest log(lhs/rhs) = %.3f (must be <= 0)' % (na, worst_a))
print('Theorem 3(b): %d tests, smallest lhs/rhs = %.3f (must be >= 1)' % (nb, worst_b))


# Theorem 1(b): build g for several sequences, check the count, the tail and the support
def test_b(name, lam, n0, Lam, nmax=400000):
    n = np.arange(n0, nmax)
    m = np.minimum(lam(n), Lam)
    S = np.sum(np.minimum(m, n) / n.astype(float) ** 2) + (m[-1] + 0.0) / nmax
    if S > 0.1:
        print(name, 'S =', S, 'too large, skipped')
        return
    M = np.ceil(2 * m + 3 * np.log(n)).astype(int)
    dM = np.diff(np.concatenate([[0], M]))
    a = np.repeat(np.e / n, dM)
    sigma = a.sum() + np.e * (M[-1] + 0.0) / nmax * 1.2
    ks = np.unique(np.concatenate([np.arange(1, 400), np.geomspace(400, 30000, 60).astype(int)]))
    lg = np.array([np.sum(np.log(np.abs(np.sinc(a[:20000] * k / np.pi)) + 1e-300)) for k in ks])
    ok = all(lg[i] <= -M[k - n0] + 1e-9 for i, k in enumerate(ks) if k >= n0)
    cnt = all(np.sum(a * k >= np.e * (1 - 1e-13)) == M[k - n0] for k in ks if n0 <= k < 5000)
    print('%-28s S=%.4f  sum a_j=%.4f (<pi/2=1.5708)  |ghat(k)|<=e^{-M(k)}: %s  count: %s' % (name, S, sigma, ok, cnt))


test_b('constant 5', lambda n: np.full(n.shape, 5.0), 60, np.inf)
test_b('constant 20', lambda n: np.full(n.shape, 20.0), 260, np.inf)
test_b('sqrt n', lambda n: np.maximum(5, np.sqrt(n)), 900, np.inf)
test_b('beta n, Lambda=8', lambda n: 0.01 * n + 4, 200, 8.0)
test_b('infinite, Lambda=5', lambda n: np.full(n.shape, 1e9), 60, 5.0)


# Lemma 3.4 and Lemma 6.1 for random irregular sequences
def lemmas(trials=3000):
    q34 = q61 = 0.0
    for _ in range(trials):
        n0 = int(np.exp(rng.uniform(0, 6)))
        J = int(rng.integers(1, 7))
        jumps = np.sort(np.exp(rng.uniform(np.log(n0), 14, J)))
        vals = np.sort(5 * np.exp(rng.uniform(0, 13, J + 1)))
        Lam = 5 * np.exp(rng.uniform(0, 14)) if rng.random() < .7 else np.inf
        edges = np.concatenate([[n0], np.ceil(jumps), [np.inf]])
        S = 0.0
        # exact summation on dyadic-type blocks
        nn = np.unique(np.concatenate([np.arange(n0, n0 + 3000), np.geomspace(n0, 1e9, 4000).astype(np.int64)]))
        nn = nn[nn >= n0]
        idx = np.searchsorted(edges[1:-1], nn, side='right')
        t = np.minimum(np.minimum(vals[idx], Lam), nn)
        w = np.concatenate([1.0 / nn[:-1] - 1.0 / nn[1:], [1.0 / nn[-1]]])
        S = np.sum(t * w)            # <= true S up to a bounded factor (lower Riemann sum)
        def N(s):
            i = np.nonzero(vals >= s)[0]
            return np.inf if len(i) == 0 else (n0 if i[0] == 0 else edges[i[0]])
        def Nm(s):  # first n with min(lambda_n,Lam)>=s
            return np.inf if s > Lam else N(s)
        sq = sum(min(5 * 4.0 ** k / Nm(5 * 4.0 ** k), 1) for k in range(0, 16) if Nm(5 * 4.0 ** k) < np.inf)
        sh = sum(min(1, 5 * 16.0 ** k / (4 * N(5 * 16.0 ** (k + 1)))) for k in range(0, 9) if 5 * 16.0 ** (k + 1) <= Lam)
        q34 = max(q34, S / (3 + 15 * sq))
        q61 = max(q61, S / (2048 + 2048 * sh))
    print('Lemma 3.4: largest S/(3+15 sum q_k) = %.3f;  Lemma 6.1 with C_0=2048: largest quotient = %.4f' % (q34, q61))


lemmas()
