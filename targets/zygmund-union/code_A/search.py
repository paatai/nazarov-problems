"""Local search over the second spectrum B (evidence only).

Minimizes the adversarial lambda_min(T_E) (see probe.py) over sets B with R(B) <= Rmax, B disjoint from A,
for A an Erdos-Turan Sidon set.  Usage: python3 search.py p m iters seed
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import numpy as np
from probe import erdos_turan, R_of, T_matrix, eval_poly


def descend(S, E, m, G, iters=25):
    k = int(round(m * G))
    lam_best, E_best = np.inf, E
    for _ in range(iters):
        T = T_matrix(S, E, G)
        w, V = np.linalg.eigh((T + T.conj().T) / 2)
        if w[0] < lam_best * (1 - 1e-6):
            lam_best, E_best = w[0], E
        else:
            break
        v = np.abs(eval_poly(S, V[:, 0], G))
        E = np.zeros(G, bool); E[np.argsort(v)[:k]] = True
    return lam_best, E_best


def objective(S, m, G, rng, E_warm=None, starts=3):
    k = int(round(m * G))
    best, bestE = np.inf, None
    inits = []
    if E_warm is not None:
        inits.append(E_warm)
    E = np.zeros(G, bool); E[:k] = True; inits.append(E)
    for _ in range(starts):
        coef = rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))
        v = np.abs(eval_poly(S, coef, G))
        E = np.zeros(G, bool); E[np.argsort(v)[:k]] = True; inits.append(E)
    for E in inits:
        lam, Eb = descend(S, E, m, G)
        if lam < best:
            best, bestE = lam, Eb
    return best, bestE


if __name__ == "__main__":
    p = int(sys.argv[1]); m = float(sys.argv[2]); iters = int(sys.argv[3]); seed = int(sys.argv[4])
    Rmax = 2
    rng = np.random.default_rng(seed)
    A = erdos_turan(p)
    N = int(A.max()) + 1
    G = 1 << int(np.ceil(np.log2(8 * N)))
    Aset = set(A.tolist())
    B = A + 1                                   # start from the shifted copy
    cur, curE = objective(np.concatenate([A, B]), m, G, rng)
    single, _ = objective(erdos_turan(next(q for q in range(2 * p, 4 * p)
                                            if all(q % d for d in range(2, int(q ** .5) + 1))))[:2 * p], m, G, rng)
    print(f"p={p} m={m} G={G} start(A u A+1)={cur:.3e} single(2p)={single:.3e}", flush=True)
    for it in range(iters):
        Bn = B.copy()
        j = rng.integers(len(B))
        if rng.random() < 0.7:
            Bn[j] = A[rng.integers(len(A))] + rng.integers(-p, p + 1)
        else:
            Bn[j] = rng.integers(0, N + p)
        if int(Bn[j]) in Aset or len(set(Bn.tolist())) < len(Bn) or R_of(Bn) > Rmax:
            continue
        val, Ev = objective(np.concatenate([A, Bn]), m, G, rng, E_warm=curE, starts=1)
        if val < cur:
            B, cur, curE = Bn, val, Ev
        if it % 50 == 0:
            print(f"  it={it} best={cur:.3e} R(B)={R_of(B)} R(AuB)={R_of(np.concatenate([A, B]))}", flush=True)
    final, _ = objective(np.concatenate([A, B]), m, G, rng, E_warm=curE, starts=6)
    print(f"p={p} final={final:.3e} single={single:.3e} ratio={final / single:.3f} R(AuB)={R_of(np.concatenate([A, B]))}")
    np.savetxt(f"bestB_p{p}_m{m}.txt", np.sort(B), fmt="%d")
