# Curated by Paata Ivanisvili
# Numerical check (evidence only) of Lemma 2.4 (second bound), Lemma 2.5 and Theorem 4 in constructor_A.md:
# one long cluster of arbitrary shape between short clusters, with a near block [1,L]; delta = delta_mu, so a <= e^M, b <= e^{2M}.
import numpy as np, sys
from scipy.linalg import eigh
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 2)

def delta_coeffs(atoms, masses, n):
    q = np.arange(1, n + 1)
    mu = (masses[None, :] * np.conj(atoms)[None, :] ** q[:, None]).sum(1)
    a = np.zeros(n + 1, complex); a[1:] = -2 * mu
    d = np.zeros(n + 1, complex); d[0] = 1
    for k in range(1, n + 1):
        d[k] = sum(j * a[j] * d[k - j] for j in range(1, k + 1)) / k
    return d

def G(d, S):
    n = len(d)
    V = np.array([np.concatenate([np.conj(d[k::-1]), np.zeros(n - k - 1)]) for k in S])
    return V.conj() @ V.T

def logdet(d, S):
    return 0.0 if not S else np.linalg.slogdet(G(d, S))[1]

def logcost2(d, K):
    return logdet(d, K) - logdet(d, [0] + K)

print("Curated by Paata Ivanisvili")
margins = [[], [], []]
for trial in range(400):
    na = int(rng.integers(1, 4)); M = rng.uniform(0.2, 1.5)
    atoms = np.exp(2j * np.pi * rng.uniform(size=na)); masses = rng.dirichlet(np.ones(na)) * M
    L = int(rng.integers(0, 3)); w = int(rng.integers(0, 2)); r = 1
    head = list(range(1, L + 1)); prev = L; last_short = None; nshort = 0; clusters = []
    for kind in rng.permutation(["short", "long", "short"]):
        width = w if kind == "short" else int(rng.integers(2, 5))
        lo = prev + 1
        if kind == "short" and last_short is not None:
            lo = max(lo, prev + 1 + last_short)
        x = lo + int(rng.integers(0, 2))
        T = sorted(set([0] + list(rng.integers(0, width + 1, size=width))))
        Kj = [x + t for t in T]
        clusters.append((kind, Kj, prev)); prev = max(Kj)
        if kind == "short":
            last_short = x; nshort += 1
    n = prev + 1; d = delta_coeffs(atoms, masses, n)
    bound = logcost2(d, head) if head else 0.0
    A = list(head); base = bound
    for kind, Kj, kappa in clusters:
        step = logcost2(d, A + Kj) - (logcost2(d, A) if A else 0.0)
        pencil = np.log(eigh(G(d, Kj), G(d, [k - kappa - 1 for k in Kj]), eigvals_only=True)[-1])
        margins[0].append(step - pencil)
        if kind == "long":
            s = max(Kj) - min(Kj) + 1
            lem = 2 * ((s - 1) * np.log(2) + 3 * M)
            margins[1].append(pencil - lem); bound += lem
        A = A + Kj
    bound += 2 * min(nshort, r) * (w + 1) * M
    margins[2].append(logcost2(d, A) - bound)
names = ["one step - pencil (Lemma 2.4)", "pencil - 2 log(2^(s-1) a b) (Lemma 2.5)", "log cost^2 - bound (Theorem 4)"]
for name, m in zip(names, margins):
    print("%-42s max %.4f  over %d cases" % (name, max(m), len(m)))
    assert max(m) <= 1e-7, name
print("all assertions passed")
