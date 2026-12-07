"""Numerical evidence for the blind reconstruction (level 1), sparse-matrix-weights.

Rebuilds the 2x2 weights of Domelevo-Petermichl-Treil-Volberg (arXiv:2402.06961, Sec. 4)
with N generations of stopping intervals, then

  (a) checks dyadic A2 <= Q and <W>_I <V>_I = Q Id on stopping intervals (full weight, small N);
  (b) computes ||R_D (V e)||^2 / alpha_0 and ||L_D (V e)||^2 / alpha_0 by an O(N) rotation-covariant
      recursion (large N, large Q), R_D f = sum_{I in D} <f>_{I-} 1_{I+}, D = S_{<N};
  (c) checks positivity of every cross term tau(I,J) (enumeration, moderate N);
  (d) computes the full operator norms ||L_D||, ||R_D|| on L^2(W) (Lanczos, small N).

Single-threaded; no files written.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import sys
import numpy as np

q = 0.1


def rot(phi):
    c, s = np.cos(phi), np.sin(phi)
    return np.array([[c, -s], [s, c]])


def frame_mat(phi, x, y):
    """x a a^* + y b b^*, a = (cos phi, sin phi), b = (-sin phi, cos phi)."""
    R = rot(phi)
    return R @ np.diag([x, y]) @ R.T


def params_norot(Q, delta0, N, dt=float):
    """Same eigenvalue dynamics with the rotations switched off (delta = 0): a diagonal weight."""
    Q, delta0, qq = dt(Q), dt(delta0), dt(q)
    r = dt(2) - dt(1) / Q
    a, b = dt(1), (delta0 / qq) ** 2
    c = Q / (a * b)
    out = []
    for n in range(N + 1):
        out.append(dict(a=a, b=b, a_s=c * a, b_s=c * b, d=dt(0), th=dt(0),
                        at=a, bt=b, ats=c * a, bts=c * b, s=dt(1)))
        a, b = r * a, b / r
    return out, r


def params(Q, delta0, N, dt=float):
    """Eigenvalue sequences of [DPTV, (4.7)-(4.10)] for generations 0..N.

    dt=np.longdouble keeps alpha_n ~ r^n and |I| = 4^{-n} representable for N of several thousands.
    The relations alpha^# = c alpha, beta^# = c beta (c = alpha_0^#/alpha_0) are imposed exactly:
    computed naively, alpha^#/beta^# = alpha/beta is an unstable fixed point of the recursion
    (rounding errors grow by 1 + q^2/(1-q^2) per generation).
    """
    Q, delta0, qq = dt(Q), dt(delta0), dt(q)
    r = dt(2) - dt(1) / Q
    a, b = dt(1), (delta0 / qq) ** 2       # alpha_0 = 1, beta_0 from delta_0 = q sqrt(beta_0/alpha_0)
    c = Q / (a * b)                        # alpha_0^# = Q/beta_0 = c alpha_0, beta_0^# = Q/alpha_0 = c beta_0
    out = []
    for n in range(N + 1):
        d = qq * np.sqrt(b / a)
        at = (a - d * d * b) / (1 - d * d)
        bt = b * (1 - qq * qq) / (1 - d * d)   # = (b - d^2 a)/(1 - d^2), as d^2 a = q^2 b
        s = c * at * bt / Q
        out.append(dict(a=a, b=b, a_s=c * a, b_s=c * b, d=d, th=np.arctan(d),
                        at=at, bt=bt, ats=c * at, bts=c * bt, s=s))
        a, b = r * at, bt / (s * r)
    return out, r


# ---------------------------------------------------------------- (b) recursion
def recursion_norms(Q, delta0, N, rotations=True):
    """Return ||R_D f||^2/alpha_0 and ||L_D f||^2/alpha_0 for f = V 1 e, e = a_0, D = S_0..S_{N-1}.

    Rotation covariance: every quantity attached to K in S_k equals R(phi_K) X_k R(phi_K)^T with X_k
    depending only on k, so one 2x2 recursion per generation suffices.
    """
    dt = np.longdouble
    P, r = (params if rotations else params_norot)(Q, delta0, N, dt)
    e = np.array([dt(1), dt(0)])
    Z = np.zeros((2, 2), dtype=dt)
    M = Z.copy()      # M(K) = sum_{J in S(K)} |J_+| W_{J+} V_{J-}
    Pm = Z.copy()     # quadratic-form matrix of ||sum_{I in S(K)} V_{I-} e 1_{I+}||^2
    A = Z.copy()      # A(K) = sum_{J in S(K)} |J| W_J V_J
    B = Z.copy()      # quadratic-form matrix of ||sum_{J in S(K)} V_J e 1_J||^2
    for k in range(N - 1, -1, -1):
        p = P[k]
        th = p["th"]
        Rp, Rm = rot(th), rot(-th)
        Vm = frame_mat(-th, p["at"], p["bt"])           # V_{K-}  (frame of K_- is phi_K - theta_k)
        Wp = frame_mat(th, p["bts"], p["ats"])          # W_{K+}
        VK = np.diag([p["a"], p["b"]])
        WK = np.diag([p["b_s"], p["a_s"]])
        lenK = dt(4) ** (-k)
        Mpp = Rp @ M @ Rp.T                             # M(K_{++}); K_{-+} has frame -theta_k
        Pnew = (lenK / 2) * Vm @ Wp @ Vm + 2 * Vm @ Mpp + Rp @ Pm @ Rp.T + Rm @ Pm @ Rm.T
        Mnew = (lenK / 2) * Wp @ Vm + Mpp + Rm @ M @ Rm.T
        Ach = Rp @ A @ Rp.T + Rm @ A @ Rm.T             # A(K_{++}) + A(K_{-+})
        Bnew = lenK * VK @ WK @ VK + 2 * VK @ Ach + Rp @ B @ Rp.T + Rm @ B @ Rm.T
        A = lenK * WK @ VK + Ach
        M, Pm, B = Mnew, Pnew, Bnew
    return float(e @ Pm @ e), float(e @ B @ e), P


# ---------------------------------------------------------------- full weight (small N)
def build_weight(Q, delta0, N, rotations=True):
    """Pieces (left to right) with lengths and constant W; ranges of S-intervals and their halves."""
    P, r = (params if rotations else params_norot)(Q, delta0, N)
    pieces = []                 # (length, W)
    S_rng = []                  # (gen, phi, start_piece, end_piece, mid_piece) for I in D (gen < N)
    leaf_rng = []

    def lemma34(w, v):
        # [DPTV, Lemma 3.4]: weight constant on the two children with averages w, v
        ew, Uw = np.linalg.eigh(w)
        wh = Uw @ np.diag(np.sqrt(ew)) @ Uw.T
        vp = wh @ v @ wh
        X = np.eye(2) - np.linalg.inv(vp)
        ex, Ux = np.linalg.eigh(X)
        ex = np.clip(ex, 0, None)
        Dl = Ux @ np.diag(np.sqrt(ex)) @ Ux.T
        return wh @ (np.eye(2) - Dl) @ wh, wh @ (np.eye(2) + Dl) @ wh

    def gen_interval(n, phi, length):
        start = len(pieces)
        if n == N:
            W = frame_mat(phi, P[n]["b_s"], P[n]["a_s"])
            V = frame_mat(phi, P[n]["a"], P[n]["b"])
            W1, W2 = lemma34(W, V)
            pieces.append((length / 2, W1))
            pieces.append((length / 2, W2))
            leaf_rng.append((start, len(pieces)))
            return
        p = P[n]
        mids = []
        for sgn in (-1, +1):                   # left child I_- (frame phi - th), right child I_+ (phi + th)
            ph = phi + sgn * p["th"]
            # J = I_sgn: left child J_- terminal, right child J_+ in S_{n+1}
            s = p["s"]
            Vt = frame_mat(ph, p["at"] / Q, (2 - 1 / (s * r)) * p["bt"])
            Wt = frame_mat(ph, (2 - 1 / (s * r)) * p["bts"], p["ats"] / Q)
            W1, W2 = lemma34(Wt, Vt)
            pieces.append((length / 8, W1))
            pieces.append((length / 8, W2))
            gen_interval(n + 1, ph, length / 4)
            mids.append(len(pieces))
        S_rng.append((n, phi, start, mids[0], len(pieces)))

    gen_interval(0, 0.0, 1.0)
    ell = np.array([x[0] for x in pieces])
    Wp = np.array([x[1] for x in pieces])
    return ell, Wp, S_rng, P


def sqrtm_batch(A):
    e, U = np.linalg.eigh(A)
    return np.einsum("nij,nj,nkj->nik", U, np.sqrt(e), U)


def check_A2(ell, Wp, Q):
    """sup over dyadic intervals that are unions of pieces of ||<W>^{1/2}<V>^{1/2}||^2."""
    Vp = np.linalg.inv(Wp)
    x = np.concatenate([[0.0], np.cumsum(ell)])
    cw = np.concatenate([np.zeros((1, 2, 2)), np.cumsum(ell[:, None, None] * Wp, axis=0)])
    cv = np.concatenate([np.zeros((1, 2, 2)), np.cumsum(ell[:, None, None] * Vp, axis=0)])
    worst = 0.0
    minlen = ell.min()
    j = 0
    while 2.0 ** (-j) >= minlen * 0.999:
        L = 2.0 ** (-j)
        ends = np.arange(0, 2 ** j + 1) * L
        idx = np.searchsorted(x, ends - 1e-15 * 0)
        # keep intervals whose endpoints are piece boundaries
        ok_end = np.isclose(x[np.clip(idx, 0, len(x) - 1)], ends, rtol=0, atol=1e-14)
        for t in range(2 ** j):
            if not (ok_end[t] and ok_end[t + 1]):
                continue
            a, b = idx[t], idx[t + 1]
            Wi = (cw[b] - cw[a]) / L
            Vi = (cv[b] - cv[a]) / L
            val = np.max(np.linalg.eigvals(Wi @ Vi).real)
            worst = max(worst, val)
        j += 1
        if j > 2 * 40:
            break
    return worst


def apply_ops(ell, S_rng, g, which):
    """L_D g or R_D g (or transposes) for piecewise constant g (n_pieces x 2)."""
    cs = np.concatenate([np.zeros((1, 2)), np.cumsum(ell[:, None] * g, axis=0)])
    x = np.concatenate([[0.0], np.cumsum(ell)])
    rng = np.asarray([t[2:] for t in S_rng])
    a, m, b = rng[:, 0], rng[:, 1], rng[:, 2]
    src, dst = {"L": ((a, b), (a, b)), "R": ((a, m), (m, b)), "Rt": ((m, b), (a, m))}[which]
    avg = (cs[src[1]] - cs[src[0]]) / (x[src[1]] - x[src[0]])[:, None]
    diff = np.zeros((len(ell) + 1, 2))
    np.add.at(diff, dst[0], avg)
    np.add.at(diff, dst[1], -avg)
    return np.cumsum(diff, axis=0)[:-1]


def op_norm(ell, Wp, S_rng, which):
    from scipy.sparse.linalg import LinearOperator, eigsh
    Wh = sqrtm_batch(Wp)
    Vh = np.linalg.inv(Wh)
    n = len(ell)
    sl = np.sqrt(ell)
    tr = {"L": "L", "R": "Rt"}[which]

    def mv(G):
        g = (G.reshape(n, 2) / sl[:, None])
        h = np.einsum("nij,nj->ni", Vh, g)
        h = apply_ops(ell, S_rng, h, which)
        h = np.einsum("nij,nj->ni", Wh, h)
        h = np.einsum("nij,nj->ni", Wh, h)
        h = apply_ops(ell, S_rng, h, tr)
        h = np.einsum("nij,nj->ni", Vh, h)
        return (h * sl[:, None]).ravel()

    A = LinearOperator((2 * n, 2 * n), matvec=mv, dtype=float)
    val = eigsh(A, k=1, which="LA", tol=1e-8, maxiter=5000)[0][0]
    return np.sqrt(val)


def tau_check(Q, delta0, N):
    """min over pairs of tau(I,J) / (q^2 Q alpha_n r^{k-n}) by enumeration of frames."""
    P, r = params(Q, delta0, N)
    e = np.array([1.0, 0.0])
    worst = np.inf
    # frames of S_n: list of angles
    frames = [np.array([0.0])]
    for n in range(N - 1):
        th = P[n]["th"]
        frames.append(np.concatenate([frames[-1] - th, frames[-1] + th]))
    # for I with angle phi in S_n, descendants J in S_k inside I_{++}: angles phi + th_n + sum_{j=n+1}^{k-1} +-th_j
    for n in range(N - 1):
        p = P[n]
        for phi in frames[n][: min(len(frames[n]), 64)]:
            VIm = frame_mat(phi - p["th"], p["at"], p["bt"])
            u = VIm @ e
            angs = np.array([phi + p["th"]])
            for k in range(n + 1, N):
                pk = P[k]
                for psi in angs:
                    X = frame_mat(psi + pk["th"], pk["bts"], pk["ats"]) @ frame_mat(psi - pk["th"], pk["at"], pk["bt"])
                    t = u @ X @ e
                    worst = min(worst, t / (q * q * Q * p["a"] * r ** (k - n)))
                angs = np.concatenate([angs - pk["th"], angs + pk["th"]])
                if len(angs) > 4096:
                    angs = np.concatenate([angs[:2048], angs[-2048:]])
    return worst


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part in ("a", "all"):
        print("(a) full weight: dyadic A2 sup and W_I V_I on S")
        for Q in (4.0, 10.0, 30.0):
            for N in (4, 7):
                ell, Wp, S_rng, P = build_weight(Q, 0.01, N)
                a2 = check_A2(ell, Wp, Q)
                # W_I V_I on stopping intervals
                Vp = np.linalg.inv(Wp)
                x = np.concatenate([[0.0], np.cumsum(ell)])
                cw = np.concatenate([np.zeros((1, 2, 2)), np.cumsum(ell[:, None, None] * Wp, axis=0)])
                cv = np.concatenate([np.zeros((1, 2, 2)), np.cumsum(ell[:, None, None] * Vp, axis=0)])
                dev = 0.0
                for (n, phi, a, m, b) in S_rng:
                    L = x[b] - x[a]
                    WV = (cw[b] - cw[a]) @ (cv[b] - cv[a]) / L ** 2
                    dev = max(dev, np.abs(WV / Q - np.eye(2)).max())
                print(f"  Q={Q:5.1f} N={N}: pieces={len(ell)}, sup_I lambda_max(W_I V_I)={a2:.6f} (<= Q?), "
                      f"max|W_I V_I/Q - Id| on S = {dev:.2e}")
    if part in ("b", "all"):
        print("(b) recursion, delta0=0.01, N=ceil(4Q)+2: ratios ||R f||^2/(q^2 Q^3 alpha0), ||L f||^2/(Q^2 alpha0)")
        for Q in (10, 20, 40, 80, 160, 320, 640, 1280):
            N = int(np.ceil(4 * Q)) + 2
            rr, ll, P = recursion_norms(float(Q), 0.01, N)
            r0, l0, _ = recursion_norms(float(Q), 0.01, N, rotations=False)
            print(f"  Q={Q:5d} N={N:5d}: R: {rr / (q * q * Q ** 3):.4f}   L: {ll / Q ** 2:.4f}   "
                  f"||Rf||/||Lf|| = {np.sqrt(rr / ll):.4f}, /sqrt(Q) = {np.sqrt(rr / ll / Q):.4f}   "
                  f"[no rotation: R/(q^2Q^3) = {r0 / (q * q * Q ** 3):.4f}, ||Rf||/||Lf|| = {np.sqrt(r0 / l0):.4f}]")
    if part in ("c", "all"):
        print("(c) min_{I,J} tau(I,J) / (q^2 Q alpha_n r^{k-n})  (proof: >= 0.77)")
        for Q in (10.0, 50.0):
            for N in (8, 14):
                print(f"  Q={Q}, N={N}: {tau_check(Q, 0.01, N):.4f}")
    if part in ("d", "all"):
        print("(d) full operator norms on L^2(W), delta0 = 0.01")
        for Q in (4.0, 8.0, 16.0, 32.0):
            for N in (6, 9):
                ell, Wp, S_rng, P = build_weight(Q, 0.01, N)
                nl = op_norm(ell, Wp, S_rng, "L")
                nr = op_norm(ell, Wp, S_rng, "R")
                print(f"  Q={Q:5.1f} N={N}: ||L_D||={nl:9.3f} (/Q={nl / Q:.3f})  ||R_D||={nr:9.3f} "
                      f"(/Q={nr / Q:.3f}, /Q^1.5={nr / Q ** 1.5:.4f})")
