# Curated by Paata Ivanisvili
"""Check of Theorem 16 (constructor_A5.md): one coset plus defect blocks that are short or locally sub-critical.
The matching m in {floor, ceil} is produced by the switching algorithm of the proof (state D, bit b); then the dual function of
Theorem 13 is built with lattice_defect_dual_check.run.  Floating point, evidence only."""
import sys
import numpy as np
import lattice_defect_dual_check as L13


def algo_matching(lam, isR):
    N = len(lam); m = np.full(N, np.nan); spare = {}; D = 0.0; Dmax = 0.0
    i = 0
    while i < N:
        if isR[i]:
            i += 1; continue
        e = i
        while e < N and not isR[e]:
            e += 1
        b = 1 if D <= 0 else 0
        for j in range(i, e):
            if j > i:
                if b == 1 and D >= 1 and np.floor(lam[j]) >= np.floor(lam[j - 1]) + 2:
                    b = 0
                elif b == 0 and D <= -1:
                    b = 1
            m[j] = np.floor(lam[j]) + b; D += m[j] - lam[j]; Dmax = max(Dmax, abs(D))
        idx = np.arange(i, e); used = set(m[idx].astype(int))
        assert np.all(np.diff(m[idx]) >= 1), 'matching not increasing'
        hull = np.arange(int(np.floor(lam[i])), int(np.floor(lam[e - 1])) + 2)
        free = np.array([n for n in hull if n not in used])
        for j in idx:
            nj = int(np.round(lam[j])); spare[j] = nj if nj not in used else int(free[np.argmin(np.abs(free - lam[j]))])
        i = e
    far = max(abs(spare[j] - lam[j]) for j in spare)
    print(f"   matching: max|D| = {Dmax:.2f}, max distance to spare = {far:.2f}")
    return m, spare


def psi_coeffs(lam, S, m, spare):
    """vectorized version of lattice_defect_dual_check.psi_coeffs (same formula, log-space)."""
    lS = lam[S]; mi = m[S]; out = []
    logSS = np.log(np.abs(lS[:, None] - lS[None, :]) + np.eye(len(S))); sgSS = np.sign(lS[:, None] - lS[None, :]) + np.eye(len(S))
    for a, j in enumerate(S):
        P = np.append(mi, spare[j]); d = lam[j] - P
        logc = np.log(np.abs(d)).sum() - np.log(abs(np.sin(np.pi * lam[j]))) - logSS[a].sum()
        sgc = np.prod(np.sign(d)) * np.sign(np.sin(np.pi * lam[j])) * np.prod(sgSS[a])
        num = P[:, None] - np.delete(lS, a)[None, :]; den = P[:, None] - P[None, :] + np.eye(len(P))
        x = sgc * np.prod(np.sign(num), axis=1) * np.prod(np.sign(den), axis=1) * np.pi * (-1.0) ** (P.astype(int) % 2) \
            * np.exp(logc + np.log(np.abs(num)).sum(1) - np.log(np.abs(den)).sum(1))
        out.append(dict(zip(P.astype(int), x)))
    return out


if __name__ == '__main__':
    L13.matching = algo_matching; L13.psi_coeffs = psi_coeffs
    which = sys.argv[1:] or ['1', '2']
    rng = np.random.default_rng(11)
    ph = ['random', 'alternating', 'constant', 'end point, sign by block']
    if '1' in which:
        # integer runs separated by long blocks with gap pattern 1, 1, 1.5 (irregular fractional parts), and by short defects
        A = []; x = 1.0
        for k in range(6):
            A += list(x + np.arange(10 * (k + 1))); start = A[-1] + 1.3
            A += list(start + np.cumsum(np.concatenate([[0.0], np.resize([1.0, 1.0, 1.5], 24)])))
            A += list(np.ceil(A[-1]) + 1 + np.arange(5)); A += [A[-1] + 1.4]; x = np.ceil(A[-1]) + 1
        L13.run(np.array(A), 'integer runs, sparse blocks of 25, single defects', ph, rng=rng)
    if '2' in which:
        # no lattice part at all: gaps 1, 1, 1, 1.35 (density 0.92), generic fractional parts
        A = 0.37 + np.cumsum(np.concatenate([[0.0], np.resize([1.0, 1.0, 1.0, 1.35], 90)]))
        L13.run(A, 'no coset part, gaps 1,1,1,1.35', ph, rng=rng)
