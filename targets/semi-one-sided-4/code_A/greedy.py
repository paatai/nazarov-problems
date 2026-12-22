# Curated by Paata Ivanisvili
# Greedy adversarial search for heads K in [1,R] that maximize cost(K) for a fixed F and L (float64; checked with arb below).
import sys, math, time
sys.path.insert(0, '.')
import numpy as np
from cost import psi_minus_nu, delta_series, cost, threshold_intervals

def delta_float(comp, L, Q):
    beta, s = psi_minus_nu(comp, Q)
    d = delta_series(s, L, Q)
    return beta, np.array([complex(float(z.real), float(z.imag)) for z in d])

def greedy(delta, R, nmax):
    # vectors r_k (k=1..R) of length R+1: r_k[p] = delta[k-p], p<=k
    M = np.zeros((R + 1, R + 1), dtype=complex)        # column k = r_k
    for k in range(R + 1):
        M[:k + 1, k] = delta[k::-1]
    e0 = np.zeros(R + 1, dtype=complex); e0[0] = 1
    Qb = np.zeros((R + 1, 0), dtype=complex)
    K = []; out = []
    y = e0.copy()
    for step in range(nmax):
        C = M[:, 1:] - Qb @ (Qb.conj().T @ M[:, 1:])     # residuals of r_1..r_R
        C = C - Qb @ (Qb.conj().T @ C)
        nrm = np.linalg.norm(C, axis=0)
        gain = np.abs(y.conj() @ C) ** 2 / np.maximum(nrm, 1e-300) ** 2
        for k in K:
            gain[k - 1] = -1
        kb = int(np.argmax(gain)) + 1
        q = C[:, kb - 1] / nrm[kb - 1]
        Qb = np.hstack([Qb, q[:, None]])
        y = e0 - Qb @ (Qb.conj().T @ e0)
        K.append(kb)
        out.append((kb, -0.5 * math.log(np.linalg.norm(y) ** 2)))
    return out

if __name__ == '__main__':
    t0 = time.time()
    R = 240
    sets = {
        'halfcircle': [(0.25, 0.75)],
        'arc0.25': [(0.375, 0.625)],
    }
    rng = np.random.default_rng(3)
    # threshold set of a random multiscale sum
    ks = [3, 7, 16, 37, 85, 197]
    sets['thresh'] = threshold_intervals(ks, rng.uniform(0, 6.3, len(ks)), 0.25)
    # random union of 40 short arcs of total length 0.25
    cen = np.sort(rng.uniform(0, 1, 40)); w = rng.dirichlet(np.ones(40)) * 0.25
    sets['randarcs'] = [(c, c + l) for c, l in zip(cen, w)]
    for name, comp in sets.items():
        for L in (20.0, 40.0):
            beta, d = delta_float(comp, L, R)
            res = greedy(d, R, 12)
            growth = math.log(np.linalg.norm(d))
            s = " ".join("%d:%.2f" % (k, c) for k, c in res)
            print("%-10s beta=%.3f L=%g growth(log)=%.2f | greedy k:logcost %s [%.0fs]" % (name, beta, L, growth, s, time.time() - t0), flush=True)
