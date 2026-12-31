# Curated by Paata Ivanisvili
# Own test of the new sentence in Section 6(c): alternating minimization for given Lambda and gamma, any number of arcs.
# A = set of measure gamma where |p| is smallest; p = eigenvector of the smallest eigenvalue on A; and so on.
import numpy as np

rng = np.random.default_rng(21)
G = 1024
t = np.arange(G) / G


def smallest(freq, gam, starts=6, it=60):
    V = np.exp(2j * np.pi * np.outer(t, freq))
    m = gam * G
    best = 9.0
    for s in range(starts):
        c = rng.normal(size=len(freq)) + 1j * rng.normal(size=len(freq))
        old = 9.0
        for _ in range(it):
            o = np.argsort(np.abs(V @ c) ** 2, kind="stable")
            w = np.zeros(G)
            k = int(np.floor(m + 1e-9))
            w[o[:k]] = 1
            if k < G:
                w[o[k]] = m - k
            e, U = np.linalg.eigh((V.conj().T * w) @ V / G)
            c = U[:, 0]
            if old - e[0] < 1e-12:
                break
            old = e[0]
        best = min(best, e[0])
    return best


cnt = low = prog = 0
worstn = 9.0
worst = 9.0
worstq = 9.0
for n in range(3, 9):
    for gam in (0.3, 0.45, 0.6, 0.75, 0.9):
        ref = smallest(list(range(n)), gam, 12)
        bd = 2 / (1 + (1 / np.tan(np.pi * gam / 4)) ** (2 * n))
        if ref < 1e-8:
            continue
        for _ in range(120):
            span = int(rng.integers(n, 3 * n + 4))
            fr = np.sort(rng.choice(np.arange(1, span + 1), n - 1, replace=False))
            fr = [0] + list(fr)
            v = smallest(fr, gam, 3)
            cnt += 1
            worst = min(worst, v / ref)
            worstq = min(worstq, v / bd)
            isprog = len(set(np.diff(fr))) == 1
            if v < ref * (1 - 1e-6):
                low += 1
                prog += isprog
                if not isprog:
                    print("   below, not a progression:", n, gam, [int(q) for q in fr], v / ref)
            if not isprog:
                worstn = min(worstn, v / ref)
print("pairs (Lambda, gamma): %d, n = 3,...,8, Lambda in an interval of length at most 3n+4" % cnt)
print("smallest quotient (value for Lambda)/(value for n consecutive integers): %.8f; number of pairs below 1-1e-6: %d" % (worst, low))
print("of these pairs, progressions (same value up to the grid error of the end points): %d; smallest quotient for sets that are not progressions: %.6f" % (prog, worstn))
print("smallest quotient (value for Lambda)/(bound of the question): %.5f (must be >= 1 if the answer is yes)" % worstq)
