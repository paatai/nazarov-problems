"""Numerical checks for the truncated DPTV weights (Sections 5-7 of main.tex).  Evidence only.

Builds W = W_{Q,delta_0,N} explicitly (Definition 5.2) on the dyadic cells of level D = 2N+3, on which W is constant,
and checks:
  * [W] over all dyadic intervals, and the balance <W>_J <V>_J = lambda_J Id on every dyadic J (Proposition 5.3);
  * W(sigma(x)) = U W(x) U for the map sigma of Section 6.2 (Lemma 6.4(3));
  * dense norms ||T||_{L^2(W)} against the Gram formula (Proposition 3.1, Remark 3.2);
  * the identity Pi = (L_{A+} - L_{A-} + R^{-+}_A - R^{+-}_A)/2 (Lemma 6.1) and the kernel bound K_R <= 2 K_L (Lemma 6.2);
  * ||R^{-+}|| = ||R^{+-}|| over generations 1..N-1 (Lemma 6.5) and the asymmetry over generations 1..N (Remark 6.6);
  * ||Pi over generation N|| <= Q^{1/2} (Lemma 6.3).
Dense norms are exact for these weights: W is constant on level-D cells, and the conditional expectation onto level-D
step functions does not increase ||f||_{L^2(W)} and does not change the averages over dyadic intervals of level <= D.

Usage: python3 dptv_checks.py Q N q E0      (E0 = alpha_0/beta_0 >= 1, so delta_0 = q E0^{-1/2})
Single-threaded; runs in a few seconds for N <= 3.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np


def frame(phi):
    return np.array([np.cos(phi), np.sin(phi)]), np.array([-np.sin(phi), np.cos(phi)])


def mat(phi, x, y):
    a, b = frame(phi)
    return x * np.outer(a, a) + y * np.outer(b, b)


def leaf_weight(w, v):
    """Definition 5.2: (1+mu) w on the right half, (1-mu) w on the left half, for w v = lambda Id."""
    P = w @ v
    lam = np.trace(P) / 2
    assert np.linalg.norm(P - lam * np.eye(2)) <= 1e-9 * lam and lam >= 1 - 1e-12
    mu = np.sqrt(max(0.0, 1 - 1 / lam))
    return (1 + mu) * w, (1 - mu) * w


class Weight:
    def __init__(self, Q, N, q, E0):
        self.Q, self.N, self.q, self.r = Q, N, q, 2.0 - 1.0 / Q
        self.D = 2 * N + 3
        self.cells = np.zeros((2 ** self.D, 2, 2))
        al, be = np.sqrt(E0), 1.0 / np.sqrt(E0)
        als, bes = Q / be, Q / al
        self.gen = []
        for n in range(N + 1):
            d2 = q * q * be / al
            at, bt = (al - d2 * be) / (1 - d2), (be - d2 * al) / (1 - d2)
            ats, bts = (als - d2 * bes) / (1 - d2), (bes - d2 * als) / (1 - d2)
            s = at * bts / Q
            self.gen.append(dict(al=al, be=be, als=als, bes=bes, th=np.arctan(np.sqrt(d2)),
                                 at=at, bt=bt, ats=ats, bts=bts, s=s))
            al, bes, als, be = self.r * at, bts / (s * self.r), self.r * ats, bt / (s * self.r)
        self.S = []          # (generation, key, address); key = (level, index)
        self.leaves = {}     # address -> key; terminal leaves have addresses (word, eps', 't')
        self.build((0, 0), 0, 0.0, ())

    def fill(self, key, Wval):
        lev, i = key
        k = self.D - lev
        self.cells[i << k:(i + 1) << k] = Wval

    def put_leaf(self, key, w, v, address):
        Wp, Wm = leaf_weight(w, v)
        lev, i = key
        self.fill((lev + 1, 2 * i + 1), Wp)
        self.fill((lev + 1, 2 * i), Wm)
        self.leaves[address] = key

    def build(self, key, n, phi, word):
        g = self.gen[n]
        self.S.append((n, key, word))
        lev, i = key
        if n == self.N:
            self.put_leaf(key, mat(phi, g['bes'], g['als']), mat(phi, g['al'], g['be']), word)
            return
        r, s, th = self.r, g['s'], g['th']
        for e, (child, ph) in ((-1, ((lev + 1, 2 * i), phi - th)), (+1, ((lev + 1, 2 * i + 1), phi + th))):
            cl, ci = child
            Vt = mat(ph, (2 - r) * g['at'], (2 - 1 / (s * r)) * g['bt'])
            Wt = mat(ph, (2 - 1 / (s * r)) * g['bts'], (2 - r) * g['ats'])
            self.put_leaf((cl + 1, 2 * ci), Wt, Vt, (word, e, 't'))
            self.build((cl + 1, 2 * ci + 1), n + 1, ph, word + (e,))

    def avg(self, key, inverse=False):
        lev, i = key
        k = self.D - lev
        blk = self.cells[i << k:(i + 1) << k]
        return np.linalg.inv(blk).mean(axis=0) if inverse else blk.mean(axis=0)


def a2_and_balance(G):
    best, worst = 0.0, 0.0
    for lev in range(G.D + 1):
        for i in range(2 ** lev):
            w, v = G.avg((lev, i)), G.avg((lev, i), True)
            P = w @ v
            lam = np.trace(P) / 2
            best = max(best, np.abs(np.linalg.eigvals(P)).max())
            worst = max(worst, np.linalg.norm(P - lam * np.eye(2)) / lam)
    return best, worst


def sigma_check(G):
    """Max over cells of |W(sigma x) - U W(x) U| / |W(x)|, with U = a0 a0^* - b0 b0^*, a0 = e1, b0 = e2."""
    U = np.diag([1.0, -1.0])
    flip = lambda word: tuple(-e for e in word)
    worst = 0.0
    for addr, key in G.leaves.items():
        if len(addr) == 3 and addr[2] == 't':
            img = G.leaves[(flip(addr[0]), -addr[1], 't')]
        else:
            img = G.leaves[flip(addr)]
        (l1, i1), (l2, i2) = key, img
        k = G.D - l1
        A = G.cells[i1 << k:(i1 + 1) << k]
        B = G.cells[i2 << k:(i2 + 1) << k]
        for c in range(len(A)):
            worst = max(worst, np.linalg.norm(B[c] - U @ A[c] @ U) / np.linalg.norm(A[c]))
    return worst


def op_matrix(G, pairs):
    """Matrix of T f = sum c <f>_A 1_B on level-D cell values."""
    n = 2 ** G.D
    T = np.zeros((n, n))
    for (A, B, c) in pairs:
        (la, ia), (lb, ib) = A, B
        ka, kb = G.D - la, G.D - lb
        T[ib << kb:(ib + 1) << kb, ia << ka:(ia + 1) << ka] += c / (2 ** ka)
    return T


def dense_norm(G, T):
    n = 2 ** G.D
    Wh = np.zeros((2 * n, 2 * n)); Wmh = np.zeros((2 * n, 2 * n))
    for c in range(n):
        ev, Uc = np.linalg.eigh(G.cells[c])
        Wh[2 * c:2 * c + 2, 2 * c:2 * c + 2] = (Uc * np.sqrt(ev)) @ Uc.T
        Wmh[2 * c:2 * c + 2, 2 * c:2 * c + 2] = (Uc / np.sqrt(ev)) @ Uc.T
    return np.linalg.norm(Wh @ np.kron(T, np.eye(2)) @ Wmh, 2)


def gram_norm(G, pairs):
    """Remark 3.2 with b_k = c_k 1_{B_k}, a_k = 1_{A_k}/|A_k|."""
    m = len(pairs)
    GW = np.zeros((2 * m, 2 * m)); GV = np.zeros((2 * m, 2 * m))
    length = lambda key: 2.0 ** (-key[0])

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
                GW[2 * p:2 * p + 2, 2 * k:2 * k + 2] = c1 * c2 * length(Z) * G.avg(Z)
            Z = inter(A1, A2)
            if Z is not None:
                GV[2 * p:2 * p + 2, 2 * k:2 * k + 2] = length(Z) * G.avg(Z, True) / (length(A1) * length(A2))
    ev, Uv = np.linalg.eigh((GV + GV.T) / 2)
    S = (Uv * np.sqrt(np.maximum(ev, 0))) @ Uv.T
    M = S @ GW @ S
    return np.sqrt(np.linalg.eigvalsh((M + M.T) / 2)[-1])


def main():
    Q = float(sys.argv[1]) if len(sys.argv) > 1 else 50.0
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    q = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3
    E0 = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
    G = Weight(Q, N, q, E0)
    print(f"Q={Q:g} N={N} q={q:g} E0=alpha0/beta0={E0:g} (delta0={q / np.sqrt(E0):g}) cells=2^{G.D}")
    print(f"  min over n of 2 s_n - 1/r = {min(2 * g['s'] - 1 / G.r for g in G.gen[:N]):.6f} (must be >= 1)")
    a2, nb = a2_and_balance(G)
    print(f"  [W] over all dyadic intervals = {a2:.9f};  max_J |W_J V_J - lambda_J Id| / lambda_J = {nb:.1e}")
    print(f"  max_x |W(sigma x) - U W(x) U| / |W(x)| = {sigma_check(G):.1e}")
    ch = lambda key, e: (key[0] + 1, 2 * key[1] + e)
    fams = {'S^(N) = gen 0..N': [k for (n, k, _) in G.S],
            'S_<   = gen 1..N': [k for (n, k, _) in G.S if n >= 1],
            "S'_<  = gen 1..N-1": [k for (n, k, _) in G.S if 1 <= n <= N - 1]}
    for name, A in fams.items():
        ops = {'L_A': [(I, I, 1.0) for I in A],
               'L_A+': [(ch(I, 1), ch(I, 1), 1.0) for I in A],
               'L_A-': [(ch(I, 0), ch(I, 0), 1.0) for I in A],
               'R-+_A': [(ch(I, 0), ch(I, 1), 1.0) for I in A],
               'R+-_A': [(ch(I, 1), ch(I, 0), 1.0) for I in A],
               'Pi_A': [(I, ch(I, 1), 1.0) for I in A] + [(I, ch(I, 0), -1.0) for I in A]}
        print(f"  family {name} ({len(A)} intervals):")
        mats = {}
        for op, pairs in ops.items():
            T = op_matrix(G, pairs); mats[op] = T
            nd, ng = dense_norm(G, T), gram_norm(G, pairs)
            print(f"    {op:6s} dense = {nd:12.6f}  Gram = {ng:12.6f}  rel.diff = {abs(nd - ng) / nd:.1e}  norm/Q = {nd / Q:.4f}")
        rhs = 0.5 * (mats['L_A+'] - mats['L_A-'] + mats['R-+_A'] - mats['R+-_A'])
        print(f"    Lemma 6.1: max|Pi - (L+ - L- + R-+ - R+-)/2| = {np.abs(mats['Pi_A'] - rhs).max():.1e};  "
              f"Lemma 6.2: min K_R = {min(mats['R-+_A'].min(), mats['R+-_A'].min()):.1e}, "
              f"max(K_R - 2K_L) = {max((mats['R-+_A'] - 2 * mats['L_A']).max(), (mats['R+-_A'] - 2 * mats['L_A']).max()):.1e}")
    SN = [k for (n, k, _) in G.S if n == N]
    TN = op_matrix(G, [(I, ch(I, 1), 1.0) for I in SN] + [(I, ch(I, 0), -1.0) for I in SN])
    print(f"  Lemma 6.3: ||Pi over gen N|| = {dense_norm(G, TN):.6f} <= Q^(1/2) = {np.sqrt(Q):.6f}")


if __name__ == "__main__":
    main()
