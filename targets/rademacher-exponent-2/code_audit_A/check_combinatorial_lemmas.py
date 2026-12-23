# Curated by Paata Ivanisvili
# Hostile audit A, N080.  Exact tests of Lemma 4 (pigeonhole over patterns) and Lemma 6 (gain lemma)
# of constructor_A.md on random and structured sets.  Sets are 0/1 arrays (omega, cell); shifts and
# grid intervals are multiples of a cell, so that every quantity is computed exactly (integer counts).
import numpy as np, math, sys
rng = np.random.default_rng(20261221)

def h(p):
    return p*math.log(math.e/p)

def shift(E, s):
    """(E-s): theta in E-s iff theta+s in E"""
    return np.roll(E, -s, axis=1)

def Delta(E, s):
    return np.count_nonzero(E & ~shift(E, s))

def random_set(K, m, kind):
    if kind == 0:                                   # iid cells
        return rng.random((K, m)) < rng.uniform(0.02, 0.98)
    if kind == 1:                                   # unions of arcs
        E = np.zeros((K, m), bool)
        for w in range(K):
            for _ in range(rng.integers(1, 6)):
                a = rng.integers(m); l = rng.integers(1, max(2, m//6))
                E[w, (a+np.arange(l)) % m] = True
        return E
    if kind == 2:                                   # periodic holes on several scales (Cantor type)
        E = np.ones((K, m), bool)
        th = np.arange(m)
        q = 1
        for _ in range(rng.integers(1, 5)):
            q *= int(rng.integers(2, 7))
            hole = rng.uniform(0.02, 0.4)
            ph = rng.random(K)
            E &= (((th[None, :]*q/m)+ph[:, None]) % 1.0) >= hole
        return E
    if kind == 3:                                   # sections of very different density
        dens = 2.0**(-rng.integers(0, 9, size=(K, 1)))
        return rng.random((K, m)) < dens
    # kind 4: locally sparse blocks
    E = np.zeros((K, m), bool)
    bl = max(1, m//int(rng.integers(2, 17)))
    for w in range(K):
        for a in range(0, m, bl):
            d = 2.0**(-rng.integers(0, 10)) if rng.random() < 0.6 else 0.0
            E[w, a:a+bl] = rng.random(min(bl, m-a)) < d
    return E

# ---------- Lemma 6 ----------
viol6 = 0; tight = 0.0; cnt6 = 0
for trial in range(60000):
    K = int(rng.integers(1, 5))
    N = int(rng.integers(1, 13)); c = int(rng.integers(1, 25)); m = N*c
    E = random_set(K, m, int(rng.integers(0, 5)))
    if not E.any():
        continue
    s = int(rng.integers(0, c+1))                   # 0 <= s <= 1/N
    gam = float(rng.choice([1.0, 0.75, 0.5, 0.3, 0.1, 0.03, 0.003]))
    cntJ = E.reshape(K, N, c).sum(axis=2)
    white = cntJ >= gam*c
    W = np.repeat(white, c, axis=1)
    lhs = Delta(E, s)
    a = np.count_nonzero(W & ~E); b = np.count_nonzero(E & ~W); mu = np.count_nonzero(E)
    rhs = a+b if N == 1 else a+2*b+(s*N/(m*gam))*mu
    cnt6 += 1
    if lhs > rhs+1e-9:
        viol6 += 1
    if rhs > 0:
        tight = max(tight, lhs/rhs)
print(f'Lemma 6: {cnt6} sets, violations {viol6}, largest ratio lhs/rhs {tight:.4f}')

# ---------- Lemma 4 ----------
viol4 = 0; cnt4 = 0; best = float('inf'); used = 0
for trial in range(40000):
    K = int(rng.integers(1, 4)); m = int(rng.integers(20, 400))
    E = random_set(K, m, int(rng.integers(0, 5)))
    x = np.count_nonzero(E)
    if x == 0:
        continue
    n = int(rng.integers(1, 15)); t = int(rng.integers(1, m))
    D = max(Delta(E, k*t) for k in range(1, n+1))
    eta = D/x                                       # smallest admissible eta
    if eta > 1/16:
        continue
    eta = max(eta, 1e-9)
    used += 1
    code = np.zeros(E.shape, dtype=np.int64)
    for k in range(n+1):
        code |= (shift(E, k*t).astype(np.int64) << k)
    # best pattern J with |J| >= (1-2 eta)(n+1): measure of the intersection over J
    codes = code[E]
    pop = np.array([bin(int(v)).count('1') for v in codes])
    need = (1-2*eta)*(n+1)-1e-12
    good = codes[pop >= need]
    vals, mult = np.unique(good, return_counts=True)
    # measure of the set where the pattern contains J (that is the intersection), for the best J
    allc = code.ravel()
    m_best = max((np.count_nonzero((allc & v) == v) for v in vals), default=0)
    bound = 0.5*x*math.exp(-h(2*eta)*(n+1))
    if m_best < bound-1e-9:
        viol4 += 1
    if bound > 0:
        best = min(best, m_best/bound)
print(f'Lemma 4: {used} admissible (set,n,t), violations {viol4}, smallest ratio measure/bound {best:.4f}')

# number of subsets with at most pN elements <= exp(h(p)N)
worst = 0
for N in range(1, 400):
    acc = 0; k = 0
    for num in range(0, N+1):
        p = num/N
        while k <= num:
            acc += math.comb(N, k); k += 1
        if p > 0:
            worst = max(worst, math.log(acc)-h(p)*N)
print(f'subset count: max of log(count)-h(p)N over N<400: {worst:.3e} (must be <= 0 up to rounding)')
