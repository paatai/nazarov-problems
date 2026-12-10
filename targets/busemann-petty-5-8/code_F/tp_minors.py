"""Minors of the truncated power kernel K(t,tau) = (t - tau)_+^beta (evidence only).

For r = 2,3,4 and several beta, sample ordered t_1<..<t_r, tau_1<..<tau_r and record the most
negative normalised minor det[K(t_i,tau_j)] / prod_i max_j K(t_i,tau_j).
Classical expectation (Pólya frequency functions of finite order): for non-integer beta,
TP_r holds iff beta >= r - 2; for integer beta >= 0 the kernel is TP of every order.
Uses mpmath with 40 digits for the determinants.
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 40


def minor(ts, taus, beta):
    r = len(ts)
    M = mp.matrix(r, r)
    for i in range(r):
        for j in range(r):
            d = ts[i] - taus[j]
            M[i, j] = mp.mpf(d) ** beta if d > 0 else mp.mpf(0)
    rows = [max(M[i, j] for j in range(r)) for i in range(r)]
    nrm = mp.fprod(rows)
    if nrm == 0:
        return mp.mpf(0)
    try:
        return mp.det(M) / nrm
    except (TypeError, ZeroDivisionError):
        return mp.mpf(0)


def scan(beta, r, N, rng):
    worst = mp.mpf(0)
    arg = None
    for _ in range(N):
        pts = np.sort(rng.uniform(0, 1, 2 * r))
        # random interleaving: choose which points are t's
        idx = np.sort(rng.choice(2 * r, r, replace=False))
        ts = pts[idx]
        taus = np.delete(pts, idx)
        val = minor([mp.mpf(x) for x in ts], [mp.mpf(x) for x in taus], mp.mpf(beta))
        if val < worst:
            worst, arg = val, (ts, taus)
    return worst, arg


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    for beta in ["0.5", "1", "1.5", "2.5", "3.5"]:
        for r in (2, 3, 4, 5):
            w, arg = scan(beta, r, N, rng)
            s = f"beta={beta} r={r}: most negative normalised minor = {mp.nstr(w, 6)}"
            if arg is not None:
                s += f"  at t={np.round(arg[0], 4).tolist()} tau={np.round(arg[1], 4).tolist()}"
            print(s, flush=True)
