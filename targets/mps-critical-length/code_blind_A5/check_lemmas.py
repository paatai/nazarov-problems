# Sanity checks for the two families of dual functions used in blind_reconstruction_A5.md.  Evidence only, not a proof.
#  (1) Lemma 3: S(n) = Fourier coefficients of the dual function g of one element of a 1-separated set:
#      sign pattern (-1)^n S(n) <= 0 for n != 0, sum_{n != 0} |S(n)| = 1 - prod |k/nu_k| < 1, S = 0 on the rest of the set.
#  (2) Lemma 4: for Lambda_0 = A u B (A integers, B non-integers, any K+1 consecutive elements outside Z span >= K+eta)
#      the functions with transform S(x)(mu-z)/(S'(mu)(x-mu)(x-z)) vanish on Lambda_0 \ {mu} and are O((1+|x-mu|)^-2),
#      with a constant that does not grow with the number of elements.
import numpy as np
rng = np.random.default_rng(20261222)


def lemma3(N, spread):
    """random 1-separated set around 0 (0 included); returns (worst sign violation, sum |S(n)|, 1-prod, worst value at the set)"""
    def side():
        x, out = 0.0, []
        for _ in range(N):
            x += 1 + (0 if rng.random() < .5 else spread * rng.random() ** 3)
            out.append(x)
        return np.array(out)
    lam = np.concatenate([side(), -side()])
    M = int(np.ceil(np.max(np.abs(lam))))
    k = np.concatenate([np.arange(1, M + 1), -np.arange(1, M + 1)]).astype(float)
    nu = k.copy()
    for x in lam:                                   # the element in [j,j+1), resp. (-j-1,-j], replaces j
        j = np.floor(abs(x)) * np.sign(x)
        nu[k == j] = x
    n = k
    S = np.empty(len(n))
    for i, m in enumerate(n):                       # S(m) = (-1)^(m+1) (1-m/nu_m) prod_{k != m} (1-m/nu_k)/(1-m/k)
        o = k != m
        S[i] = (-1) ** (abs(m) + 1) * (1 - m / nu[i]) * np.exp(np.sum(np.log(np.abs((1 - m / nu[o]) / (1 - m / k[o]))))) \
            * np.prod(np.sign((1 - m / nu[o]) / (1 - m / k[o])))
    viol = np.max((-1) ** np.abs(n) * S)
    vals = [abs(np.sinc(x) + np.sum(S * np.sinc(x - n))) for x in lam]   # transform of g at the set
    return viol, np.sum(np.abs(S)), 1 - np.prod(k / nu), max(vals)


def random_set(N, K, eta, pA):
    """random Lambda_0: runs of integers and runs of non-integers; the span condition is enforced at every step"""
    L, x = [], 0.0
    nonint = lambda v: abs(v - round(v)) > 1e-12
    while len(L) < N:
        if rng.random() < pA:                       # run of integers
            x = np.ceil(x + 1)
            for _ in range(rng.integers(1, 12)):
                L.append(float(x)); x += 1 if rng.random() < .8 else rng.integers(1, 4)
            x = L[-1]
        else:                                       # run of non-integers
            y = np.floor(x) + 1 + rng.choice([rng.random(), 1e-3 * rng.random(), 1 - 1e-3 * rng.random()])
            if y < x + 1: y += 1
            for _ in range(rng.integers(1, 6 * K + 2)):
                if len(L) >= K and all(nonint(v) for v in L[-K:]): y = max(y, L[-K] + K + eta)
                if not nonint(y): y += 1e-6
                L.append(float(y)); x = y; y += 1 + (0 if rng.random() < .7 else rng.random())
    L = np.array(L)
    assert np.min(np.diff(L)) >= 1 - 1e-9
    for i in range(len(L) - K):
        assert not all(nonint(v) for v in L[i:i + K + 1]) or L[i + K] - L[i] >= K + eta - 1e-9
    return L


def lemma4(L, K, eta):
    isA = np.abs(L - np.round(L)) < 1e-12
    A, B = L[isA], L[~isA]
    if len(B) == 0: return 1.0, 0.0, 1
    fl = np.floor(B).astype(int)
    clusters, cur = [], []
    for i in range(len(B)):
        if cur and fl[i] != fl[cur[-1]] + 1: clusters.append(cur); cur = []
        cur.append(i)
    if cur: clusters.append(cur)
    W = max(len(c) for c in clusters) + 1
    assert W <= K * int(np.ceil(1 / eta)) + 1
    zeros, poles, zc = [], [], np.empty(len(B), complex)
    for c in clusters:
        J = np.append(fl[c], fl[c[-1]] + 1)
        z = J.sum() - B[c].sum() + 1j
        assert not np.any(np.isin(J, np.round(A).astype(int)))
        zeros += list(B[c]) + [z]; poles += list(J); zc[c] = z
    zeros, poles = np.array(zeros), np.array(poles, float)

    def logS(x):                                    # log|S(x)|, x complex off the poles
        x = np.atleast_1d(np.asarray(x, complex))[:, None]
        return np.log(np.abs(np.sin(np.pi * x[:, 0]))) + np.sum(np.log(np.abs(x - zeros)) - np.log(np.abs(x - poles)), axis=1)
    lo, hi = L[0] - 60, L[-1] + 60
    grid = np.arange(lo, hi, 0.0917) + 1e-5
    lS = logS(grid)
    worst = 0
    for i, m in enumerate(B):
        h = 1e-6 if min(m - np.floor(m), np.ceil(m) - m) > 1e-4 else 1e-9
        ldS = logS(np.array([m + 1j * h]))[0] - np.log(h)
        v = lS + np.log(abs(m - zc[i])) - ldS - np.log(np.abs(grid - m)) - np.log(np.abs(grid - zc[i])) + 2 * np.log(1 + np.abs(grid - m))
        worst = max(worst, np.exp(np.max(v)))
    return np.exp(lS.max()), worst, W


print('Lemma 3: worst sign violation, largest sum|S|, largest |sum|S| - (1-prod)|, largest |transform| on the set')
for N in (5, 20, 80):
    r = np.array([lemma3(N, sp) for sp in (0.02, 0.3, 1, 3) for _ in range(15)])
    print('  N=%3d  %.1e  %.4f  %.1e  %.1e' % (N, r[:, 0].max(), r[:, 1].max(), np.abs(r[:, 1] - r[:, 2]).max(), r[:, 3].max()))
print('Lemma 4: K, eta, number of elements, largest |S| on R, largest |g^_mu(x)|(1+|x-mu|)^2, largest W')
for K, eta in ((1, 1.0), (1, 0.3), (2, 1.0), (2, 0.4), (3, 1.0)):
    for N in (30, 120, 480):
        r = np.array([lemma4(random_set(N, K, eta, pA), K, eta) for pA in (0.2, 0.5, 0.8) for _ in range(4)])
        print('  K=%d eta=%.1f N=%3d   %.3g   %.3g   %d' % (K, eta, N, r[:, 0].max(), r[:, 1].max(), r[:, 2].max()), flush=True)
