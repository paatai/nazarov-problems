"""Killer test 2: the sparse operator L_I on the real 2x2 weight of Domelevo-Petermichl, arXiv:2611.29784, Section 3
("a finite weight on two continuing branches"), which attains Q sqrt(log Q) for the alternating martingale multiplier.

Weight: N steps, s = 1-1/N; active I at step j (length 4^-j); in each half of I the right child continues, the left exits.
Masses (half of sign w = +-1, bias a = a(path) in [0,1/4]):  exiting grandchild p: (1-s)/2, q: (1-s)(1+w a)/2;
continuing grandchild p: s/2, q: s(1+w a)/2.  p, q constant on terminal intervals; d_I = sqrt(p_I q_I);
b = sum_I sqrt(N)/d_I (1_{I+} - 1_{I-});  W = [[1/p + q b^2, -q b], [-q b, q]],  V = W^{-1} = [[p, p b], [p b, 1/q + p b^2]].
Sparse family: I = active intervals at steps 0..N-1 (1/2-sparse: E_I = the two exiting grandchildren).

Computed exactly by tree recursion: all averages, [W]^dy (over all dyadic intervals), the local testing constants
T_W, T_V of L_I at every J in I (= T_loc, both directions), and for small N the norm ||L_I||_{L^2(W)} by the Gram formula.
Biases: 'zero', 'max' (a = 1/4), 'random', 'bellman' (the predictable maximizers of DP's Remark in Section 4).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np


def bellman_tables(N, zmax=40.0, nz=4001, na=51):
    z = np.linspace(0, zmax, nz)
    A = np.linspace(0, 0.25, na)
    v = [z ** 2]
    pol = [None]
    for k in range(1, N + 1):
        zp = (z[:, None] + A[None, :]) * np.sqrt(1 + A[None, :])
        zm = (z[:, None] + A[None, :]) * np.sqrt(1 - A[None, :])
        val = 0.5 * (np.interp(zp, z, v[-1], right=np.nan) + np.interp(zm, z, v[-1]))
        val = np.where(np.isnan(val), -np.inf, val)
        idx = np.argmax(val, axis=1)
        v.append(val[np.arange(nz), idx])
        pol.append(A[idx])
    return z, v, pol


def build(N, bias='bellman', seed=0):
    s = 1 - 1 / N
    rng = np.random.default_rng(seed)
    if bias == 'bellman':
        zg, vt, pol = bellman_tables(N)
    # top-down: per level j, arrays over the 2^j active nodes (children of node k: 2k (w=-1), 2k+1 (w=+1))
    Lam, B, Z = [np.ones(1)], [np.zeros(1)], [np.zeros(1)]
    a_lv, c_lv = [], []
    for j in range(N):
        pj = (2 * s) ** j
        q = pj * Lam[j]
        d = np.sqrt(pj * q)
        c = np.sqrt(N) / d
        if bias == 'zero':
            a = np.zeros_like(q)
        elif bias == 'max':
            a = np.full_like(q, 0.25)
        elif bias == 'random':
            a = rng.uniform(0, 0.25, q.shape)
        else:
            a = np.interp(Z[j], zg, pol[N - j])
        a_lv.append(a); c_lv.append(c)
        w = np.array([-1.0, 1.0])
        Lam.append((Lam[j][:, None] * (1 + w[None, :] * a[:, None])).reshape(-1))
        B.append((B[j][:, None] + w[None, :] * c[:, None]).reshape(-1))
        Z.append(((Z[j] + a)[:, None] * np.sqrt(1 + w[None, :] * a[:, None])).reshape(-1))
    # bottom-up integrals over active nodes: P, Qm, A1 = int q u, A2 = int q u^2, B2 = int p u^2, R = int 1/p, S = int 1/q
    pN = (2 * s) ** N
    qN = pN * Lam[N]
    lenN = 4.0 ** (-N)
    P = [None] * (N + 1); Qm = [None] * (N + 1); A1 = [None] * (N + 1); A2 = [None] * (N + 1)
    B2 = [None] * (N + 1); Rr = [None] * (N + 1); Ss = [None] * (N + 1)
    P[N] = np.full(qN.shape, pN * lenN); Qm[N] = qN * lenN
    A1[N] = np.zeros_like(qN); A2[N] = np.zeros_like(qN); B2[N] = np.zeros_like(qN)
    Rr[N] = np.full(qN.shape, lenN / pN); Ss[N] = lenN / qN
    for j in range(N - 1, -1, -1):
        pj = (2 * s) ** j
        q = pj * Lam[j]
        a, c = a_lv[j], c_lv[j]
        le = 4.0 ** (-(j + 1))
        ch = lambda X: X.reshape(-1, 2)
        P[j] = np.full(q.shape, pj * 4.0 ** (-j)); Qm[j] = q * 4.0 ** (-j)
        A1c, A2c, B2c, Rc, Sc = ch(A1[j + 1]), ch(A2[j + 1]), ch(B2[j + 1]), ch(Rr[j + 1]), ch(Ss[j + 1])
        A1[j] = c * Qm[j] * a + A1c.sum(1)
        A2[j] = c ** 2 * Qm[j] + (2 * c * (A1c[:, 1] - A1c[:, 0])) + A2c.sum(1)
        B2[j] = c ** 2 * P[j] + B2c.sum(1)
        pe = 2 * (1 - s) * pj
        qe_m, qe_p = 2 * (1 - s) * (1 - a) * q, 2 * (1 - s) * (1 + a) * q
        Rr[j] = 2 * le / pe + Rc.sum(1)
        Ss[j] = le / qe_m + le / qe_p + Sc.sum(1)
    return dict(N=N, s=s, Lam=Lam, B=B, a=a_lv, c=c_lv, P=P, Qm=Qm, A1=A1, A2=A2, B2=B2, R=Rr, S=Ss)


def averages(D, j):
    """<W>_I, <V>_I for the active nodes of level j (arrays of shape (2^j, 2, 2))."""
    P, Qm, A1, A2, B2, R, S, B = (D[k][j] for k in ('P', 'Qm', 'A1', 'A2', 'B2', 'R', 'S', 'B'))
    L = 4.0 ** (-j)
    V = np.stack([np.stack([P, B * P], -1), np.stack([B * P, S + B ** 2 * P + B2], -1)], -2) / L
    qb = B * Qm + A1
    W = np.stack([np.stack([R + B ** 2 * Qm + 2 * B * A1 + A2, -qb], -1), np.stack([-qb, Qm], -1)], -2) / L
    return W, V


def child_integrals(D, j, Bshift):
    """integrals of W and V over the active nodes of level j+1, with ancestral constant B replaced by Bshift."""
    P, Qm, A1, A2, B2, R, S = (D[k][j + 1] for k in ('P', 'Qm', 'A1', 'A2', 'B2', 'R', 'S'))
    B = Bshift
    V = np.stack([np.stack([P, B * P], -1), np.stack([B * P, S + B ** 2 * P + B2], -1)], -2)
    qb = B * Qm + A1
    W = np.stack([np.stack([R + B ** 2 * Qm + 2 * B * A1 + A2, -qb], -1), np.stack([-qb, Qm], -1)], -2)
    return W, V


def Mmax(W, V):
    ev, U = np.linalg.eigh(W)
    sW = np.einsum('...ij,...j,...kj->...ik', U, np.sqrt(ev), U)
    return np.linalg.eigvalsh(sW @ V @ sW).max()


def a2_char(D):
    N, s = D['N'], D['s']
    best = 1.0
    for j in range(N):
        W, V = averages(D, j)
        best = max(best, Mmax(W, V))
        # halves: exiting grandchild (constant) + continuing grandchild
        pj = (2 * s) ** j
        q = pj * D['Lam'][j]
        a, c, B = D['a'][j], D['c'][j], D['B'][j]
        le = 4.0 ** (-(j + 1))
        Wc, Vc = child_integrals(D, j, D['B'][j + 1])
        Wc = Wc.reshape(-1, 2, 2, 2); Vc = Vc.reshape(-1, 2, 2, 2)
        for k, w in enumerate((-1.0, 1.0)):
            pe, qe, be = 2 * (1 - s) * pj, 2 * (1 - s) * (1 + w * a) * q, B + w * c
            Ve = le * np.stack([np.stack([np.full_like(qe, pe), pe * be], -1), np.stack([pe * be, 1 / qe + pe * be ** 2], -1)], -2)
            We = le * np.stack([np.stack([1 / pe + qe * be ** 2, -qe * be], -1), np.stack([-qe * be, qe], -1)], -2)
            best = max(best, Mmax((We + Wc[:, k]) / (2 * le), (Ve + Vc[:, k]) / (2 * le)))
    return best


def herm(Z):
    return 0.5 * (Z + np.swapaxes(Z, -1, -2))


def testing(D):
    """T_W = sup_{J in I, e} ||Phi_J e||_W / ||1_J e||_V and the dual T_V (roles of W and V swapped)."""
    N = D['N']
    out = {}
    for tag in ('W', 'V'):
        X = Y = None
        Tmax = 0.0
        for j in range(N - 1, -1, -1):
            W, V = averages(D, j)
            ww, vv = (W, V) if tag == 'W' else (V, W)
            Xj = ww @ vv
            Yj = vv @ ww @ vv
            if X is not None:
                Xs = 0.25 * X.reshape(-1, 2, 2, 2).sum(1)
                Ys = 0.25 * Y.reshape(-1, 2, 2, 2).sum(1)
                Xj = Xj + Xs
                Yj = Yj + Ys + 2 * herm(vv @ Xs)
            X, Y = Xj, Yj
            ev, U = np.linalg.eigh(vv)
            si = np.einsum('...ij,...j,...kj->...ik', U, 1 / np.sqrt(ev), U)
            Tmax = max(Tmax, np.sqrt(np.linalg.eigvalsh(herm(si @ Yj @ si)).max()))
        out['T' + tag] = Tmax
    return out


def gram_norm(D):
    """||L_I||_{L^2(W)} by Proposition 1.1 (only nested pairs contribute)."""
    N = D['N']
    nodes = []
    for j in range(N):
        W, V = averages(D, j)
        for k in range(2 ** j):
            nodes.append((j, k, W[k], V[k]))
    n = len(nodes)
    GW = np.zeros((2 * n, 2 * n)); GV = np.zeros((2 * n, 2 * n))
    for a_, (j1, k1, W1, V1) in enumerate(nodes):
        for b_, (j2, k2, W2, V2) in enumerate(nodes):
            if j2 < j1:
                continue
            if (k2 >> (j2 - j1)) != k1:
                continue
            fac = 2.0 ** (-(j2 - j1))       # sqrt(|J|/|I|) with |J|/|I| = 4^-(j2-j1)
            GW[2*a_:2*a_+2, 2*b_:2*b_+2] = fac * W2; GW[2*b_:2*b_+2, 2*a_:2*a_+2] = fac * W2
            GV[2*a_:2*a_+2, 2*b_:2*b_+2] = fac * V2; GV[2*b_:2*b_+2, 2*a_:2*a_+2] = fac * V2
    Lc = np.linalg.cholesky(GV)
    return np.sqrt(np.linalg.eigvalsh(Lc.T @ GW @ Lc).max())


def grid_weight(D):
    """explicit weight on 4^N cells (small N only), for brute-force validation."""
    N, s = D['N'], D['s']
    n = 4 ** N
    Wc = np.zeros((n, 2, 2))

    def put(lo, hi, p, q, b):
        Wc[lo:hi] = np.array([[1 / p + q * b * b, -q * b], [-q * b, q]])
    for j in range(N):
        pj = (2 * s) ** j
        q = pj * D['Lam'][j]
        size = 4 ** (N - j)
        for k in range(2 ** j):
            # position of active node k at level j: its path bits w_1..w_j give the quarter index 2*bit+1 at each step
            x = 0
            for t in range(j):
                bit = (k >> (j - 1 - t)) & 1
                x = 4 * x + 2 * bit + 1
            lo = x * size
            for bit, w in ((0, -1.0), (1, 1.0)):
                pe = 2 * (1 - s) * pj
                qe = 2 * (1 - s) * (1 + w * D['a'][j][k]) * q[k]
                be = D['B'][j][k] + w * D['c'][j][k]
                e_lo = lo + (2 * bit) * size // 4
                put(e_lo, e_lo + size // 4, pe, qe, be)
    pN = (2 * s) ** N
    for k in range(2 ** N):
        x = 0
        for t in range(N):
            bit = (k >> (N - 1 - t)) & 1
            x = 4 * x + 2 * bit + 1
        put(x, x + 1, pN, pN * D['Lam'][N][k], D['B'][N][k])
    return Wc


def brute(D):
    Wc = grid_weight(D)
    N = D['N']
    n = len(Wc)
    Dlev = 2 * N
    Vc = np.linalg.inv(Wc)
    a2 = 1.0
    for lev in range(Dlev + 1):
        sh = Dlev - lev
        w = Wc.reshape(2 ** lev, -1, 2, 2).mean(1); v = Vc.reshape(2 ** lev, -1, 2, 2).mean(1)
        a2 = max(a2, Mmax(w, v))
    T = np.zeros((n, n))
    for j in range(N):
        size = 4 ** (N - j)
        for k in range(2 ** j):
            x = 0
            for t in range(j):
                bit = (k >> (j - 1 - t)) & 1
                x = 4 * x + 2 * bit + 1
            T[x*size:(x+1)*size, x*size:(x+1)*size] += 1.0 / size
    ev, U = np.linalg.eigh(Wc)
    Wh = np.einsum('...ij,...j,...kj->...ik', U, np.sqrt(ev), U)
    Wmh = np.einsum('...ij,...j,...kj->...ik', U, 1 / np.sqrt(ev), U)
    from scipy.linalg import block_diag
    Mh = block_diag(*Wh); Mmh = block_diag(*Wmh)
    nrm = np.linalg.norm(Mh @ np.kron(T, np.eye(2)) @ Mmh, 2)
    return a2, nrm


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == 'validate':
        for bias in ('bellman', 'random'):
            D = build(4, bias)
            a2b, nb = brute(D)
            print(f"N=4 {bias}: [W]^dy recursion={a2_char(D):.8f} brute={a2b:.8f} | ||L_I|| Gram={gram_norm(D):.8f} brute={nb:.8f} | T_loc={testing(D)}")
        sys.exit()
    for bias in ('zero', 'max', 'random', 'bellman'):
        print(f"bias={bias}")
        for N in (4, 6, 8, 10, 12, 14, 16, 18):
            D = build(N, bias)
            a2 = a2_char(D)
            T = testing(D)
            line = f"  N={N:2d} [W]^dy={a2:9.3f}  T_W/[W]={T['TW']/a2:.4f}  T_V/[W]={T['TV']/a2:.4f}"
            if N <= 9:
                line += f"  ||L_I||/[W]={gram_norm(D)/a2:.4f}"
            print(line, flush=True)
