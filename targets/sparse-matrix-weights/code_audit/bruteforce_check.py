"""Hostile-audit cross-checks (N031).  Single-threaded numpy.

1. Build the DPTV weight explicitly on a dyadic grid of depth D = 2N+3 (cells where W is constant), including the
   Lemma 3.4 completions on terminal intervals and on the last stopping generation.
2. Brute force: ||T||_{L^2(W)} = || Wc^{1/2} T Wc^{-1/2} || on step functions of level D (exact, since W is constant on
   cells and conditional expectation onto level-D step functions does not increase ||f||_W and preserves the averages).
3. Compare with the Gram formula rho(G_W G_V) (constructor A, Prop. 1.1) computed from the averages.
4. Check [W]^dy over all dyadic intervals, balance <W>_J<V>_J in R_+ Id on every dyadic J, Lemma 4.1 identity,
   kernel domination 0 <= K_{R-+} <= 2 K_{L_S}.
Usage: python3 bruteforce_check.py Q N q
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np


def mat(phi, x, y):
    c, s = np.cos(phi), np.sin(phi)
    a = np.array([c, s]); b = np.array([-s, c])
    return x * np.outer(a, a) + y * np.outer(b, b)


def stop_completion(w, v):
    """DPTV Lemma 3.4: W = w^{1/2}(I +- Delta)w^{1/2} on right/left child, Delta^2 = I - (w^{1/2} v w^{1/2})^{-1}."""
    ev, U = np.linalg.eigh(w)
    wh = (U * np.sqrt(ev)) @ U.T
    m = wh @ v @ wh
    D2 = np.eye(2) - np.linalg.inv(m)
    e2, U2 = np.linalg.eigh((D2 + D2.T) / 2)
    D = (U2 * np.sqrt(np.maximum(e2, 0))) @ U2.T
    return wh @ (np.eye(2) + D) @ wh, wh @ (np.eye(2) - D) @ wh   # (right child I_+, left child I_-)


class DPTVGrid:
    def __init__(self, Q, N, q=0.1, E0=1.0):
        self.Q, self.N, self.q = Q, N, q
        self.D = 2 * N + 3
        self.cells = np.zeros((2 ** self.D, 2, 2))
        self.r = 2.0 - 1.0 / Q
        al, be = np.sqrt(E0), 1.0 / np.sqrt(E0)
        als, bes = Q / be, Q / al
        self.gen = []
        for n in range(N + 1):
            d2 = q * q * be / al
            at, bt = (al - d2 * be) / (1 - d2), (be - d2 * al) / (1 - d2)
            ats, bts = (als - d2 * bes) / (1 - d2), (bes - d2 * als) / (1 - d2)
            s = at * bts / Q
            self.gen.append(dict(al=al, be=be, als=als, bes=bes, th=np.arctan(np.sqrt(d2)), at=at, bt=bt, ats=ats, bts=bts, s=s))
            al, bes, als, be = self.r * at, bts / (s * self.r), self.r * ats, bt / (s * self.r)
        self.S = []      # (n, (level, index))
        self.build((0, 0), 0, 0.0)

    def fill(self, key, Wval):
        lev, i = key
        k = self.D - lev
        self.cells[i << k:(i + 1) << k] = Wval

    def build(self, key, n, phi):
        g = self.gen[n]
        self.S.append((n, key))
        lev, i = key
        V = mat(phi, g['al'], g['be']); W = mat(phi, g['bes'], g['als'])
        if n == self.N:
            Wp, Wm = stop_completion(W, V)
            self.fill((lev + 1, 2 * i + 1), Wp); self.fill((lev + 1, 2 * i), Wm)
            return
        r, s, th = self.r, g['s'], g['th']
        for child, ph in (((lev + 1, 2 * i), phi - th), ((lev + 1, 2 * i + 1), phi + th)):
            cl, ci = child
            term = (cl + 1, 2 * ci)
            Vt = mat(ph, (2 - r) * g['at'], (2 - 1 / (s * r)) * g['bt'])
            Wt = mat(ph, (2 - 1 / (s * r)) * g['bts'], (2 - r) * g['ats'])
            Wp, Wm = stop_completion(Wt, Vt)
            tl, ti = term
            self.fill((tl + 1, 2 * ti + 1), Wp); self.fill((tl + 1, 2 * ti), Wm)
            self.build((cl + 1, 2 * ci + 1), n + 1, ph)

    def avg(self, key, which='W'):
        lev, i = key
        k = self.D - lev
        blk = self.cells[i << k:(i + 1) << k]
        if which == 'W':
            return blk.mean(axis=0)
        return np.linalg.inv(blk).mean(axis=0)


def a2_and_balance(G):
    best, worst_nonbal = 0.0, 0.0
    for lev in range(G.D + 1):
        for i in range(2 ** lev):
            w = G.avg((lev, i), 'W'); v = G.avg((lev, i), 'V')
            ev, U = np.linalg.eigh(w)
            wh = (U * np.sqrt(ev)) @ U.T
            best = max(best, np.linalg.eigvalsh(wh @ v @ wh).max())
            P = w @ v
            lam = np.trace(P) / 2
            worst_nonbal = max(worst_nonbal, np.linalg.norm(P - lam * np.eye(2)) / lam)
    return best, worst_nonbal


def op_matrix(G, pairs):
    """Scalar matrix of T = sum_k <f>_{A_k} 1_{B_k} * coef on level-D cells (acting on cell values)."""
    n = 2 ** G.D
    T = np.zeros((n, n))
    for (A, B, c) in pairs:
        la, ia = A; lb, ib = B
        ka, kb = G.D - la, G.D - lb
        T[ib << kb:(ib + 1) << kb, ia << ka:(ia + 1) << ka] += c / (2 ** ka)
    return T


def weighted_norm(G, T):
    n = 2 ** G.D
    Wh = np.zeros((2 * n, 2 * n)); Wmh = np.zeros((2 * n, 2 * n))
    for c in range(n):
        ev, U = np.linalg.eigh(G.cells[c])
        Wh[2*c:2*c+2, 2*c:2*c+2] = (U * np.sqrt(ev)) @ U.T
        Wmh[2*c:2*c+2, 2*c:2*c+2] = (U / np.sqrt(ev)) @ U.T
    TT = np.kron(T, np.eye(2))
    return np.linalg.norm(Wh @ TT @ Wmh, 2)


def gram_norm(G, pairs):
    """Gram formula with b_k = c_k 1_{B_k}, a_k = 1_{A_k}/|A_k| (Cor. 1.2)."""
    m = len(pairs)
    GW = np.zeros((2 * m, 2 * m)); GV = np.zeros((2 * m, 2 * m))
    L = lambda key: 2.0 ** (-key[0])

    def inter(X, Y):
        (lx, ix), (ly, iy) = X, Y
        if lx <= ly and (iy >> (ly - lx)) == ix:
            return Y
        if ly <= lx and (ix >> (lx - ly)) == iy:
            return X
        return None
    for p, (A1, B1, c1) in enumerate(pairs):
        for k, (A2, B2, c2) in enumerate(pairs):
            Z = inter(B1, B2)
            if Z is not None:
                GW[2*p:2*p+2, 2*k:2*k+2] = c1 * c2 * L(Z) * G.avg(Z, 'W')
            Z = inter(A1, A2)
            if Z is not None:
                GV[2*p:2*p+2, 2*k:2*k+2] = L(Z) * G.avg(Z, 'V') / (L(A1) * L(A2))
    ev, U = np.linalg.eigh((GV + GV.T) / 2)
    S = (U * np.sqrt(np.maximum(ev, 0))) @ U.T
    M = S @ GW @ S
    return np.sqrt(np.linalg.eigvalsh((M + M.T) / 2)[-1])


if __name__ == "__main__":
    Q = float(sys.argv[1]) if len(sys.argv) > 1 else 50.0
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    q = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3
    G = DPTVGrid(Q, N, q=q)
    a2, nb = a2_and_balance(G)
    print(f"Q={Q} N={N} q={q} D={G.D}: [W]^dy over ALL dyadic intervals = {a2:.6f}; max relative non-balance |P-tr/2 I|/(tr/2) = {nb:.2e}")
    Sall = [k for (_, k) in G.S]
    Sl = [k for (n, k) in G.S if n > 0]            # DPTV's S_< = S minus I^0
    ch = lambda key, e: (key[0] + 1, 2 * key[1] + e)
    fam = {
        'L_S': [(I, I, 1.0) for I in Sall],
        'L_S+': [(ch(I, 1), ch(I, 1), 1.0) for I in Sl],
        'L_S-': [(ch(I, 0), ch(I, 0), 1.0) for I in Sl],
        'R_-+': [(ch(I, 0), ch(I, 1), 1.0) for I in Sl],
        'R_+-': [(ch(I, 1), ch(I, 0), 1.0) for I in Sl],
        'Pi': [(I, ch(I, 1), 1.0) for I in Sl] + [(I, ch(I, 0), -1.0) for I in Sl],
    }
    mats = {}
    for name, pairs in fam.items():
        T = op_matrix(G, pairs); mats[name] = T
        nb_ = weighted_norm(G, T)
        if name != 'Pi':
            ng = gram_norm(G, pairs)
            print(f"  {name:5s}: brute-force ||T|| = {nb_:.10g}   Gram formula = {ng:.10g}   rel.diff = {abs(nb_-ng)/nb_:.1e}   ||T||/Q = {nb_/Q:.4f}")
        else:
            print(f"  {name:5s}: brute-force ||T|| = {nb_:.10g}   ||T||/Q = {nb_/Q:.4f}")
    lhs = mats['Pi']; rhs = 0.5 * (mats['L_S+'] - mats['L_S-'] + mats['R_-+'] - mats['R_+-'])
    print(f"  Lemma 4.1 identity (DPTV S_<): max|Pi - (L+ - L- + R-+ - R+-)/2| = {np.abs(lhs-rhs).max():.1e}")
    K = mats['R_-+']; KL = mats['L_S']
    print(f"  kernel domination: min K_R = {K.min():.2e}, max(K_R - 2 K_L) = {(K-2*KL).max():.2e}")
