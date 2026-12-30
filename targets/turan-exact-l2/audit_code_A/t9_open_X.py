# Curated by Paata Ivanisvili
# Hostile audit A: attempt to refute the OPEN statement (X) for n = 3, 4 (not claimed by the constructor; Section 7 reports "no ratio above 1").
# T = 1, x = 0.  For given real frequencies and density d the set E is improved by the alternating step E -> sublevel set of the extremal |p|;
# the frequencies are improved by random local search.  Mesh of M cells, midpoint rule; |E| = k/M exactly.  Own implementation.
# usage: t9_open_X.py seed n restarts steps smin      (frequencies are kept at spread >= smin during the search)
import sys
import numpy as np


def Sn(n, R):
    P = [1.0, R]
    for k in range(1, n): P.append(((2 * k + 1) * R * P[k] - k * P[k - 1]) / (k + 1))
    return sum((2 * k + 1) * P[k]**2 for k in range(n))


class X:
    def __init__(s, n, M):
        s.n, s.M = n, M; s.t = (np.arange(M) + 0.5) / M

    def basis(s, lam):
        """orthonormal basis of H_Lambda on the mesh by Gram-Schmidt in extended precision (three passes)"""
        A = np.exp(1j * np.outer(np.r_[0.0, s.t], lam - lam.mean()).astype(np.longdouble))
        Q = []
        for k in range(s.n):
            v = A[:, k].copy()
            for _ in range(3):
                for q in Q: v = v - (np.conj(q[1:]) @ v[1:]) / s.M * q
            nv = np.sqrt((np.abs(v[1:])**2).sum() / s.M)
            if nv < 1e-12: return None
            Q.append(v / nv)
        B = np.array(Q).T
        return B[1:].astype(complex), B[0].astype(complex)

    def best(s, lam, k, starts, w0=None, it=12):
        b = s.basis(lam)
        if b is None: return 0, None
        B, b0 = b; top = 0; tw = None
        for w in ([w0] if w0 is not None else []) + starts:
            last = 0
            for _ in range(it):
                sel = w > 0
                U, sg, Vh = np.linalg.svd(B[sel], full_matrices=False)
                y = (Vh @ b0.conj()) / sg                       # K = M |y|^2, extremal coefficients c = Vh^* (y/sg)
                K = float((np.abs(y)**2).sum()) * s.M
                c = Vh.conj().T @ (y / sg)
                p = np.abs(B @ c)
                if K > top: top, tw = K, w
                if K <= last * (1 + 1e-10): break
                last = K
                nw = np.zeros(s.M); nw[np.argsort(p, kind='stable')[:k]] = 1; w = nw
        return top, tw


if __name__ == '__main__':
    seed, n, R, steps = map(int, sys.argv[1:5]); smin = float(sys.argv[5]); rng = np.random.default_rng(seed); M = 900; P = X(n, M)
    # self test: K from the SVD formula against the normal equations
    lam = np.array([0.0, 2.0, 5.0, 9.0][:n]); B, b0 = P.basis(lam); w = np.zeros(M); w[300:700] = 1
    G = (B.conj().T * w) @ B / M; K1 = (b0 @ np.linalg.solve(G, b0.conj())).real
    sel = w > 0; U, sg, Vh = np.linalg.svd(B[sel], full_matrices=False); K2 = float((np.abs((Vh @ b0.conj()) / sg)**2).sum()) * M
    print('self test K: %.10e %.10e' % (K1, K2)); assert abs(K1 / K2 - 1) < 1e-8
    res = []
    for r in range(R):
        d = rng.choice([0.1, 0.3, 0.5, 0.7, 0.85, 0.95]); k = int(round(d * M)); norm = Sn(n, 2 * M / k - 1) * M / k
        kind = rng.integers(4)
        if kind == 0: lam = np.sort(rng.uniform(0, 1, n)) * rng.choice([3, 8, 20, 50])
        elif kind == 1: lam = np.arange(n) * 2 * np.pi / rng.uniform(0.2, 3) + rng.normal(size=n) * rng.choice([0, 0.3])
        elif kind == 2: lam = np.r_[rng.normal(size=n - 1) * 0.5, rng.choice([5, 12, 30]) * rng.uniform(0.5, 1)]
        else: lam = rng.integers(0, 3, n) * 2 * np.pi / rng.uniform(0.2, 1.5) + rng.normal(size=n) * 0.4
        sts = []
        w = np.zeros(M); w[-k:] = 1; sts.append(w)
        for _ in range(5):
            f = np.cos(2 * np.pi * (P.t / rng.uniform(0.08, 1.2) + rng.uniform())) + rng.normal() * P.t * 0.7
            w = np.zeros(M); w[np.argsort(f)[:k]] = 1; sts.append(w)
        if np.ptp(lam) < smin: lam = lam * smin / np.ptp(lam)
        v, tw = P.best(lam, k, sts); h = 0.3
        for it in range(steps):
            l2 = lam + rng.normal(size=n) * h * rng.choice([0.3, 1, 4])
            if np.ptp(l2) < smin or min(np.diff(np.sort(l2))) < 0.05: continue      # keep away from the confluent limit, where the ratio tends to 1
            v2, w2 = P.best(l2, k, [], tw, it=6)
            if v2 > v: v, lam, tw = v2, l2, w2; h *= 1.2
            else: h = max(0.02, h * 0.93)
        c = np.diff(np.r_[0, (tw > 0).astype(int), 0]); comp = [(round(float(a) / M, 3), round(float(b) / M, 3)) for a, b in zip(np.where(c == 1)[0], np.where(c == -1)[0])]
        res.append((v / norm, d, np.round(np.sort(lam) - lam.min(), 3).tolist(), comp[:5])); sys.stdout.flush()
    res.sort(key=lambda x: -x[0])
    print('n=%d, spread of Lambda >= %g: %d restarts, largest ratios K_E(0,0) delta/S_n(2/delta-1):' % (n, smin, R))
    for x in res[:5]: print('   %.6f  density %.2f  Lambda %s  E %s' % x)
    print('any ratio above 1 (up to the mesh error 1e-3):', res[0][0] > 1.001)
