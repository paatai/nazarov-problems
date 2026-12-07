"""Hostile audit of constructor B (N031), independent code (does not import code_B).

The DP26 size-three weight is built directly from the quadratic form of arXiv:2611.29784, Sec. 4:
    <W z, z> = z1^2/p + (z2 - b z1)^2 + p (z3 - b z2 + b^2 z1 / 2)^2,
i.e. W = A^T diag(1/p, 1, p) A with A = [[1,0,0],[-b,1,0],[b^2/2,-b,1]]; V = inv(W) computed numerically.

modes
  brute N   : 4^N cells; [W]^dy over ALL dyadic intervals; pairing <L f, g>/(|f|_W |g|_V) with f = V e1, g = W e3;
              ||L_I||_{L^2(W)} by Lanczos (eigsh) on W^{1/2} L W^{-1/2} (matrix-free, cumulative sums)
  moments N : exact characteristic on active intervals and halves from the path representation (Rademacher moments),
              independent of constructor B's self-similar recursion; also checks Lemma 2.2's bound tau_N
  random    : Prop. 1.2 positivity on random step weights / random dyadic families
Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np


def W_from_form(p, b):
    A = np.zeros(p.shape + (3, 3))
    A[..., 0, 0] = 1; A[..., 1, 1] = 1; A[..., 2, 2] = 1
    A[..., 1, 0] = -b; A[..., 2, 1] = -b; A[..., 2, 0] = b * b / 2
    D = np.zeros(p.shape + (3, 3))
    D[..., 0, 0] = 1 / p; D[..., 1, 1] = 1; D[..., 2, 2] = p
    return np.einsum('...ki,...kl,...lj->...ij', A, D, A)


def build_cells(N):
    """p, b on the 4^N cells of [0,1); list of active intervals (step j, first cell, number of cells)."""
    c = N ** -0.5
    n = 4 ** N
    p = np.full(n, np.nan); b = np.zeros(n)
    act = []
    # iterative over steps: active intervals of step j are given by their first cell index
    cur = [(0, 0.0)]  # (lo, B)
    for j in range(N):
        size = 4 ** (N - j); q = size // 4; h = 2.0 ** (-j / 2)
        nxt = []
        for lo, B in cur:
            act.append((j, lo, size))
            # halves: left half [lo, lo+2q), right half [lo+2q, lo+4q); in each half: left child exits, right child continues
            for sgn, off in ((-1, 0), (+1, 2 * q)):
                p[lo + off: lo + off + q] = c * 2.0 ** j
                b[lo + off: lo + off + q] = B + sgn * h
                nxt.append((lo + off + q, B + sgn * h))
        cur = nxt
    for lo, B in cur:  # final intervals (one cell each)
        p[lo] = c * 2.0 ** N; b[lo] = B
    assert not np.isnan(p).any()
    return p, b, act


def lam_max(Wa, Va):
    ev, U = np.linalg.eigh(Wa)
    s = (U * np.sqrt(ev)) @ U.T
    return np.linalg.eigvalsh(s @ Va @ s).max()


def brute(N, do_norm=True):
    p, b, act = build_cells(N)
    n = len(p)
    W = W_from_form(p, b)
    V = np.linalg.inv(W)
    # characteristic over all dyadic intervals (2N+1 levels)
    Q = 1.0; arg = None
    for lev in range(2 * N + 1):
        w = W.reshape(2 ** lev, -1, 3, 3).mean(1); v = V.reshape(2 ** lev, -1, 3, 3).mean(1)
        for k in range(2 ** lev):
            val = lam_max(w[k], v[k])
            if val > Q:
                Q, arg = val, (lev, k)
    # pairing
    f = V[:, :, 0]; g = W[:, :, 2]
    fg = np.abs(np.einsum('ci,ci->c', f, g)).max()

    def lerner(F):
        out = np.zeros_like(F)
        for j, lo, size in act:
            out[lo:lo + size] += F[lo:lo + size].mean(0)
        return out
    Lf = lerner(f)
    pair = (Lf * g).sum() / n
    nf2 = np.einsum('ci,cij,cj->', f, W, f) / n
    ng2 = np.einsum('ci,cij,cj->', g, V, g) / n
    res = dict(Q=Q, argQ=arg, pair=pair / np.sqrt(nf2 * ng2), pR0=p.mean(), nf2=nf2, ng2=ng2, fg=fg,
               terms_min=min(((f[lo:lo+s].mean(0)) @ (g[lo:lo+s].mean(0))) for _, lo, s in act))
    if do_norm:
        from scipy.sparse.linalg import LinearOperator, eigsh
        ev, U = np.linalg.eigh(W)
        Wh = np.einsum('cij,cj,ckj->cik', U, np.sqrt(ev), U)
        Wmh = np.einsum('cij,cj,ckj->cik', U, 1 / np.sqrt(ev), U)

        def T(x):
            y = np.einsum('cij,cj->ci', Wmh, x.reshape(n, 3))
            return np.einsum('cij,cj->ci', Wh, lerner(y)).ravel()

        def TT(x):  # T^T = W^{-1/2} L W^{1/2}  (L symmetric in L^2(dx), cells of equal length)
            y = np.einsum('cij,cj->ci', Wh, x.reshape(n, 3))
            return np.einsum('cij,cj->ci', Wmh, lerner(y)).ravel()
        op = LinearOperator((3 * n, 3 * n), matvec=lambda x: TT(T(x)), dtype=float)
        lam = eigsh(op, k=1, which='LA', tol=1e-12, maxiter=5000)[0][0]
        res['norm'] = np.sqrt(lam)
    return res


# ------------------------------------------------------------------ exact moments (path representation)
def interval_moments(N, j):
    """E over dx/|I| for an active I of step j (M = N - j remaining), u = b - B_I, in the local coordinates
    p~ = p / 2^j, u~ = 2^{j/2} u (a congruence by diag(2^{-j/2}, 1, 2^{j/2}), which leaves lambda_max(<W><V>) unchanged):
    returns the averages needed for <W_u>_I and <V_u>_I (exact, Rademacher moment formulas).
    'p' entries are accumulated as (mass fraction) * p~ in closed form to avoid overflow of 2^N."""
    c = N ** -0.5
    M = N - j
    h2 = 2.0 ** (-np.arange(M, dtype=float))                         # h~_{i}^2 = 2^{-i}
    h4 = h2 ** 2
    cs2 = np.cumsum(h2); cs4 = np.cumsum(h4)
    acc = dict(ip=0.0, p=0.0, u2=0.0, pu2=0.0, pu4=0.0)
    # exits of step j+t: fraction 2^{-t-1}, p~ = c 2^t, so fraction * p~ = c/2 and fraction / p~ = 4^{-t}/(2c)
    for t in range(M):
        m2 = cs2[t]; m4 = 3 * cs2[t] ** 2 - 2 * cs4[t]
        acc['ip'] += 4.0 ** (-t) / (2 * c); acc['p'] += c / 2
        acc['u2'] += 2.0 ** (-t - 1) * m2
        acc['pu2'] += (c / 2) * m2; acc['pu4'] += (c / 2) * m4
    # final intervals: fraction 2^{-M}, p~ = c 2^M: fraction * p~ = c, fraction / p~ = 4^{-M}/c; tau = M-1
    m2 = cs2[M - 1]; m4 = 3 * cs2[M - 1] ** 2 - 2 * cs4[M - 1]
    acc['ip'] += 4.0 ** (-M) / c; acc['p'] += c
    acc['u2'] += 2.0 ** (-M) * m2
    acc['pu2'] += c * m2; acc['pu4'] += c * m4
    return acc


def avg_WV(acc):
    ip, p, u2, pu2, pu4 = acc['ip'], acc['p'], acc['u2'], acc['pu2'], acc['pu4']
    # odd moments vanish by sign symmetry
    Wa = np.array([[ip + u2 + pu4 / 4, 0.0, pu2 / 2],
                   [0.0, 1 + pu2, 0.0],
                   [pu2 / 2, 0.0, p]])
    Va = np.array([[p, 0.0, pu2 / 2],
                   [0.0, pu2 + 1, 0.0],
                   [pu2 / 2, 0.0, pu4 / 4 + u2 + ip]])
    return Wa, Va


def char_moments(N):
    """exact max over active intervals and halves of lambda_max and trace; returns Q, location, trace max."""
    c = N ** -0.5
    best = (0.0, None); trmax = 0.0
    for j in range(N):
        M = N - j
        Wa, Va = avg_WV(interval_moments(N, j))
        lm = lam_max(Wa, Va); tr = np.trace(Wa @ Va)
        if lm > best[0]:
            best = (lm, ('active', j))
        trmax = max(trmax, tr)
        # half (in I's local coordinates): exit (fraction 1/2, p~ = c, u~ = 0) + continuing K (fraction 1/2);
        # K's own coordinates: p~_K = p~/2, u~_K = sqrt(2) u~
        if M >= 2:
            aK = interval_moments(N, j + 1)
            accK = dict(ip=aK['ip'] / 2, p=2 * aK['p'], u2=aK['u2'] / 2, pu2=aK['pu2'], pu4=aK['pu4'] / 2)
        else:
            accK = dict(ip=1 / (2 * c), p=2 * c, u2=0.0, pu2=0.0, pu4=0.0)
        accH = {k: 0.5 * accK[k] for k in ('ip', 'p', 'u2', 'pu2', 'pu4')}
        accH['ip'] += 0.5 / c; accH['p'] += 0.5 * c
        WaH, VaH = avg_WV(accH)
        lm = lam_max(WaH, VaH); tr = np.trace(WaH @ VaH)
        if lm > best[0]:
            best = (lm, ('half', j))
        trmax = max(trmax, tr)
    return max(best[0], 1.0), best[1], trmax


def tau(N):
    return 1 + (N + 2) * (2 + 4.0 ** (-N)) / 3 + (14 + 10 * N) / (3 * np.sqrt(N)) + 3 * (N + 2) ** 2 / N


def Lambda(N):
    m = np.arange(1, N + 1, dtype=float)
    S = np.sum((1 + m / 2) * (1 + m - 2.0 ** (-m)))
    return 2 * S / (np.sqrt(N) * (N + 2))


# ------------------------------------------------------------------ random test of Prop. 1.2
def random_test(trials=200, seed=1):
    rng = np.random.default_rng(seed)
    worst = np.inf
    for _ in range(trials):
        L = rng.integers(2, 8)
        n = 2 ** L
        p = np.exp(rng.normal(0, 1, n)); b = rng.normal(0, 1, n)
        W = W_from_form(p, b); V = np.linalg.inv(W)
        f = V[:, :, 0]; g = W[:, :, 2]
        # every dyadic interval: <f>_I . <g>_I = p_I (pb^2)_I - (pb)_I^2 >= 0
        for lev in range(L + 1):
            fa = f.reshape(2 ** lev, -1, 3).mean(1); ga = g.reshape(2 ** lev, -1, 3).mean(1)
            pa = p.reshape(2 ** lev, -1).mean(1); pba = (p * b).reshape(2 ** lev, -1).mean(1)
            pb2a = (p * b * b).reshape(2 ** lev, -1).mean(1)
            dots = np.einsum('ki,ki->k', fa, ga)
            ident = pa * pb2a - pba ** 2
            assert np.allclose(dots, ident, rtol=1e-6, atol=1e-9 * np.abs(pb2a * pa).max()), (dots, ident)
            worst = min(worst, (dots / (pa * pb2a + 1e-300)).min())
        assert np.allclose(np.einsum('ci,cij,cj->c', f, W, f), p, rtol=1e-7)
        assert np.allclose(np.einsum('ci,cij,cj->c', g, V, g), p, rtol=1e-6)
    return worst


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else 'brute'
    if mode == 'brute':
        Ns = [int(x) for x in sys.argv[2:]] or [2, 3, 4, 5, 6]
        for N in Ns:
            r = brute(N, do_norm=(N <= 7))
            print(f"N={N}: [W]^dy(all dyadic)={r['Q']:.10f} at (level,k)={r['argQ']} tau_N={tau(N):.3f} | "
                  f"pairing={r['pair']:.10f} Lambda_N={Lambda(N):.10f} | p(R0)={r['pR0']:.10f} |f|^2={r['nf2']:.10f} "
                  f"|g|^2={r['ng2']:.10f} max|f.g|={r['fg']:.1e} min term={r['terms_min']:.3e} | "
                  f"||L||={r.get('norm', float('nan')):.10f}", flush=True)
    elif mode == 'moments':
        Ns = [int(x) for x in sys.argv[2:]] or [2, 3, 4, 5, 6, 16, 64, 256, 1024, 4096]
        for N in Ns:
            Q, loc, trm = char_moments(N)
            print(f"N={N:6d}: Q_N={Q:.10f} at {loc}  Q/N={Q/N:.4f}  max trace={trm:.4f}  tau_N={tau(N):.4f} "
                  f"(11/3)N+(10/3)sqrtN+24={11*N/3+10*np.sqrt(N)/3+24:.3f}  Lambda_N={Lambda(N):.4f} "
                  f"Lambda/Q^1.5={Lambda(N)/Q**1.5:.5f}  N^1.5/6={N**1.5/6:.4f}", flush=True)
    elif mode == 'random':
        print("min over trials/levels of <f>_I.<g>_I / (p_I (pb^2)_I):", random_test())
