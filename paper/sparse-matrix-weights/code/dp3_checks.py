"""Numerical checks for the 3x3 weights W_N of Section 4 of main.tex (Theorem 1).  Evidence only.

W_N is the weight of Domelevo-Petermichl (arXiv:2611.29784, Sec. 4): N steps, c = N^{-1/2}; the active intervals of step j
(2^j of them, length 4^-j) form the family I; in each half of an active interval the right quarter continues and the left
quarter exits; p = c 2^j on the exits of step j and p = c 2^N on the final intervals; b = sum_{j<N} 2^{-j/2} sum_{I in I_j}
(1_{I+} - 1_{I-}); W = E(-b)^T D(p) E(-b) with E(t) = exp(t Nil), Nil e1 = e2, Nil e2 = e3, D(p) = diag(1/p, 1, p).

Modes (python3 dp3_checks.py [brute|char|norm|constants|all]):
  brute      explicit weight on the 4^N cells of length 4^-N (N <= 7): the closed forms of Lemma 4.4 on every active
             interval; the identity (4.3) and the bounds of the proof of Lemma 4.5 on every active interval and every half;
             [W_N] over ALL dyadic intervals against tau_N; the pairing <L_I f, g> (f = V e1, g = W e3) against the closed
             form Lambda_N p(I^0) and the sign of every term; the classical obstruction of Remark 4.8.
  char       [W_N] for large N from an O(N) moment recursion (validated against `brute`), with tau_N and Lambda_N.
  norm       ||L_I||_{L^2(W_N)} from the Gram formula (Proposition 3.1) for N <= 10, and densely on cells for N <= 4.
  constants  the numerical inequalities used in Lemma 4.5 (numerical form) and Theorem 4.6(4).
Single-threaded numpy, double precision.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from math import comb, floor
import numpy as np

NIL = np.array([[0., 0, 0], [1, 0, 0], [0, 1, 0]])


def E(t):
    return np.eye(3) + t * NIL + 0.5 * t * t * (NIL @ NIL)


def D(p):
    return np.diag([1.0 / p, 1.0, p])


def tau(N):
    return 1 + (N + 2) * (2 + 4.0 ** -N) / 3 + (14 + 10 * N) / (3 * np.sqrt(N)) + 3 * (N + 2) ** 2 / N


def Lam(N):
    m = np.arange(1, N + 1, dtype=float)
    Sigma = np.sum((1 + m / 2) * (1 + m - 2.0 ** (-m)))
    return 2 * Sigma / (np.sqrt(N) * (N + 2))


def lam_max(Wa, Va):
    """largest eigenvalue of <W>^{1/2}<V><W>^{1/2} = largest (real) eigenvalue of <W><V>; batched."""
    ev = np.linalg.eigvals(Wa @ Va)
    return ev.real.max(axis=-1)


# ------------------------------------------------------------------------------------------------ brute force on cells
def cells(N):
    """p, b on the 4^N cells; list of active intervals (j, lo, size) in cell units."""
    c = N ** -0.5
    n = 4 ** N
    p = np.empty(n); b = np.empty(n)
    act = []

    def rec(j, lo, B):
        size = 4 ** (N - j)
        if j == N:
            p[lo:lo + size] = c * 2 ** N; b[lo:lo + size] = B
            return
        act.append((j, lo, size, B))
        q = size // 4
        h = 2.0 ** (-j / 2)
        for s, off in ((-1, 0), (1, 2 * q)):
            p[lo + off:lo + off + q] = c * 2 ** j; b[lo + off:lo + off + q] = B + s * h      # exit
            rec(j + 1, lo + off + q, B + s * h)                                               # continuing quarter
    rec(0, 0, 0.0)
    return p, b, act


def weights(p, b):
    W = np.zeros((len(p), 3, 3)); V = np.zeros_like(W)
    W[:, 0, 0] = 1 / p + b ** 2 + p * b ** 4 / 4; W[:, 0, 1] = -b - p * b ** 3 / 2; W[:, 0, 2] = p * b ** 2 / 2
    W[:, 1, 1] = 1 + p * b ** 2; W[:, 1, 2] = -p * b; W[:, 2, 2] = p
    V[:, 0, 0] = p; V[:, 0, 1] = p * b; V[:, 0, 2] = p * b ** 2 / 2
    V[:, 1, 1] = p * b ** 2 + 1; V[:, 1, 2] = p * b ** 3 / 2 + b; V[:, 2, 2] = p * b ** 4 / 4 + b ** 2 + 1 / p
    for M in (W, V):
        M[:, 1, 0] = M[:, 0, 1]; M[:, 2, 0] = M[:, 0, 2]; M[:, 2, 1] = M[:, 1, 2]
    return W, V


def trace_centered(pp, uu):
    """right side of (4.3) for a set where int u p = 0 (equal-length cells)."""
    P, iP = pp.mean(), (1 / pp).mean()
    return (1 + 2 * P * iP + 2 * ((pp * uu ** 2).mean() + P * (uu ** 2).mean())
            + 0.5 * P * (pp * uu ** 4).mean() + 1.5 * (pp * uu ** 2).mean() ** 2)


def brute(N):
    c = N ** -0.5
    p, b, act = cells(N)
    n = len(p)
    W, V = weights(p, b)
    # sanity: W, V inverse, det W = 1, and the form of W
    k = np.random.default_rng(0).integers(0, n, 50)
    err_inv = max(np.abs(W[i] @ V[i] - np.eye(3)).max() for i in k)
    err_form = max(np.abs(W[i] - E(-b[i]).T @ D(p[i]) @ E(-b[i])).max() / np.abs(W[i]).max() for i in k)
    dev = {}

    def upd(key, val):
        dev[key] = max(dev.get(key, -np.inf), val)
    for j, lo, size, Banc in act:
        M = N - j
        pp, bb = p[lo:lo + size], b[lo:lo + size]
        BI = (pp * bb).sum() / pp.sum()
        upd('L4.4(2) |b^p_I - B_I|', abs(BI - Banc))
        uu = bb - BI
        P = pp.mean()
        upd('L4.4(1) <p>_I', abs(P / (c * 2 ** j * (1 + M / 2)) - 1))
        upd('L4.4(1) <1/p>_I', abs((1 / pp).mean() / ((2 + 4.0 ** -M) / (3 * c * 2 ** j)) - 1))
        upd('L4.4(3) <pu^2>_I', abs((pp * uu ** 2).mean() / (c * (1 + M - 2.0 ** -M)) - 1))
        upd('L4.4(4) <u^2>_I', abs((uu ** 2).mean() / (4 / 3 * 2.0 ** -j * (1 - 4.0 ** -M)) - 1))
        upd('L4.4(5) <pu^4>_I/(12 4^-j <p>_I) [<=1]', (pp * uu ** 4).mean() / (12 * 4.0 ** -j * P))
        wI, vI = W[lo:lo + size].mean(0), V[lo:lo + size].mean(0)
        tr = np.trace(wI @ vI)
        upd('(4.3) active, rel. error', abs(tr / trace_centered(pp, uu) - 1))
        bound = 1 + (2 + M) * (2 + 4.0 ** -M) / 3 + (14 + 10 * M) / (3 * np.sqrt(N)) + 3 * (2 + M) ** 2 / N
        upd('trace/bound, active [<=1]', tr / bound)
        for s, hlo in ((-1, lo), (1, lo + size // 2)):
            ph, bh = p[hlo:hlo + size // 2], b[hlo:hlo + size // 2]
            uh = bh - (BI + s * 2.0 ** (-j / 2))
            upd('half: |int u p| / int p', abs((ph * uh).sum()) / ph.sum())
            wH, vH = W[hlo:hlo + size // 2].mean(0), V[hlo:hlo + size // 2].mean(0)
            trh = np.trace(wH @ vH)
            upd('(4.3) half, rel. error', abs(trh / trace_centered(ph, uh) - 1))
            bh_ = 1 + 0.75 * (2 + M) + (2 + 4 * M) / (3 * np.sqrt(N)) + 3 * (2 + M) ** 2 / (4 * N)
            upd('trace/bound, half [<=1]', trh / bh_)
    # characteristic over all dyadic intervals (levels 0..2N), and whether J = I^0 attains it
    a2, arg = 1.0, None
    for lev in range(2 * N + 1):
        w = W.reshape(2 ** lev, -1, 3, 3).mean(1); v = V.reshape(2 ** lev, -1, 3, 3).mean(1)
        lm = lam_max(w, v)
        if lm.max() > a2:
            a2, arg = lm.max(), (lev, int(lm.argmax()))
    # pairing with f = V e1, g = W e3 over the family I, term by term
    f, g = V[:, :, 0], W[:, :, 2]
    terms = np.array([size * (f[lo:lo + size].mean(0) @ g[lo:lo + size].mean(0)) for j, lo, size, _ in act]) / n
    pair = terms.sum()
    pI0 = p.mean()
    nf2 = np.einsum('ci,cij,cj->', f, W, f) / n; ng2 = np.einsum('ci,cij,cj->', g, V, g) / n
    # classical obstruction: J = [1/2 - 4^-N, 1/2 + 4^-N)
    mid = n // 2
    pJ = np.concatenate([p[mid - 1:mid], p[mid:mid + 1]])
    clas = pJ.mean() * (1 / pJ).mean()
    return dict(err_inv=err_inv, err_form=err_form, dev=dev, a2=a2, arg=arg, pair=pair, pair_formula=Lam(N) * pI0,
                min_term=terms.min(), nf2=nf2, ng2=ng2, pI0=pI0, pI0_formula=(N + 2) / (2 * np.sqrt(N)),
                classical=clas, W=W, V=V, act=act)


# ------------------------------------------------------------------------------------------------ moment recursion
def moments(n_max):
    """m[n][(a,k)] = <P_n^a beta_n^k> on [0,1) for the n-step profile (P_n = 2^k on exits of step k, 2^n on final
    intervals; beta_n = sum_{k<n} 2^{-k/2} sum eta), a in {-1,0,1}, k <= 4; and the same averages over the left half."""
    keys = [(-1, 0)] + [(0, k) for k in range(5)] + [(1, k) for k in range(5)]
    m = [{key: (1.0 if key[1] == 0 else 0.0) for key in keys}]
    half = [None]
    for n in range(1, n_max + 1):
        prev = m[-1]
        hs = {}
        for s in (-1, 1):
            h = {}
            for (a, k) in keys:
                inner = sum(comb(k, i) * s ** (k - i) * 2.0 ** (-i / 2) * prev[(a, i)] for i in range(k + 1)
                            if (a, i) in prev)
                h[(a, k)] = 0.5 * (s ** k + 2.0 ** a * inner)
            hs[s] = h
        m.append({key: 0.5 * (hs[-1][key] + hs[1][key]) for key in keys})
        half.append(hs[-1])
    return m, half


def avg_matrices(mo, c):
    P, iP = c * mo[(1, 0)], mo[(-1, 0)] / c
    b1, b2 = mo[(0, 1)], mo[(0, 2)]
    pb1, pb2, pb3, pb4 = (c * mo[(1, k)] for k in (1, 2, 3, 4))
    W = np.array([[iP + b2 + pb4 / 4, -b1 - pb3 / 2, pb2 / 2],
                  [-b1 - pb3 / 2, 1 + pb2, -pb1],
                  [pb2 / 2, -pb1, P]])
    V = np.array([[P, pb1, pb2 / 2],
                  [pb1, pb2 + 1, pb3 / 2 + b1],
                  [pb2 / 2, pb3 / 2 + b1, pb4 / 4 + b2 + iP]])
    return W, V


def char_recursion(N, mom=None):
    """[W_N] = max(1, max over active intervals, max over halves) (fact (c) of Section 4.2).  On an active interval I of
    step j the congruence z -> diag(1, t, t^2) E(-B_I) z, t = 2^(-j/2), and the rescaling of I to unit length turn W_N into
    2^-j E(-beta)^T D(c P) E(-beta), where (P, beta) is the (N-j)-step profile; congruences and scalar factors do not change
    ||W_J^(1/2) V_J^(1/2)||, so the averages of the profiles (computed by `moments`) suffice.  Validated against `brute`."""
    c = N ** -0.5
    if mom is None:
        mom = moments(N)
    m, half = mom
    Ws, Vs, kind = [], [], []
    for n in range(1, N + 1):
        for tag, mo in (('act', m[n]), ('half', half[n])):
            w, v = avg_matrices(mo, c)
            Ws.append(w); Vs.append(v); kind.append((tag, n))
    lm = lam_max(np.array(Ws), np.array(Vs))
    i = int(lm.argmax())
    trR0 = np.trace(Ws[2 * (N - 1)] @ Vs[2 * (N - 1)])
    return max(1.0, lm.max()), kind[i], trR0


# ------------------------------------------------------------------------------------------------ operator norm
def norm_gram(N, W=None, V=None, act=None):
    """||L_I||^2 = rho(G_W G_V) (Proposition 3.1), with the averages over I from prefix sums on cells."""
    if W is None:
        p, b, act = cells(N)
        W, V = weights(p, b)
    n = W.shape[0]
    cw = np.concatenate([np.zeros((1, 3, 3)), np.cumsum(W, 0)]); cv = np.concatenate([np.zeros((1, 3, 3)), np.cumsum(V, 0)])
    k = len(act)
    GW = np.zeros((3 * k, 3 * k)); GV = np.zeros((3 * k, 3 * k))
    for a, (j1, lo1, s1, _) in enumerate(act):
        for bb, (j2, lo2, s2, _) in enumerate(act):
            lo, hi = max(lo1, lo2), min(lo1 + s1, lo2 + s2)
            if hi <= lo:
                continue
            fac = (hi - lo) / np.sqrt(s1 * s2)
            GW[3 * a:3 * a + 3, 3 * bb:3 * bb + 3] = fac * (cw[hi] - cw[lo]) / (hi - lo)
            GV[3 * a:3 * a + 3, 3 * bb:3 * bb + 3] = fac * (cv[hi] - cv[lo]) / (hi - lo)
    L = np.linalg.cholesky(0.5 * (GV + GV.T))
    M = L.T @ GW @ L
    return np.sqrt(np.linalg.eigvalsh(0.5 * (M + M.T)).max())


def norm_dense(N):
    """||W^{1/2} L_I W^{-1/2}|| on the cells (exact: W is constant on cells and cell averaging contracts L^2(W))."""
    p, b, act = cells(N)
    W, V = weights(p, b)
    n = len(p)
    K = np.zeros((n, n))
    for j, lo, size, _ in act:
        K[lo:lo + size, lo:lo + size] += 1.0 / size
    ev, U = np.linalg.eigh(W)
    Wh = np.einsum('cij,cj,ckj->cik', U, np.sqrt(ev), U); Wmh = np.einsum('cij,cj,ckj->cik', U, 1 / np.sqrt(ev), U)
    from scipy.linalg import block_diag
    Mop = block_diag(*Wh) @ np.kron(K, np.eye(3)) @ block_diag(*Wmh)
    return np.linalg.norm(Mop, 2)


# ------------------------------------------------------------------------------------------------ main
if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode in ('brute', 'all'):
        print("== brute force on the 4^N cells: closed forms, (4.3), trace bounds, [W_N], pairing ==")
        for N in range(2, 8):
            r = brute(N)
            Qr = char_recursion(N)[0]
            print(f"N={N}: |WV-I|={r['err_inv']:.1e} |W-E^T D E|={r['err_form']:.1e}; " +
                  "; ".join(f"{k}: {v:.2e}" for k, v in r['dev'].items()))
            print(f"      [W_N] (all dyadic) = {r['a2']:.10f} at (level, index) = {r['arg']};  recursion = {Qr:.10f};"
                  f"  tau_N = {tau(N):.4f}")
            print(f"      pairing = {r['pair']:.12f}, Lambda_N p(I^0) = {r['pair_formula']:.12f}, min term = {r['min_term']:.3e};"
                  f" ||f||_W^2 = {r['nf2']:.12f}, ||g||_V^2 = {r['ng2']:.12f}, p(I^0) = {r['pI0_formula']:.12f};"
                  f" classical <p><1/p> on J = {r['classical']:.4f} >= 2^(N-2) = {2.0 ** (N - 2):.0f}", flush=True)
    if mode in ('char', 'all'):
        print("== [W_N] from the moment recursion; tau_N; Lambda_N ==")
        Ns = (2, 4, 16, 64, 256, 400, 1024, 4096, 16384, 65536)
        mom = moments(max(Ns))
        for N in Ns:
            Q, where, trR0 = char_recursion(N, (mom[0][:N + 1], mom[1][:N + 1]))
            L = Lam(N)
            print(f"N={N:6d} [W_N]={Q:13.4f} [W_N]/N={Q / N:.4f} (attained: {where[0]}, n={where[1]}; trace at I^0 / N "
                  f"= {trR0 / N:.4f}) tau_N={tau(N):12.2f} Lambda_N={L:13.4f} Lambda_N/N^1.5={L / N ** 1.5:.4f} "
                  f"Lambda_N/[W_N]^1.5={L / Q ** 1.5:.4f}", flush=True)
    if mode in ('norm', 'all'):
        print("== ||L_I||_{L^2(W_N)} (Gram formula; dense on cells for N <= 4) ==")
        for N in range(2, 11, 2):
            Q = char_recursion(N)[0]
            nr = norm_gram(N)
            extra = f" dense={norm_dense(N):.10f}" if N <= 4 else ""
            print(f"N={N:3d} [W_N]={Q:9.4f} ||L_I||={nr:.10f}{extra} ||L_I||/[W_N]={nr / Q:.4f} "
                  f"||L_I||/[W_N]^1.5={nr / Q ** 1.5:.4f} Lambda_N/||L_I||={Lam(N) / nr:.4f}", flush=True)
    if mode in ('constants', 'all'):
        print("== numerical inequalities of Lemma 4.5 (numerical form) and Theorem 4.6(4) ==")
        Nr = np.arange(2, 2 * 10 ** 6 + 1)
        t = 1 + (Nr + 2) * (2 + 4.0 ** -np.minimum(Nr, 60)) / 3 + (14 + 10 * Nr) / (3 * np.sqrt(Nr)) + 3 * (Nr + 2) ** 2 / Nr
        print(f"max_N (tau_N - (11/3)N - (10/3)sqrt(N)) over 2 <= N <= 2e6: {np.max(t - 11 / 3 * Nr - 10 / 3 * np.sqrt(Nr)):.4f}"
              f" (<= 24); max over N >= 400 of tau_N/N: {np.max(t[Nr >= 400] / Nr[Nr >= 400]):.5f} (<= 3.9)")
        LamN = np.array([Lam(N) for N in range(2, 3001)])
        print(f"min over 2 <= N <= 3000 of Lambda_N / (N^1.5/6): {np.min(LamN / (np.arange(2, 3001) ** 1.5 / 6)):.4f} (>= 1)")
        worst = np.inf
        for Q in np.concatenate([np.linspace(1564, 2000, 4361), np.geomspace(2000, 1e9, 20000)]):
            N = floor(Q / 3.9)
            assert N >= 400 and 3.9 * N <= Q
            worst = min(worst, (N ** 1.5 / 6) / Q ** 1.5)
        print(f"min over the Q-grid in [1564, 1e9] of (N^1.5/6)/Q^1.5 with N = floor(Q/3.9): {worst:.6f} (>= 0.0215)")
        print(f"(0.9975/3.9)^1.5/6 = {(0.9975 / 3.9) ** 1.5 / 6:.6f};  1 - 3.9/1564 = {1 - 3.9 / 1564:.6f}")
