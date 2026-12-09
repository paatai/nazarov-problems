"""Constructor D: equal clusters m = n.  Basis-independent density and alternative orthonormal bases of V.

For V = (I - Pi_n)(E P_{m-1}) (coefficients on U_k, k >= n; see fixed_m_scan.py) reports on a grid of |t| <= 1/L:
  kap   = max_t K_V(t,t)/m, K_V the reproducing kernel of V in L^2(mu) (any ONB: sum_i |e_i(t)|^2);
  gs    = sup of the degree-order Gram-Schmidt basis (the construction of the paper / section 7);
  low   = sup of the Loewdin (symmetric) orthonormalisation Y G^{-1/2} of the remainders r_l;
  prin  = sup of the principal basis Y a_j / sqrt(lambda_j) (eigenvectors of G).
Necessary for a C-bounded ONB of V: kap <= C^2.  Evidence only (floating point, mpmath for the linear algebra)."""
import os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import mpmath as mp
from fixed_m_scan import bessel_seq, IP


def coeffs(n, m, D, L, fast=False):
    Lam = mp.mpf(D) * mp.mpf(L) / 2
    lf = float(Lam)
    if fast:
        # X_{kl} = c_{k-l} - c_{k+l+2} is negligible once k - l exceeds Lam + 16 Lam^(1/3) + 80
        Kmax = int(lf + m + 16 * max(lf, 1.0) ** (1.0 / 3.0) + 80)
    elif lf < n:
        th = min(lf / max(n - m + 1, 1), 0.995)
        q = max(1e-3, (1 - (1 - th ** 2) ** 0.5) / th) if lf > 0 else 1e-3
        Kmax = n + m + int((40 + 2 * m * np.log10(n + 2) * 2.3) / max(-np.log(q), 0.02)) + 10
    else:
        Kmax = int(lf + 16 * lf ** (1.0 / 3.0) + 80 + m)
    s0 = max(n - m + 1, 0)
    J = bessel_seq(Lam, s0, Kmax + m + 2)
    c = lambda s: IP[abs(s) % 4] * J[abs(s) - s0]   # c_{-s} = c_s
    Y = mp.matrix(Kmax - n + 1, m)
    for i, k in enumerate(range(n, Kmax + 1)):
        for l in range(m):
            Y[i, l] = c(k - l) - c(k + l + 2)
    return Y


def evaluate(Cn, n, L, ngrid):
    t = np.linspace(-1.0 / L, 1.0 / L, ngrid)
    phi = np.arccos(t)
    sp = np.sin(phi)
    K, m = Cn.shape
    vals = np.zeros((m, ngrid), dtype=complex)
    kk = np.arange(n, n + K)
    for i in range(0, K, 256):
        vals += Cn[i:i + 256].T @ (np.sin(np.outer(kk[i:i + 256] + 1, phi)) / sp)
    return np.abs(vals)


def tonp(M):
    return np.array([[complex(M[i, j]) for j in range(M.cols)] for i in range(M.rows)])


if __name__ == "__main__":
    L = float(sys.argv[1])
    ns = [int(s) for s in sys.argv[2].split(",")]
    rs = [float(s) for s in sys.argv[3].split(",")]
    mp.mp.dps = int(sys.argv[4]) if len(sys.argv) > 4 else 160
    tag = sys.argv[5] if len(sys.argv) > 5 else ""
    fast = len(sys.argv) > 6 and "fast" in sys.argv[6]
    gsonly = len(sys.argv) > 6 and "gsonly" in sys.argv[6]
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"equal_kernel{tag}.txt"), "a")
    out.write(f"# L = {L}, dps = {mp.mp.dps}; m = n{'; truncation K = Lam + m + 16 Lam^(1/3) + 80' if fast else ''}\n")
    for n in ns:
        for r in rs:
            t0 = time.time()
            m = n
            D = r * n
            Y = coeffs(n, m, D, L, fast)
            G = Y.H * Y
            # Gram-Schmidt via Cholesky of G: Q = Y R^{-1}
            R = mp.cholesky(G).H
            gs = tonp(Y * R ** -1)
            ngrid = max(1201, int(2 * D * L) + 1)
            a_gs = evaluate(gs, n, L, ngrid)
            kap = (a_gs ** 2).sum(axis=0).max() / m
            if gsonly:
                line = (f"n=m={n:3d} D/n={r:5.3f}  kap=max K_V/m={kap:6.3f}  gs={a_gs.max():6.3f}  "
                        f"min diag(R)^2={float(min(abs(R[i, i]) for i in range(m))) ** 2:.2e}  {time.time() - t0:5.1f}s")
            else:
                ev, A = mp.eighe(G)
                lam = [mp.re(e) for e in ev]
                Ginvh = A * mp.diag([1 / mp.sqrt(x) for x in lam]) * A.H
                low = tonp(Y * Ginvh)
                prin = tonp(Y * A * mp.diag([1 / mp.sqrt(x) for x in lam]))
                a_low, a_prin = (evaluate(C, n, L, ngrid) for C in (low, prin))
                line = (f"n=m={n:3d} D/n={r:4.2f}  kap=max K_V/m={kap:6.3f}  gs={a_gs.max():6.3f}  "
                        f"loewdin={a_low.max():6.3f}  principal={a_prin.max():6.3f}  lmin={float(min(lam)):.2e}  "
                        f"{time.time() - t0:5.1f}s")
            print(line, flush=True)
            out.write(line + "\n")
            out.flush()
    out.close()
