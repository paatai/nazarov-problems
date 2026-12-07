"""Finite dyadic model of the 3x3 weight (DP size-three construction) and the sparse family S of active intervals.

Grid: the 4^N cells of generation 2N of [0,1).  Weight constant on terminal intervals, hence on grid cells.
p = 2^j/sqrt(N) on exiting quarters of step-j active intervals, 2^N/sqrt(N) on step-N intervals,
b = sum_{j<N} 2^{-j/2} sum_{I in I_j} (1_{I+} - 1_{I-}).
<W z, z> = z1^2/p + (z2 - b z1)^2 + p (z3 - b z2 + b^2 z1 / 2)^2.
"""
import numpy as np


def Mmat(t):
    return np.array([[1.0, 0.0, 0.0], [-t, 1.0, 0.0], [t * t / 2.0, -t, 1.0]])


def build_grid(N):
    """Return arrays p, b on the 4^N grid cells and the list of active intervals (step j, start index, length in cells)."""
    G = 4 ** N
    p = np.zeros(G)
    b = np.zeros(G)
    actives = []  # (j, start, length) in grid units
    cur = [(0, G)]
    for j in range(N):
        nxt = []
        L = G // 4 ** j
        q = L // 4
        for (s, _) in cur:
            actives.append((j, s, L))
            # halves [s, s+2q) (minus) and [s+2q, s+4q) (plus); left quarter of each half exits, right continues
            b[s:s + 2 * q] -= 2.0 ** (-j / 2)
            b[s + 2 * q:s + 4 * q] += 2.0 ** (-j / 2)
            p[s:s + q] = 2.0 ** j / np.sqrt(N)
            p[s + 2 * q:s + 3 * q] = 2.0 ** j / np.sqrt(N)
            nxt.append((s + q, q))
            nxt.append((s + 3 * q, q))
        cur = nxt
    for (s, L) in cur:
        p[s:s + L] = 2.0 ** N / np.sqrt(N)
    return p, b, actives, cur


def weights(p, b):
    G = len(p)
    W = np.zeros((G, 3, 3))
    V = np.zeros((G, 3, 3))
    for i in range(G):
        M = Mmat(b[i])
        Mi = Mmat(-b[i])
        W[i] = M.T @ np.diag([1 / p[i], 1.0, p[i]]) @ M
        V[i] = Mi @ np.diag([p[i], 1.0, 1 / p[i]]) @ Mi.T
    return W, V


def char_all_dyadic(W, V):
    """max over ALL dyadic intervals of lambda_max(<W><V>), plus the max of tr(<W><V>)."""
    G = W.shape[0]
    best = 0.0
    besttr = 0.0
    arg = None
    L = G
    while L >= 1:
        for s in range(0, G, L):
            Wa = W[s:s + L].mean(axis=0)
            Va = V[s:s + L].mean(axis=0)
            # eigenvalues of <W>^{1/2}<V><W>^{1/2} via symmetric problem
            ew, U = np.linalg.eigh(Wa)
            R = U @ np.diag(np.sqrt(ew)) @ U.T
            lam = np.linalg.eigvalsh(R @ Va @ R).max()
            tr = np.trace(Wa @ Va)
            if lam > best:
                best, arg = lam, (s, L)
            besttr = max(besttr, tr)
        L //= 2
    return best, besttr, arg


def pairing(p, b, actives, G):
    """<L_S f, g> = sum_{I in S} |I| <f>_I . <g>_I with f = p(1,b,b^2/2), g = p(b^2/2,-b,1)."""
    f = np.stack([p, p * b, p * b * b / 2], axis=1)
    g = np.stack([p * b * b / 2, -p * b, p], axis=1)
    tot = 0.0
    terms = []
    for (j, s, L) in actives:
        fa = f[s:s + L].mean(axis=0)
        ga = g[s:s + L].mean(axis=0)
        t = (L / G) * fa @ ga
        terms.append(t)
        tot += t
    return tot, min(terms), f, g


if __name__ == "__main__":
    for N in range(2, 7):
        p, b, actives, finals = build_grid(N)
        W, V = weights(p, b)
        G = 4 ** N
        lam, tr, arg = char_all_dyadic(W, V)
        tot, mn, f, g = pairing(p, b, actives, G)
        # norms: ||f||^2_W = int <W f, f>, ||g||^2_V
        nf = np.mean(np.einsum('gi,gij,gj->g', f, W, f))
        ng = np.mean(np.einsum('gi,gij,gj->g', g, V, g))
        pR = (1 + N / 2) / np.sqrt(N)
        Gn = lambda n: sum(2.0 ** (-k) * (1 + (n - k) / 2) for k in range(n))
        formula = sum((1 + n / 2) * Gn(n) for n in range(1, N + 1)) / N
        print(f"N={N}: char_all={lam:.6f} (at start {arg[0]}, len {arg[1]} of {G}), max tr={tr:.6f}, "
              f"pairing={tot:.8f} formula={formula:.8f} min term={mn:.3e}, ||f||^2_W={nf:.8f} ||g||^2_V={ng:.8f} p_R={pR:.8f}, "
              f"ratio pairing/(|f||g|)={tot / np.sqrt(nf * ng):.6f}")
