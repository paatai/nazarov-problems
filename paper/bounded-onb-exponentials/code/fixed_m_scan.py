"""Constructor D, numerics for H = P_{n-1} + e_D P_{m-1} (a cluster of n and a cluster of m at distance D).

Weight W_L (semicircle on [(1-L)/2,(1+L)/2]), t = (2x-1)/L, Lam = D L/2, E = e^{i Lam t}, c_s = i^s J_s(Lam).
Block 1: U_0..U_{n-1} (orthonormal, |U_k| <= (1-t^2)^(-1/2) on I).  Block 2: degree-order Gram-Schmidt of the
remainders r_l = (I - Pi_n)(E U_l) = sum_{k>=n} X_{kl} U_k, X_{kl} = c_{k-l} - c_{k+l+2}, l < m.  This is the
Gram-Schmidt basis of 1,..,x^{n-1}, e_D,..,e_D x^{m-1} in L^2(W_L) (up to unimodular factors).
Coefficients are computed from the tail k >= n (no cancellation), Bessel values by backward recurrence in mpmath,
QR by twice-iterated modified Gram-Schmidt in mpmath, evaluation on a grid of I in double precision.
Reports: sup over the grid of I of block 2 (and of block 1), lambda_min(G) (G = Gram matrix of r_0..r_{m-1},
G = I - X^*X), and tau = sum_{k >= n+m} ||row_k(Y_tail Y_head^{-1})||_2 (head-domination constant; an upper bound for
the l^2 -> l^1 norm of the graph map head -> tail).  Evidence only."""
import os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import mpmath as mp

IP = [1, 1j, -1, -1j]


def bessel_seq(Lam, s0, s1):
    """[J_s(Lam) for s0 <= s <= s1] (s0 >= 0), absolute normalisation, by Miller's backward recurrence."""
    S = s1 + 40 + int(12 * float(Lam) ** (1.0 / 3.0)) + int(0.2 * float(Lam))
    y = [mp.mpf(0)] * (S + 2)
    y[S] = mp.mpf(1)
    for k in range(S, s0, -1):
        y[k - 1] = (2 * k / Lam) * y[k] - y[k + 1]
    scale = mp.besselj(s0, Lam) / y[s0]
    return [y[s] * scale for s in range(s0, s1 + 1)]


def block2(n, m, D, L, extra_dps=0):
    """Returns (Q as numpy array (K x m) of coefficients on U_n..U_{n+K-1}, lambda_min(G), tau, K)."""
    Lam = mp.mpf(D) * mp.mpf(L) / 2
    lf = float(Lam)
    if lf < n:   # below: geometric decay from n on
        q = max(1e-3, (1 - (1 - min(lf / max(n - m + 1, 1), 0.995) ** 2) ** 0.5) / min(lf / max(n - m + 1, 1), 0.995)) if lf > 0 else 1e-3
        Kmax = n + m + int((40 + 2 * m * np.log10(n + 2) * 2.3) / max(-np.log(q), 0.02)) + 10
    else:
        Kmax = int(lf + 16 * lf ** (1.0 / 3.0) + 80 + m)
    s0 = n - m + 1
    J = bessel_seq(Lam, s0, Kmax + m + 2)
    c = lambda s: IP[s % 4] * J[s - s0]
    K = Kmax - n + 1
    Y = [[c(k - l) - c(k + l + 2) for l in range(m)] for k in range(n, Kmax + 1)]
    # Gram matrix (absolute)
    G = mp.matrix(m, m)
    for a in range(m):
        for b in range(m):
            G[a, b] = mp.fsum(mp.conj(Y[k][a]) * Y[k][b] for k in range(K))
    ev = mp.eighe(G, eigvals_only=True) if hasattr(mp, "eighe") else None
    lmin = min(mp.re(e) for e in ev) if ev is not None else mp.mpf("nan")
    # QR, twice-iterated MGS, degree order
    cols = [[Y[k][l] for k in range(K)] for l in range(m)]
    Q = []
    for l in range(m):
        v = cols[l][:]
        for _ in range(2):
            for qv in Q:
                h = mp.fsum(mp.conj(qv[k]) * v[k] for k in range(K))
                v = [v[k] - h * qv[k] for k in range(K)]
        nr = mp.sqrt(mp.fsum(abs(x) ** 2 for x in v))
        Q.append([x / nr for x in v])
    Qn = np.array([[complex(Q[l][k]) for l in range(m)] for k in range(K)])
    # head-domination: A = Y_tail Y_head^{-1}
    Hd = mp.matrix([[Y[i][l] for l in range(m)] for i in range(m)])
    try:
        Hinv = Hd ** -1
        tau = mp.mpf(0)
        for k in range(m, K):
            row = [mp.fsum(Y[k][l] * Hinv[l, j] for l in range(m)) for j in range(m)]
            tau += mp.sqrt(mp.fsum(abs(x) ** 2 for x in row))
    except ZeroDivisionError:
        tau = mp.inf
    return Qn, float(lmin), float(tau), K


def sup_on_I(Qn, n, L, Lam, ngrid=None):
    K, m = Qn.shape
    if ngrid is None:
        ngrid = max(1201, int(4 * Lam) + 1)
    t = np.linspace(-1.0 / L, 1.0 / L, ngrid)
    phi = np.arccos(t)
    sp = np.sin(phi)
    vals = np.zeros((m, ngrid), dtype=complex)
    kk = np.arange(n, n + K)
    for i in range(0, K, 256):
        blk = np.sin(np.outer(kk[i:i + 256] + 1, phi)) / sp
        vals += Qn[i:i + 256].T @ blk
    a = np.abs(vals)
    return a.max(), a.max(axis=1)


def ublock_sup(n, L, ngrid=4001):
    t = np.linspace(-1.0 / L, 1.0 / L, ngrid)
    phi = np.arccos(t)
    sp = np.sin(phi)
    return max(np.abs(np.sin((k + 1) * phi) / sp).max() for k in range(n))


if __name__ == "__main__":
    L = float(sys.argv[1])
    ms = [int(s) for s in sys.argv[2].split(",")]
    ns = [int(s) for s in sys.argv[3].split(",")]
    rs = [float(s) for s in sys.argv[4].split(",")]
    tag = sys.argv[5] if len(sys.argv) > 5 else ""
    dps = int(sys.argv[6]) if len(sys.argv) > 6 else 40
    mp.mp.dps = dps
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"fixed_m_scan_L{L:g}{tag}.txt"), "a")

    def say(s=""):
        print(s, flush=True)
        out.write(s + "\n")
        out.flush()

    say(f"# L = {L}, dps = {dps}; columns: m, n, D/n, sup_I block2 (max over the m functions), per-function sups, "
        f"lambda_min(G), tau, K, time")
    for m in ms:
        for n in ns:
            if n < m:
                continue
            for r in rs:
                t0 = time.time()
                D = r * n
                Qn, lmin, tau, K = block2(n, m, D, L)
                s, per = sup_on_I(Qn, n, L, D * L / 2)
                say(f"m={m:2d} n={n:5d} D/n={r:5.2f}  sup2={s:7.4f}  per=[{' '.join(f'{x:.3f}' for x in per)}]  "
                    f"lmin={lmin:.3e}  tau={tau:.3e}  K={K}  {time.time() - t0:5.1f}s")
    out.close()
