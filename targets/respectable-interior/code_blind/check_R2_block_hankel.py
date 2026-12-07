"""Sanity check (evidence only) of the block inequality on Psi_r = diag(eps U, s_r) in M_3, s_r = V_{-r}(conj z):
numerical lower estimates HL of ||H_{Psi_r}|| must stay <= T = (eps^p ||H_U||^p + 1)^{1/p} for every r."""
import os
import sys
import time
import numpy as np
from bnp_weird import build_U
from hankel import HankelProblem

p, a, b, eps = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
rs = [float(x) for x in sys.argv[5:]]
q = 2 * p / (p - 2)

for r in rs:
    t0 = time.time()
    N = int(max(64, float(os.environ.get("NFAC", 12)) / (1 - r)))
    M = int(2 ** np.ceil(np.log2(max(8 * N, int(os.environ.get("MMIN", 8192))))))
    maxit = int(os.environ.get("MAXIT", 4000))
    restarts = int(os.environ.get("RESTARTS", 4))
    d = build_U(a, b, M=M, verbose=False)
    zeta, U = d["zeta"], d["U"]
    hU, cU, _ = HankelProblem(U, q, 64).maximize(restarts=4)
    phi = (zeta + r) / (1 + r * zeta)
    s = np.conj(phi) * (1 - r * r) ** (1 / p) * (1 + r * zeta) ** (-2 / p)
    Psi = np.zeros((M, 3, 3), dtype=complex)
    Psi[:, :2, :2] = eps * U
    Psi[:, 2, 2] = s
    T = (eps ** p * hU ** p + 1) ** (1 / p)
    kq = np.fft.fft((1 - r * r) ** (1 / q) * (1 + r * zeta) ** (-2 / q)) / M
    inits = []
    for lam in [0.0, 0.3, 0.6, 1.0, 2.0, 1e9]:
        c = np.zeros((N + 1, 3), dtype=complex)
        c[:65, :2] = cU / np.mean(np.linalg.norm(HankelProblem(U, q, 64).synth(cU), axis=1) ** q) ** (1 / q)
        c[:, 2] = lam * kq[: N + 1]
        if lam == 1e9:
            c[:, :2] = 0.0
            c[:, 2] = kq[: N + 1]
        inits.append(c)
    HL, _, vals = HankelProblem(Psi, q, N).maximize(restarts=restarts, inits=inits, maxiter=maxit)
    print(f"p={p} (a,b)=({a},{b}) eps={eps} r={r}: N={N} M={M}  ||H_U||={hU:.8f}  HL={HL:.6f}  T={T:.6f}  "
          f"T-HL={T - HL:.2e}  ({'OK' if HL <= T + 1e-9 else 'VIOLATION'})  [{time.time() - t0:.0f}s]", flush=True)
