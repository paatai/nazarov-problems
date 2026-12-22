# Curated by Paata Ivanisvili
"""Audit computation for constructor_A_asymptotics.md: the reduced problem (after averaging in psi) on a logarithmic grid in |phi|, so that ranges of
|phi| up to exp(60) can be reached.  Independent of code_A (which uses a linear lattice with |phi| <= 1024 steps).

H(L,s) >= 0, |phi| = exp(-L), sigma = s/S; h = H-k is the function h of Section 3.4.  H(L,0) = 0, H(L,s) = 0 for L <= 0, and H is the least solution of
  H(L,s) >= 1/2 sum_{+-} (1+-xi) H(L-log(1+-xi), s+-D) + |D| |xi|                                         s+D <= S, |xi| <= 1
  H(L,s) >= 1/2 [ sp(1+xi) H(L-log(1+xi),S) + (1-xi) H(L-log(1-xi),s-D) ] - 1/2 k (sp-1)(1+xi) + D |xi|,  sp = (s+D)/S > 1 (all jumps, not only xi = -1)
k(Lambda) = max_s H(Lambda,s) is the critical constant if the smallest |phi| is exp(-Lambda) (for L > Lambda the value at Lambda is used).
Policy iteration with sparse linear systems; linear interpolation in L.  Prediction: slope of k(Lambda) -> theta_S of limit_problem_lp.py.
usage: python3 reduced_log_scale.py
"""
import math
import sys

import numpy as np
from scipy.sparse import csr_matrix, identity
from scipy.sparse.linalg import splu


def solve(S, jumps, lams, M=16, NX=24):
    dl = math.log(2) / M
    xis = sorted(set([0.0, 1.0, -1.0] + [t * i / NX for i in range(1, NX) for t in (1, -1)] + [t * (1 - 2.0 ** -j) for j in range(5, 9) for t in (1, -1)]))
    prev = None; out = []
    for lam in lams:
        N = int(round(lam / dl)); n = (N + 1) * (S + 1); H = np.zeros((N + 1, S + 1)); I = np.arange(1, N + 1)
        acts = {s: [(D, x) for D in range(0, s + 1) for x in xis if (s + D <= S or jumps) and not (D == 0 and x <= 0)] for s in range(1, S + 1)}
        shift = {x: (np.log(1 / (1 + x)) / dl if x > -1 else None) for x in xis}

        def ev(row, a):                                          # a H(L-log a) by interpolation
            if a <= 0:
                return 0.0
            u = I - math.log(a) / dl; u = np.clip(u, 0, N); m = np.minimum(u.astype(int), N - 1); w = u - m
            return a * ((1 - w) * row[m] + w * row[m + 1])
        def iterate(k, H, pol):                                  # policy iteration for fixed k; None if H exceeds k (k is below the critical value)
            for it in range(60):
                for s in range(1, S + 1):
                    first = pol[1, s] < 0
                    best = np.full(N, -1.0) if first else H[1:, s] + 1e-10; arg = pol[1:, s].copy()
                    for q, (D, x) in enumerate(acts[s]):
                        if first and s + D > S:
                            continue
                        sp = (s + D) / S if s + D > S else 1.0
                        t = 0.5 * (sp * ev(H[:, min(s + D, S)], 1 + x) + ev(H[:, s - D], 1 - x)) + D / S * abs(x) - 0.5 * k * (sp - 1) * (1 + x)
                        b = t > best; best = np.where(b, t, best); arg = np.where(b, q, arg)
                    pol[1:, s] = arg
                R, C, W, r = [], [], [], np.zeros(n)
                for s in range(1, S + 1):
                    for q in np.unique(pol[1:, s]):
                        D, x = acts[s][q]; i = I[pol[1:, s] == q]; idx = i * (S + 1) + s
                        sp = (s + D) / S if s + D > S else 1.0
                        r[idx] = D / S * abs(x) - 0.5 * k * (sp - 1) * (1 + x)
                        for a, f, s1 in ((1 + x, sp, min(s + D, S)), (1 - x, 1.0, s - D)):
                            if a <= 0 or s1 == 0:
                                continue
                            u = np.clip(i - math.log(a) / dl, 0, N); m = np.minimum(u.astype(int), N - 1); w = u - m
                            for mm, ww in ((m, 1 - w), (m + 1, w)):
                                R.append(idx); C.append(mm * (S + 1) + s1); W.append(0.5 * f * a * ww)
                if R:
                    P = csr_matrix((np.concatenate(W), (np.concatenate(R), np.concatenate(C))), shape=(n, n)).tocsc()
                    H1 = splu((identity(n) - P).tocsc()).solve(r).reshape(N + 1, S + 1)
                else:
                    H1 = r.reshape(N + 1, S + 1)
                H1[0] = 0; H1[:, 0] = 0
                if not np.isfinite(H1).all() or H1.max() > k + 1e-9 or H1.min() < -1e-6:
                    return None, pol, it
                d = np.abs(H1 - H).max(); H = H1
                if d < 1e-9:
                    break
            return H, pol, it
        lo, hi = 0.0, 0.8 * N * dl + 4
        H, pol, it = iterate(hi, H, np.zeros((N + 1, S + 1), int) - 1)
        assert H is not None
        while hi - lo > 1e-6:
            top = H[N].max(); lo = max(lo, min(top, hi)); k = 0.5 * (lo + hi) if jumps else top
            if not jumps:
                hi = top; break
            H2, pol2, it = iterate(k, H.copy(), pol.copy())
            if H2 is None:
                lo = k
            else:
                hi, H, pol = k, H2, pol2
        k = hi
        sl = (k - prev[1]) / (N * dl - prev[0]) if prev else float("nan")
        print("S = %2d, jumps %d, Lambda = %6.2f: k = %8.4f, slope %.5f" % (S, jumps, N * dl, k, sl), flush=True)
        prev = (N * dl, k); out.append((N * dl, k))
    return out


if __name__ == "__main__":
    lams = [4, 6, 8, 12, 16, 24, 36, 48]
    for S, j in ((4, 1), (8, 0), (8, 1), (16, 1)):
        solve(S, j, lams)
