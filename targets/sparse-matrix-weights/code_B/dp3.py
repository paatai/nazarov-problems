"""Constructor B, N031: the 3x3 weight of Domelevo-Petermichl (arXiv:2611.29784, Sec. 4) and the Lerner operator of its
active family.  Single-threaded numpy.  Run:  python3 dp3.py [validate|char|norm|testing|all]

Weight (N steps, c = N^{-1/2}).  Active intervals at step j (length 4^-j, 2^j of them); in each half of an active I the right
child continues (active at step j+1), the left child exits.  p = c 2^j on exits of step j, p = c 2^N on final intervals;
b = sum_{j<N} 2^{-j/2} sum_{I in I_j} (1_{I+} - 1_{I-});  W = E(-b)^T D_p E(-b),  E(t) = exp(t Nil),  D_p = diag(1/p, 1, p),
Nil = lower shift (Nil e1 = e2, Nil e2 = e3).  V = W^{-1} = E(b) D_p^{-1} E(b)^T.

Rescaled local coordinates: on an active interval at step j with M = N-j remaining steps, after removing the ancestral b-offset
B_I (congruence by E(-B_I)) and the scaling S_1^j (S_1 = diag(2^-1/2, 1, 2^1/2)), the weight is the root weight of the M-step
tree.  On the active child of sign s: W = A_s^T What A_s with A_s = S_1 E(-s).  Hence (unit-length averages)
  calW(M) = 1/4 sum_s [E(-s)^T D_c E(-s) + A_s^T calW(M-1) A_s],   calW(0) = D_c,
  calV(M) = 1/4 sum_s [E(s) D_c^{-1} E(s)^T + A_s^{-1} calV(M-1) A_s^{-T}],  calV(0) = D_c^{-1}.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

NIL = np.array([[0., 0, 0], [1, 0, 0], [0, 1, 0]])
S1 = np.diag([2 ** -0.5, 1.0, 2 ** 0.5])


def E(t):
    return np.eye(3) + t * NIL + 0.5 * t * t * (NIL @ NIL)


def Dp(p):
    return np.diag([1.0 / p, 1.0, p])


def herm(X):
    return 0.5 * (X + X.T)


def msqrt(A, inv=False):
    ev, U = np.linalg.eigh(herm(A))
    ev = np.maximum(ev, 1e-300)
    return (U * (ev ** (-0.5 if inv else 0.5))) @ U.T


def lam_max_prod(Wa, Va):
    """largest eigenvalue of Wa^{1/2} Va Wa^{1/2} (= local A2 characteristic)."""
    s = msqrt(Wa)
    return np.linalg.eigvalsh(herm(s @ Va @ s)).max()


A = {s: S1 @ E(-s) for s in (-1, 1)}
Ainv = {s: np.linalg.inv(A[s]) for s in (-1, 1)}


def local_averages(N):
    """calW[M], calV[M] for M = 0..N (rescaled unit-length averages of the active interval with M remaining steps),
    and the averages of its halves (sign s) for M >= 1."""
    c = N ** -0.5
    Dc, Dci = Dp(c), Dp(1.0 / c)          # Dp(1/c) = diag(c, 1, 1/c) = Dc^{-1}
    exW = {s: E(-s).T @ Dc @ E(-s) for s in (-1, 1)}
    exV = {s: E(s) @ Dci @ E(s).T for s in (-1, 1)}
    cW, cV = [Dc], [Dci]
    hW, hV = [None], [None]
    for M in range(1, N + 1):
        hw = {s: 0.5 * (exW[s] + A[s].T @ cW[-1] @ A[s]) for s in (-1, 1)}
        hv = {s: 0.5 * (exV[s] + Ainv[s] @ cV[-1] @ Ainv[s].T) for s in (-1, 1)}
        cW.append(0.5 * (hw[-1] + hw[1])); cV.append(0.5 * (hv[-1] + hv[1]))
        hW.append(hw); hV.append(hv)
    return cW, cV, hW, hV


def characteristic(N, detail=False):
    cW, cV, hW, hV = local_averages(N)
    act = [lam_max_prod(cW[M], cV[M]) for M in range(1, N + 1)]
    hal = [max(lam_max_prod(hW[M][s], hV[M][s]) for s in (-1, 1)) for M in range(1, N + 1)]
    tr = [np.trace(cW[M] @ cV[M]) for M in range(1, N + 1)]
    trh = [max(np.trace(hW[M][s] @ hV[M][s]) for s in (-1, 1)) for M in range(1, N + 1)]
    Q = max(1.0, max(act), max(hal))
    if detail:
        return Q, act, hal, tr, trh
    return Q


def pairing_bound(N):
    """<L_I f, g> / (||f||_W ||g||_V) for f = V e1, g = W e3 (exact closed form, Lemma 3 of constructor_B.md)."""
    m = np.arange(1, N + 1, dtype=float)
    Sigma = np.sum((1 + m / 2) * (1 + m - 2.0 ** (-m)))
    return 2 * Sigma / (np.sqrt(N) * (N + 2))


def trace_bound(N, M):
    """explicit upper bound for tr(<W>_I <V>_I) on an active interval with M remaining steps (Lemma 2)."""
    c = N ** -0.5
    return 1 + (2 + M) * (2 + 4.0 ** (-M)) / 3 + 2 * c * (7 / 3 + 5 * M / 3) + 3 * (2 + M) ** 2 / N


def trace_bound_half(N, M):
    c = N ** -0.5
    return 1 + 0.75 * (2 + M) + c * (2 / 3 + 4 * M / 3) + 3 * (2 + M) ** 2 / (4 * N)


# ---------------------------------------------------------------- local testing constants (O(N) recursion)
def testing(N):
    """T_W(M)^2 = sup_e ||Phi_I e||_W^2 / ||1_I e||_V^2 on active intervals with M remaining steps (both directions),
    with Phi_I = sum_{K in I(I)} <V>_K 1_K; also the diagonal part D and cross part Z = (X) of (2.1) of constructor A."""
    cW, cV, _, _ = local_averages(N)
    out = {}
    for tag in ('W', 'V'):
        if tag == 'W':
            ww, vv = cW, cV
            L = A                        # weight on child s: L_s^T w L_s
        else:
            ww, vv = cV, cW
            L = {s: Ainv[s].T for s in (-1, 1)}
        Li = {s: np.linalg.inv(L[s]) for s in (-1, 1)}
        X = np.zeros((3, 3)); Y = np.zeros((3, 3)); Dg = np.zeros((3, 3))
        T2, Dv, Zv = [], [], []
        for M in range(1, N + 1):
            Xc = 0.25 * sum(L[s].T @ X @ Li[s].T for s in (-1, 1))
            Yc = 0.25 * sum(Li[s] @ Y @ Li[s].T for s in (-1, 1))
            Dc_ = 0.25 * sum(Li[s] @ Dg @ Li[s].T for s in (-1, 1))
            w, v = ww[M], vv[M]
            X = w @ v + Xc
            Y = v @ w @ v + Yc + 2 * herm(v @ Xc)
            Dg = v @ w @ v + Dc_
            si = msqrt(v, inv=True)
            T2.append(np.linalg.eigvalsh(herm(si @ Y @ si)).max())
            Dv.append(np.linalg.eigvalsh(herm(si @ Dg @ si)).max())
            Zv.append(np.linalg.eigvalsh(herm(si @ (Y - Dg) @ si)).max())
        out['T2' + tag] = np.array(T2); out['D' + tag] = np.array(Dv); out['Z' + tag] = np.array(Zv)
    return out


# ---------------------------------------------------------------- explicit weight on cells (brute force)
def cell_weight(N):
    """(p, b) on the 4^N cells of length 4^-N."""
    c = N ** -0.5
    n = 4 ** N
    p = np.zeros(n); b = np.zeros(n)

    def rec(j, lo, B):
        size = 4 ** (N - j)
        if j == N:
            p[lo:lo + size] = c * 2 ** N; b[lo:lo + size] = B; return
        q = size // 4
        h = 2.0 ** (-j / 2)
        for s, off in ((-1, 0), (1, 2 * q)):
            p[lo + off:lo + off + q] = c * 2 ** j; b[lo + off:lo + off + q] = B + s * h      # exit
            rec(j + 1, lo + off + q, B + s * h)                                               # continuing
    rec(0, 0, 0.0)
    Wc = np.array([E(-bb).T @ Dp(pp) @ E(-bb) for pp, bb in zip(p, b)])
    Vc = np.array([E(bb) @ Dp(1 / pp) @ E(bb).T for pp, bb in zip(p, b)])
    return p, b, Wc, Vc


def active_cells(N):
    """list of (j, lo, size) for active intervals (steps 0..N-1) in cell units."""
    out = []

    def rec(j, lo):
        if j == N:
            return
        size = 4 ** (N - j)
        out.append((j, lo, size))
        q = size // 4
        rec(j + 1, lo + q); rec(j + 1, lo + 3 * q)
    rec(0, 0)
    return out


def brute(N):
    p, b, Wc, Vc = cell_weight(N)
    n = len(p)
    a2 = 1.0
    for lev in range(2 * N + 1):
        w = Wc.reshape(2 ** lev, -1, 3, 3).mean(1); v = Vc.reshape(2 ** lev, -1, 3, 3).mean(1)
        for k in range(2 ** lev):
            a2 = max(a2, lam_max_prod(w[k], v[k]))
    act = active_cells(N)
    K = np.zeros((n, n))
    for j, lo, size in act:
        K[lo:lo + size, lo:lo + size] += 1.0 / size      # cells have equal length: sqrt(|c||c'|)/|I| = 1/size
    Wh = np.array([msqrt(x) for x in Wc]); Wmh = np.array([msqrt(x, inv=True) for x in Wc])
    from scipy.linalg import block_diag
    Mop = block_diag(*Wh) @ np.kron(K, np.eye(3)) @ block_diag(*Wmh)
    nrm = np.linalg.norm(Mop, 2)
    # pairing with f = V e1, g = W e3
    f = Vc[:, :, 0]; g = Wc[:, :, 2]
    Lf = np.zeros_like(f)
    for j, lo, size in act:
        Lf[lo:lo + size] += f[lo:lo + size].mean(0)
    pair = np.sum(Lf * g) / n
    nf = np.sqrt(np.einsum('ci,cij,cj->', f, Wc, f) / n); ng = np.sqrt(np.einsum('ci,cij,cj->', g, Vc, g) / n)
    return a2, nrm, pair / (nf * ng), np.einsum('ci,ci->c', f, g).max()


# ---------------------------------------------------------------- exact norm: matrix-free Gram (Prop. 1.1 of A), Lanczos
class Tree:
    """Preconditioned Gram matrices tG_V = D^T G_V D, tG_W = D^{-1} G_W D^{-T}, D_I = C_I^T calV_I^{-1/2};
    ||L_I||^2 = rho(tG_W tG_V).  Levels j = 0..N-1, node k at level j has children 2k (s=-1), 2k+1 (s=+1)."""

    def __init__(self, N):
        self.N = N
        cW, cV, _, _ = local_averages(N)
        self.W = [cW[N - j] for j in range(N)]
        self.Vh = [msqrt(cV[N - j]) for j in range(N)]
        self.Vmh = [msqrt(cV[N - j], inv=True) for j in range(N)]
        self.WVh = [self.W[j] @ self.Vh[j] for j in range(N)]

    def _down_up(self, y, top_mat, acc_mats, own_mats):
        """generic: descendants part  u_I = own_I y_I + 1/2 sum_s acc_s u_{Is}; returns list per level."""
        N = self.N
        u = [None] * N
        for j in range(N - 1, -1, -1):
            uj = np.einsum('ab,kb->ka', own_mats[j], y[j])
            if j < N - 1:
                ch = u[j + 1].reshape(-1, 2, 3)
                uj = uj + 0.5 * (ch[:, 0] @ acc_mats[-1].T + ch[:, 1] @ acc_mats[1].T)
            u[j] = uj
        return [np.einsum('ab,kb->ka', top_mat[j], u[j]) for j in range(N)]

    def _top_down(self, y, own_mats, acc_mats, out_mats):
        """ancestors part  t_{Is} = 1/2 acc_s (t_I + own_I y_I);  returns out_I t_I."""
        N = self.N
        res = []
        t = np.zeros((1, 3))
        for j in range(N):
            res.append(np.einsum('ab,kb->ka', out_mats[j], t))
            if j < N - 1:
                z = t + np.einsum('ab,kb->ka', own_mats[j], y[j])
                t = np.stack([0.5 * z @ acc_mats[-1].T, 0.5 * z @ acc_mats[1].T], 1).reshape(-1, 3)
        return res

    def GV(self, y):
        d = self._down_up(y, self.Vmh, Ainv, self.Vh)
        a = self._top_down(y, self.Vmh, {s: Ainv[s].T for s in (-1, 1)}, self.Vh)
        return [d[j] + a[j] for j in range(self.N)]

    def GW(self, y):
        d = self._down_up(y, self.Vh, {s: A[s].T for s in (-1, 1)}, self.WVh)
        a = self._top_down(y, self.Vh, A, [self.Vh[j] @ self.W[j] for j in range(self.N)])
        return [d[j] + a[j] for j in range(self.N)]


def flat(y):
    return np.concatenate([x.ravel() for x in y])


def unflat(v, N):
    out, pos = [], 0
    for j in range(N):
        out.append(v[pos:pos + 3 * 2 ** j].reshape(-1, 3)); pos += 3 * 2 ** j
    return out


def norm_lanczos(N, iters=200, seed=0, tol=1e-12):
    """largest eigenvalue of A = tG_W tG_V, self-adjoint in the tG_V inner product (full reorthogonalization)."""
    T = Tree(N)
    n = 3 * (2 ** N - 1)
    rng = np.random.default_rng(seed)
    Aop = lambda v: flat(T.GW(T.GV(unflat(v, N))))
    Gop = lambda v: flat(T.GV(unflat(v, N)))
    q = rng.standard_normal(n)
    q /= np.sqrt(q @ Gop(q))
    Qs, GQs, al, be = [], [], [], []
    prev = None
    for it in range(min(iters, n)):
        Qs.append(q); Gq = Gop(q); GQs.append(Gq)
        w = Aop(q)
        a = w @ Gq
        al.append(a)
        # full reorthogonalization in the G inner product
        for _ in range(2):
            for qq, gq in zip(Qs, GQs):
                w = w - (w @ gq) * qq
        bnorm = np.sqrt(max(w @ Gop(w), 0))
        Tm = np.diag(al) + np.diag(be, 1) + np.diag(be, -1)
        lam = np.linalg.eigvalsh(Tm).max()
        if prev is not None and abs(lam - prev) < tol * lam and it > 10:
            break
        prev = lam
        if bnorm < 1e-14:
            break
        be.append(bnorm)
        q = w / bnorm
    return np.sqrt(lam), it + 1


def norm_dense(N):
    """dense Gram formula (absolute coordinates), small N only, for validating the tree code."""
    cW, cV, _, _ = local_averages(N)
    nodes = []   # (j, k, C) with <W>_I = C^T calW C,  <V>_I = C^{-1} calV C^{-T}

    def rec(j, k, C):
        if j == N:
            return
        nodes.append((j, k, C))
        rec(j + 1, 2 * k, A[-1] @ C); rec(j + 1, 2 * k + 1, A[1] @ C)
    rec(0, 0, np.eye(3))
    n = len(nodes)
    GW = np.zeros((3 * n, 3 * n)); GV = np.zeros((3 * n, 3 * n))
    absW = [C.T @ cW[N - j] @ C * 1.0 for (j, k, C) in nodes]
    absV = [np.linalg.inv(C) @ cV[N - j] @ np.linalg.inv(C).T for (j, k, C) in nodes]
    # undo rescaling: true averages are S1^j-congruent; the Gram formula is invariant under a global congruence only,
    # so use the true absolute averages: <W>_I = E(-B)^T S1^j calW S1^j E(-B) = (S1^j E(-B))^T calW (S1^j E(-B)).
    # C built as products A_s = S1 E(-s) equals S1^j E(-B_I 2^{...}) up to the same congruence pattern -> exact.
    for a_, (j1, k1, _) in enumerate(nodes):
        for b_, (j2, k2, _) in enumerate(nodes):
            if j2 < j1 or (k2 >> (j2 - j1)) != k1:
                continue
            fac = 2.0 ** (-(j2 - j1))
            GW[3*a_:3*a_+3, 3*b_:3*b_+3] = fac * absW[b_]; GW[3*b_:3*b_+3, 3*a_:3*a_+3] = fac * absW[b_].T
            GV[3*a_:3*a_+3, 3*b_:3*b_+3] = fac * absV[b_]; GV[3*b_:3*b_+3, 3*a_:3*a_+3] = fac * absV[b_].T
    Lc = np.linalg.cholesky(herm(GV))
    return np.sqrt(np.linalg.eigvalsh(herm(Lc.T @ GW @ Lc)).max())


def check_lemmas(N):
    """brute-force check (on cells) of the closed forms used in the proofs, on every active interval and every half."""
    c = N ** -0.5
    p, b, Wc, Vc = cell_weight(N)
    worst = {}

    def upd(key, val):
        worst[key] = max(worst.get(key, 0.0), val)
    for j, lo, size in active_cells(N):
        M = N - j
        pp, bb = p[lo:lo + size], b[lo:lo + size]
        pI = pp.mean(); ipI = (1 / pp).mean()
        BI = (pp * bb).sum() / pp.sum()
        u = bb - BI
        upd('p_I', abs(pI / (c * 2 ** j * (1 + M / 2)) - 1))
        upd('(1/p)_I', abs(ipI / ((2 + 4.0 ** -M) / (3 * c * 2 ** j)) - 1))
        upd('<pu^2>_I', abs((pp * u * u).mean() / (c * (1 + M - 2.0 ** -M)) - 1))
        upd('<u^2>_I', abs((u * u).mean() / (2.0 ** -j * 4 / 3 * (1 - 4.0 ** -M)) - 1))
        upd('4th moment ratio <pu^4>/(12 4^-j p_I) (must be <=1)', (pp * u ** 4).mean() / (12 * 4.0 ** -j * pI))
        wI, vI = Wc[lo:lo + size].mean(0), Vc[lo:lo + size].mean(0)
        upd('trace/trace_bound active (must be <=1)', np.trace(wI @ vI) / trace_bound(N, M))
        f = np.array([pI, (pp * bb).mean(), (pp * bb * bb).mean() / 2]); g = np.array([(pp * bb * bb).mean() / 2, -(pp * bb).mean(), pI])
        upd('pairing identity <f>.<g> = p_I^2 Var', abs(f @ g - pI ** 2 * (pp * u * u).sum() / pp.sum()) / (pI ** 2 * (pp * u * u).sum() / pp.sum()))
        upd('<V>_I e1 . <W>_I e3 vs (W_I V_I)_{31}', abs((wI @ vI)[2, 0] - f @ g) / abs(f @ g))
        for hlo in (lo, lo + size // 2):
            wH, vH = Wc[hlo:hlo + size // 2].mean(0), Vc[hlo:hlo + size // 2].mean(0)
            upd('trace/trace_bound half (must be <=1)', np.trace(wH @ vH) / trace_bound_half(N, M))
    return worst


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode in ('lemmas', 'all'):
        print("== brute-force check of the closed forms (max relative deviation / max ratio over all active I and halves) ==")
        for N in (2, 3, 4, 5, 6):
            print(f"N={N}: " + "; ".join(f"{k}: {v:.2e}" for k, v in check_lemmas(N).items()), flush=True)
    if mode in ('validate', 'all'):
        print("== validation against brute force on 4^N cells (all dyadic intervals; dense SVD) ==")
        for N in (2, 3, 4, 5):
            a2b, nb, pb, fg = brute(N)
            print(f"N={N}: [W]^dy brute={a2b:.10f} recursion={characteristic(N):.10f} | ||L|| brute={nb:.10f} "
                  f"dense-Gram={norm_dense(N):.10f} tree-Lanczos={norm_lanczos(N)[0]:.10f} | pairing brute={pb:.10f} "
                  f"formula={pairing_bound(N):.10f} | max|f.g|={fg:.1e}", flush=True)
    if mode in ('char', 'all'):
        print("== characteristic (exact, O(N)), explicit trace bounds, pairing lower bound ==")
        for N in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 4096, 16384, 65536):
            Q, act, hal, tr, trh = characteristic(N, detail=True)
            tb = max(max(trace_bound(N, M) for M in range(1, N + 1)), max(trace_bound_half(N, M) for M in range(1, N + 1)))
            Lb = pairing_bound(N)
            iact, ihal = int(np.argmax(act)) + 1, int(np.argmax(hal)) + 1
            print(f"N={N:6d} Q={Q:12.4f} Q/N={Q/N:.4f} (argmax M: act {iact}, half {ihal}; max tr {max(max(tr), max(trh)):.3f}, "
                  f"trace bound {tb:.3f}) | pairing={Lb:12.4f} pairing/N^1.5={Lb/N**1.5:.4f} pairing/Q^1.5={Lb/Q**1.5:.5f}",
                  flush=True)
    if mode in ('testing', 'all'):
        print("== local testing constants T_loc (exact recursion) and cross terms (X) ==")
        for N in (4, 16, 64, 256, 1024, 4096):
            Q = characteristic(N)
            t = testing(N)
            TW, TV = np.sqrt(t['T2W'].max()), np.sqrt(t['T2V'].max())
            print(f"N={N:5d} Q={Q:10.3f}  T_W/Q={TW/Q:.4f} T_V/Q={TV/Q:.4f}  T_W/Q^1.5={TW/Q**1.5:.4f}  "
                  f"diag_W/Q^2={t['DW'].max()/Q**2:.4f}  (X)_W/Q^2={t['ZW'].max()/Q**2:.4f} (X)_W/Q^3={t['ZW'].max()/Q**3:.5f}",
                  flush=True)
    if mode in ('norm', 'all'):
        print("== exact ||L_I||_{L^2(W)} (tree Lanczos) ==")
        for N in range(2, 17, 2):
            Q = characteristic(N)
            nr, its = norm_lanczos(N, iters=300)
            print(f"N={N:3d} Q={Q:9.4f} ||L||={nr:10.4f} ||L||/Q={nr/Q:.4f} ||L||/Q^1.5={nr/Q**1.5:.4f} "
                  f"pairing/||L||={pairing_bound(N)/nr:.4f} (Lanczos its {its})", flush=True)
