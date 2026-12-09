"""Blind reconstruction D, numerics (evidence only).

For H = P_{n-1} + e_D P_{m-1} and the semicircle weight W_L (paper, Sec. 6.1), the Chebyshev
block U_k(t_L), k<n, is orthonormal and bounded by b_L on I.  V = H minus P_{n-1} (orthogonal
complement) is spanned by r_l = (I-Pi)(E U_l), l<m, E = exp(i Lam t), Lam = L D / 2, whose
U_k-coefficients (k>=n) are c_{k-l} - c_{k+l+2}, c_j = i^j J_j(Lam), c_{-j} = c_j.

We compute: the Gram-Schmidt basis of V (QR of the coefficient matrix), its sup on I
(|t| <= 1/L), the Christoffel function sup_I K_V, lambda_min of the Gram matrix of the r_l, and the
constant C of eq. (CL) of the paper for the full basis (Chebyshev block + GS basis of V).
"""
import sys
import numpy as np


def bessel_rel(lam, lo, hi):
    """Returns (val, logfac): J_nu(lam) = val[nu-lo] * exp(logfac) for nu = lo..hi
    (Miller backward recurrence down to nu = 0, normalised by J_0 + 2 sum J_{2k} = 1)."""
    N = int(hi + 400 + 15 * np.sqrt(lam + 1.0))
    out = np.zeros(hi - lo + 1)
    logscale = np.zeros(hi - lo + 1)
    y1, y0 = 0.0, 1e-200   # y_{nu+1}, y_nu at nu = N
    cur_log = 0.0
    norm_sum = 0.0         # sum of (J_0 + 2 sum J_2k) in units exp(cur_log)
    for nu in range(N, -1, -1):
        if lo <= nu <= hi:
            out[nu - lo] = y0
            logscale[nu - lo] = cur_log
        if nu % 2 == 0:
            norm_sum += (1.0 if nu == 0 else 2.0) * y0
        if nu == 0:
            break
        ym1 = (2.0 * nu / lam) * y0 - y1
        y1, y0 = y0, ym1
        if abs(y0) > 1e200:
            y0 /= 1e200
            y1 /= 1e200
            norm_sum /= 1e200
            cur_log += np.log(1e200)
    lognorm = np.log(abs(norm_sum)) + cur_log
    lmag = np.log(np.abs(out) + 1e-320) + logscale
    m = lmag.max()
    val = np.sign(out) * np.exp(lmag - m) * np.sign(norm_sum)
    val[np.abs(out) == 0] = 0.0
    return val, m - lognorm


def analyse(n, m, D, L, nphi_factor=16, return_funcs=False):
    lam = L * D / 2.0
    bL = (1 - L ** -2) ** -0.5
    mm = (4 / (np.pi * L)) ** 2 * (1 - L ** -2) ** 0.5  # m_L M_L
    # index range of c needed: |k-l| .. k+l+2 for k in [n, K], l<m
    K = int(max(n + m + 60, lam + 40 * (lam + 1) ** (1 / 3) + 60, n + 400))
    lo = max(0, n - m)
    hi = K + m + 2
    J, logfac = bessel_rel(lam, lo, hi)
    def c(j):
        j = abs(j)
        return (1j) ** (j % 4) * J[j - lo]
    rows = np.arange(n, K + 1)
    A = np.zeros((len(rows), m), dtype=complex)
    for l in range(m):
        for i, k in enumerate(rows):
            A[i, l] = c(k - l) - c(k + l + 2)
    # truncate negligible tail
    rown = np.abs(A).max(axis=1)
    keep = np.nonzero(rown > 1e-18 * rown.max())[0]
    last = max(keep.max() + 1, m + 5)
    A = A[:last]
    rows = rows[:last]
    # Gram matrix of the r_l in absolute units (columns of E U_l have norm 1)
    scale = np.linalg.norm(A[:, 0])
    G = A.conj().T @ A
    ev = np.linalg.eigvalsh(G / scale ** 2)
    scale = scale * np.exp(logfac)
    Q, Rr = np.linalg.qr(A)
    # evaluate v_j(cos phi) sin phi = sum_k Q_kj sin((k+1) phi) via FFT
    kmax = rows[-1] + 1
    M = 1 << int(np.ceil(np.log2(nphi_factor * (kmax + 1))))
    coef = np.zeros((M, m), dtype=complex)
    coef[rows + 1, :] = Q
    Pp = np.fft.ifft(coef, axis=0) * M          # sum_k Q_kj e^{i (k+1) phi_s}, phi_s = 2 pi s / M
    s = np.arange(M)
    phi = 2 * np.pi * s / M
    Pm = Pp[(-s) % M, :]                          # value at -phi
    phiL = np.arccos(1.0 / L)
    sel = (phi >= phiL) & (phi <= np.pi - phiL)
    vals = (Pp[sel] - Pm[sel]) / (2j * np.sin(phi[sel]))[:, None]
    supGS = np.abs(vals).max()
    KV = (np.abs(vals) ** 2).sum(axis=1).max()
    B = max(bL, supGS)
    C = max(bL ** 0.5, B * mm ** 0.25)
    res = dict(n=n, m=m, D=D, L=L, lam=lam, supGS=supGS, supK=KV ** 0.5,
               lmin=ev[0] * scale ** 2, lmin_rel=ev[0], C=C)
    if return_funcs:
        res["phi"] = phi[sel]
        res["vals"] = vals
    return res


def Dgrid(n, m):
    g = list(np.geomspace(0.02, 0.3 * (n + m), 12))
    g += list(np.linspace(0.3 * (n + m), 3.0 * (n + m), 61))
    g += list(np.geomspace(3.0 * (n + m), 12.0 * (n + m), 8))
    return sorted(set(float(x) for x in g))


if __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1].split(",")]
    ms = [int(x) for x in sys.argv[2].split(",")]
    Ls = [1.1, 1.24, 1.5, 2.0, 2.5, 3.0]
    for m in ms:
        for n in ns:
            worst_best = (0, None)
            worst_rule = (0, None)
            worst_K = {L: (0, None) for L in Ls}
            for D in Dgrid(n, m):
                Cs = {}
                for L in Ls:
                    r = analyse(n, m, D, L)
                    Cs[L] = r
                    if r["supK"] > worst_K[L][0]:
                        worst_K[L] = (r["supK"], D)
                best = min(Cs.values(), key=lambda r: r["C"])
                if best["C"] > worst_best[0]:
                    worst_best = (best["C"], D, best["L"])
                rule = Cs[1.24] if D <= 1.17 * (n + 1) else Cs[3.0]
                if rule["C"] > worst_rule[0]:
                    worst_rule = (rule["C"], D)
            print(f"m={m} n={n:4d}  max_D min_L C = {worst_best[0]:.4f} (D={worst_best[1]:.3f}, L={worst_best[2]})"
                  f"   rule(1.24/3) C = {worst_rule[0]:.4f} (D={worst_rule[1]:.3f})   "
                  + "  ".join(f"supK[L={L}]={worst_K[L][0]:.3f}@D/(n+m)={worst_K[L][1]/(n+m):.2f}" for L in (1.24, 3.0)),
                  flush=True)
