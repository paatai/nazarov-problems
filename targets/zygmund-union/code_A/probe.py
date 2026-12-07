"""Numerical probe (evidence only) for the union-of-two-Zygmund-spectra problem.

For a finite frequency set S and a grid of G points on the circle, the discrete operator
T_E = (1/G) F^* diag(1_E) F restricted to span{e^{ixt}: x in S} has entries c(y-x) with
c = (1/G) * DFT(1_E).  We look for sets E of measure m that make lambda_min(T_E) small by
alternating: p = bottom eigenvector of T_E, E = the m*G grid points where |p| is smallest.
lambda_min(T_E)^{-1} is then a lower bound for sup_{mu(E)=m} C(E, S) (discretized).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import numpy as np
from collections import Counter


def erdos_turan(p):
    return np.array(sorted(2 * p * x + (x * x) % p for x in range(p)), dtype=np.int64)


def R_of(S):
    S = np.asarray(sorted(set(int(s) for s in S)))
    d = (S[:, None] - S[None, :]).ravel()
    d = d[d != 0]
    return Counter(d.tolist()).most_common(1)[0][1] if len(d) else 0


def T_matrix(S, E_mask, G):
    c = np.fft.fft(E_mask.astype(float)) / G  # c[k] = (1/G) sum_j 1_E(j) e^{-2 pi i k j/G}
    D = (S[None, :] - S[:, None]) % G          # entry (x,y): int_E e^{i(y-x)t}... = conj of c[y-x]
    return np.conj(c[D])


def eval_poly(S, coef, G):
    a = np.zeros(G, dtype=complex)
    a[S % G] = coef
    return np.fft.ifft(a) * G  # p(t_j) = sum_x coef_x e^{2 pi i x j/G}


def adversarial(S, m, G, rng, iters=40, starts=6):
    S = np.asarray(S, dtype=np.int64)
    best = np.inf
    k = int(round(m * G))
    for s in range(starts):
        if s == 0:
            E = np.zeros(G, bool); E[:k] = True                     # an arc
        elif s == 1:
            E = np.zeros(G, bool); E[rng.permutation(G)[:k]] = True  # random set
        else:
            coef = rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))
            v = np.abs(eval_poly(S, coef, G))
            E = np.zeros(G, bool); E[np.argsort(v)[:k]] = True
        lam_prev = np.inf
        for it in range(iters):
            T = T_matrix(S, E, G)
            w, V = np.linalg.eigh((T + T.conj().T) / 2)
            lam = w[0]
            v = np.abs(eval_poly(S, V[:, 0], G))
            E = np.zeros(G, bool); E[np.argsort(v)[:k]] = True
            if lam > lam_prev * (1 - 1e-6):
                break
            lam_prev = lam
        best = min(best, lam_prev if np.isfinite(lam_prev) else lam)
    return best


def count_small(S, E, G, thr):
    T = T_matrix(np.asarray(S), E, G)
    w = np.linalg.eigvalsh((T + T.conj().T) / 2)
    return int((w < thr).sum()), w[:5]


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    m = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    G = 1 << 15
    primes = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53]
    print(f"m={m} G={G}")
    print("p | n | single(2n) | A u (A+1) | A u B_rand(q=p) | A u B_rand(q=4) | A u A' (indep) | R(B),R(AuB)")
    for p in primes:
        A = erdos_turan(p)
        N = int(A.max()) + 1
        # single Sidon set of comparable total size 2p
        p2 = next(q for q in range(2 * p, 4 * p) if all(q % d for d in range(2, int(q ** .5) + 1)))
        single = erdos_turan(p2)[: 2 * p]
        shift = np.concatenate([A, A + 1])
        res = []
        for S in (single, shift):
            res.append(adversarial(S, m, G, rng))
        extra = []
        for q in (p, 4):
            # random displacement image, rejecting until R(B) <= 2 (cheap retries)
            for _ in range(200):
                B = A + rng.integers(1, q + 1, size=len(A))
                if len(set(B.tolist()) | set(A.tolist())) == 2 * len(A) and R_of(B) <= 2:
                    break
            res.append(adversarial(np.concatenate([A, B]), m, G, rng))
            extra.append((R_of(B), R_of(np.concatenate([A, B]))))
        Ap = np.array(sorted(2 * p * x + (3 * x * x + x) % p + 1 for x in range(p)))  # another Sidon set
        Ap = Ap[~np.isin(Ap, A)]
        res.append(adversarial(np.concatenate([A, Ap]), m, G, rng))
        print(p, len(A), " ".join(f"{r:.3e}" for r in res), extra, flush=True)
