"""Minimal multiplier norm for exact interpolation in the ansatz of Question q:junction.

nu*(r) = min max( max_t |G_lo(t)|/B_lo(t), max_t |G_hi(t)| )  over analytic polynomials of degree <= K
with  R(lambda) int_I e_lambda (f_lo G_lo + f_hi G_hi) = u_lambda  for lambda in the zone,
optionally with G_lo(-1) = 0 (needed for decay of the leakage far above the zone).
Here B_lo = exp(-eta |f_hi|).  Then T/nu* has relative errors 1 - 1/nu* on the zone, so q:junction
(with a uniform rho_0 < 1) needs nu*(r) to stay bounded.

Lawson's iteratively reweighted least squares.  For weights w >= 0 with sum 1 on the two grids,
phi(w) = min sum w |G/B|^2 subject to the constraints satisfies phi(w) <= nu*^2, so sqrt(phi(w))
is a lower bound and the sup of the current iterate an upper bound for the grid problem.
Usage: python3 qjunction_lawson.py r Kf kind [vanish|free] [iters] [eta]
"""
import sys, time
import numpy as np
import scipy.linalg as sl
from qjunction_socp import config, targets, moment_matrix


def setup(r, Kf, kind, eta=0.03, nplus_f=3, Mf=8):
    lam, R, coset = config(r, nplus_f * r)
    u = targets(lam, coset, kind)
    zone = (R >= r / 2) & (R < 2 * r)
    lo = zone & (coset == 0); hi = zone & (coset == 1)
    w = u / R
    K = int(Kf * r)
    M = int(Mf * (K + 1))
    t = np.arange(M) / M
    fhi = np.fft.ifft(np.zeros(M))  # placeholder
    fhi = np.exp(-2j * np.pi * np.outer(t, lam[hi])) @ w[hi]
    Blo = np.exp(-eta * np.abs(fhi))
    Alo = moment_matrix(lam[zone], lam[lo], w[lo], K) * R[zone][:, None]
    Ahi = moment_matrix(lam[zone], lam[hi], w[hi], K) * R[zone][:, None]
    return dict(lam=lam, R=R, coset=coset, u=u, zone=zone, lo=lo, hi=hi, K=K, M=M, t=t,
                Blo=Blo, A=np.hstack([Alo, Ahi]), b=u[zone], r=r, eta=eta)


def toeplitz_from_weights(wt, K, M):
    # Q[k,l] = sum_m wt_m e((l-k) t_m) = c(l-k), c(j) = sum_m wt_m e(j t_m)
    c = np.fft.ifft(wt) * M          # c[j] = sum_m wt_m e(j m/M)
    col = np.conj(c[:K + 1])         # Q[k,0] = c(-k) = conj(c(k))
    row = c[:K + 1]                  # Q[0,l] = c(l)
    return sl.toeplitz(col, row)


def lawson(S, vanish=True, iters=400, p=1.0, verbose=True):
    K, M, A, b = S['K'], S['M'], S['A'], S['b']
    n1 = K + 1
    if vanish:
        row = np.concatenate([(-1.0) ** np.arange(n1), np.zeros(n1)])[None, :]
        A = np.vstack([A, row]); b = np.concatenate([b, [0.0]])
    wlo = np.ones(M) / (2 * M); whi = np.ones(M) / (2 * M)
    best_up = np.inf; best_low = 0.0; hist = []
    E = None
    for it in range(iters):
        Qlo = toeplitz_from_weights(wlo / S['Blo'] ** 2, K, M)
        Qhi = toeplitz_from_weights(whi, K, M)
        reg = 1e-13 * max(np.trace(Qlo).real, np.trace(Qhi).real) / n1
        Llo = sl.cho_factor(Qlo + reg * np.eye(n1), lower=True)
        Lhi = sl.cho_factor(Qhi + reg * np.eye(n1), lower=True)
        AH = A.conj().T
        X = np.vstack([sl.cho_solve(Llo, AH[:n1]), sl.cho_solve(Lhi, AH[n1:])])   # Q^{-1} A^*
        Gm = A @ X
        lam_ = np.linalg.solve(Gm, b)
        g = X @ lam_
        phi = np.real(np.vdot(lam_, b))   # = g^* Q g
        low = np.sqrt(max(phi, 0.0))
        x, y = g[:n1], g[n1:]
        Gx = np.fft.fft(np.concatenate([x, np.zeros(M - n1)]).conj()).conj()   # sum_k x_k e(k t_m)
        Gy = np.fft.fft(np.concatenate([y, np.zeros(M - n1)]).conj()).conj()
        elo = np.abs(Gx) / S['Blo']; ehi = np.abs(Gy)
        up = max(elo.max(), ehi.max())
        if up < best_up:
            best_up = up; E = (x.copy(), y.copy())
        best_low = max(best_low, low)
        hist.append((it, low, up))
        if verbose and (it % 50 == 0 or it == iters - 1):
            print(f"   it={it} lower={best_low:.5f} upper={best_up:.5f}", flush=True)
        wlo = wlo * elo ** p; whi = whi * ehi ** p
        s = wlo.sum() + whi.sum()
        wlo /= s; whi /= s
        if best_up - best_low < 1e-4 * best_up:
            break
    return best_low, best_up, E, hist


if __name__ == '__main__':
    r = int(sys.argv[1]); Kf = float(sys.argv[2]); kind = sys.argv[3]
    vanish = (len(sys.argv) <= 4) or sys.argv[4] != 'free'
    iters = int(sys.argv[5]) if len(sys.argv) > 5 else 400
    eta = float(sys.argv[6]) if len(sys.argv) > 6 else 0.03
    t0 = time.time()
    S = setup(r, Kf, kind, eta)
    low, up, E, hist = lawson(S, vanish, iters)
    print(f"r={r} K={S['K']} kind={kind} vanish={vanish} eta={eta}: nu* in [{low:.4f}, {up:.4f}]  "
          f"-> rho0 = 1-1/nu* in [{1-1/low:.4f}, {1-1/up:.4f}]  time={time.time()-t0:.0f}s", flush=True)
