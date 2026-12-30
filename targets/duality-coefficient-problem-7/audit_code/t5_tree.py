# Curated by Paata Ivanisvili
# Part 2: Theorem H (i), (ii), Proposition H' (a), (b): the constructions are run literally on trees of depth n.
import sys
import numpy as np
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
L = 1 + np.sqrt(2)
def steer(U):
    # U: list of arrays, level k has shape (2^k, d); children of node i at level k: 2i (sigma=+1), 2i+1 (sigma=-1)
    n = len(U); A2 = [None] * (n + 1); A2[n] = np.zeros(2 ** n)
    for k in range(n - 1, -1, -1): A2[k] = (U[k] ** 2).sum(1) + A2[k + 1][0::2] + A2[k + 1][1::2]
    M = np.zeros((1, U[0].shape[1])); mx = 0; viol = 0
    for k in range(n):
        th = np.where((M * U[k]).sum(1) >= 0, 1., -1.); Mp = M + th[:, None] * U[k]; Mm = M - th[:, None] * U[k]
        first = A2[k + 1][0::2] <= A2[k + 1][1::2]       # the child with the smaller B gets the larger modulus
        New = np.zeros((2 ** (k + 1), M.shape[1])); New[0::2] = np.where(first[:, None], Mp, Mm); New[1::2] = np.where(first[:, None], Mm, Mp)
        M = New; r = np.linalg.norm(M, axis=1); mx = max(mx, r.max()); viol = max(viol, np.max(r - (L - np.sqrt(2 * A2[k + 1]))))
    return mx, viol
mx = 0; vi = -9
for it in range(3000):
    n = int(rng.integers(1, 12)); d = int(rng.choice([1, 1, 2, 3, 8])); kind = rng.integers(5)
    U = []
    for k in range(n):
        u = rng.normal(size=(2 ** k, d))
        if kind == 1: u *= (rng.random((2 ** k, 1)) < 2. ** (-k) * 3)
        if kind == 2: u = np.ones((2 ** k, d)) * 2 ** (-k / 2)
        if kind == 3: u *= np.exp(3 * rng.normal(size=(2 ** k, 1)))
        if kind == 4: u = u * (np.arange(2 ** k)[:, None] < 2) * 1.  # mass near one branch
        U.append(u)
    s = np.sqrt(sum((u ** 2).sum() for u in U))
    if s == 0: continue
    m, v = steer([u / s for u in U]); mx = max(mx, m); vi = max(vi, v)
print('Theorem H(ii), H\'(a): max partial sum', mx, '<= 1+sqrt2 =', L, '; largest violation of the induction hypothesis', vi)
# (i): stopped random signs
worst = 9; mS = 0
for it in range(300):
    n = int(rng.integers(1, 11)); d = int(rng.choice([1, 3])); U = [np.abs(rng.normal(size=(2 ** k, d))) * np.exp(rng.normal(size=(2 ** k, 1)) * rng.choice([0, 2])) for k in range(n)]
    if rng.random() < .3: U = [u * (np.arange(2 ** k)[:, None] < 1) + 1e-9 for k, u in enumerate(U)]
    s = np.sqrt(sum((u ** 2).sum() for u in U)); U = [u / s for u in U]; tot = []
    for rep in range(200):
        M = np.zeros((1, d)); alive = np.ones(1, bool); val = 0
        for k in range(n):
            alive = alive & (np.linalg.norm(M, axis=1) <= 2); f = U[k] * rng.choice([-1., 1.], size=U[k].shape) * alive[:, None]; val += (U[k] * np.abs(f)).sum()
            New = np.zeros((2 ** (k + 1), d)); New[0::2] = M + f; New[1::2] = M - f; M = New; alive = np.repeat(alive, 2); mS = max(mS, np.linalg.norm(M, axis=1).max())
        tot.append(val)
    worst = min(worst, np.mean(tot))
print('Theorem H(i): smallest mean of sum b|f| =', worst, '(claimed >= 0.75); largest partial sum', mS, '(claimed <= 3)')
