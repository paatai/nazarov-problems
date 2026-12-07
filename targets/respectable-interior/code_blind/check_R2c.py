"""R2 sanity check close to r = 1 (evidence only).  usage: python3 check_R2c.py p a b eps r1 [r2 ...]
Same quantities as check_R2b.py, with resolution adapted to r (M = 2^15 or 2^16 grid points, degrees K = N ~ 16/(1-r)),
and the dual search additionally seeded with the rank-one G = f g^t built from the Hankel maximizer (so LBopt >= HL by
construction; LBopt - HL > 0 means the dual search found a better, necessarily rank-2, test function => weirdness evidence).
Also reports the mass split of the Hankel maximizer f between I_delta (near -1, delta = 10(1-r)) and its complement.
"""
import sys
import time
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import bnp_weird as bw
from hankel import HankelProblem
from dual import DualProblem

p = float(sys.argv[1])
a_par, b_par, eps = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
rs = [float(x) for x in sys.argv[5:]]
q = 2 * p / (p - 2)
pp = p / (p - 1)


def kpow(rho, z, s):
    return np.power(((1 - rho ** 2) / (1 - rho * z) ** 2).astype(complex), 1.0 / s)


def Lp_op(F, s):
    return np.mean(np.linalg.norm(F, ord=2, axis=(1, 2)) ** s) ** (1 / s)


lim_d = (1 + eps ** p) ** (1 / p)
for r in rs:
    t0 = time.time()
    K = int(16 / (1 - r))
    M = 2 ** int(np.ceil(np.log2(max(8 * K, 32768))))
    d = bw.build_U(a=a_par, b=b_par, M=M, verbose=False)
    zeta, U, G_U = d["zeta"], d["U"], d["G_U"]
    NU = 96
    hU, cU, _ = HankelProblem(U, q, NU).maximize(restarts=2, seed=1)
    lim_h = (1 + eps ** p * hU ** p) ** (1 / p)
    rho = -r
    w = (zeta - rho) / (1 - rho * zeta)
    Psi = np.zeros((M, 2, 2), dtype=complex)
    Psi[:, 0, 0] = np.conj(w) * kpow(rho, zeta, p)
    Psi = Psi + eps * U
    UB = Lp_op(Psi, p)
    # Hankel
    hp = HankelProblem(Psi, q, K)
    s1 = np.zeros((M, 2), dtype=complex)
    s1[:, 0] = kpow(rho, zeta, q)
    c_s1 = hp.analysis(s1)
    c_U = np.zeros((K + 1, 2), dtype=complex)
    c_U[: NU + 1] = cU
    c_U /= np.mean(np.linalg.norm(hp.synth(c_U), axis=1) ** q) ** (1 / q)
    inits = [c_s1 + t * np.exp(1j * ph) * c_U for t in [0.5, 1.0, 2.0] for ph in [0, np.pi / 2, np.pi, 3 * np.pi / 2]]
    HL, cf, vals = hp.maximize(restarts=2, inits=inits, seed=2, maxiter=20000)
    f = hp.synth(cf)
    f /= np.mean(np.linalg.norm(f, axis=1) ** q) ** (1 / q)
    near = np.abs(zeta + 1) < 10 * (1 - r)
    mass_near = np.mean(np.where(near, np.linalg.norm(f, axis=1) ** q, 0))
    # dual
    dp = DualProblem(Psi, p, K)
    G1 = np.zeros((M, 2, 2), dtype=complex)
    G1[:, 0, 0] = zeta * kpow(rho, zeta, pp)
    c1, cG = dp.analysis(G1), dp.analysis(G_U)
    LB2, th, ps = max(((dp.value(np.cos(t) * c1 + np.sin(t) * np.exp(1j * s) * cG), t, s)
                       for t in np.linspace(0.01, 1.56, 60) for s in np.linspace(0, 2 * np.pi, 12, endpoint=False)))
    init2 = np.cos(th) * c1 + np.sin(th) * np.exp(1j * ps) * cG
    y = np.einsum("jab,jb->ja", Psi, f)
    Y = np.fft.fft(y, axis=0) / M
    Y[: M // 2] = 0
    hfm = np.fft.ifft(Y, axis=0) * M               # H f in H^2_-
    g = np.conj(hfm)                                # g in H^2_0
    Grank1 = np.einsum("ja,jb->jab", f, g)          # f g^t, n x m
    init1 = dp.analysis(Grank1)
    LB_r1 = dp.value(init1)
    LBopt, cbest = dp.maximize([init1, init2, 0.5 * (init1 / np.linalg.norm(init1) + init2 / np.linalg.norm(init2))], maxiter=30000)
    Gb = dp.synth(cbest)
    sv = np.linalg.svd(Gb, compute_uv=False)
    rank_ratio = np.mean(sv[:, 1] / sv[:, 0])
    print(f"p={p} (a,b)=({a_par},{b_par}) eps={eps} r={r}: M={M}, K=N={K};  ||H_U||={hU:.6f};  limits: dist->{lim_d:.6f}, ||H||<={lim_h:.6f}", flush=True)
    print(f"    LB2term={LB2:.6f}  LB(rank-1 seed)={LB_r1:.6f}  LBopt={LBopt:.6f}  UB={UB:.6f}  HL={HL:.6f} (best-2nd {vals.max() - np.sort(vals)[-2]:.1e})"
          f"  LBopt-HL={LBopt - HL:+.2e}  mean s2/s1 of dual G={rank_ratio:.3f}  mass of |f|^q near -1={mass_near:.3f}  [{time.time() - t0:.0f}s]", flush=True)
