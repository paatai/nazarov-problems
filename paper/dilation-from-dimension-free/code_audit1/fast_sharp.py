# Curated by Paata Ivanisvili
# Vectorized version of exact_sharp.py (same explicit formula, reflected: core side to the LEFT of x, B to the right, nu on (0,z), z = q_j).
# For x in the component k of A (just before the piece k of B) and nu ~ e^{sr} on (0,q_j), j >= k:
#      x <= x_{k,j}(s),   int_0^{x_{k,j}(s)} e^{sr} dr = T (1-b/T)^{1/delta},  T = int_0^{q_j},  b = mass of the pieces k..j.
import numpy as np
def log1mprod(le, lb, delta):
    """log(1-(1-eps)(1-beta)^{1/delta}) from le = log eps, lb = log beta, without underflow"""
    le, lb = np.broadcast_arrays(np.minimum(le, 0.0), np.minimum(lb, 0.0))
    small = np.maximum(le, lb) < -25                              # relative error below e^{-24}
    with np.errstate(divide='ignore', invalid='ignore', over='ignore', under='ignore'):
        big = np.log(-np.expm1(np.log1p(-np.exp(le))+np.log1p(-np.exp(lb))/delta))
    return np.where(small, np.logaddexp(le, lb-np.log(delta)), big)
S0 = np.concatenate([-np.logspace(4.5, -3, 220), [0.0], np.logspace(-3, 4.5, 220)])
def xkj(s, P, Q, k, j, delta):
    """explicit end point, vectorized in s, for one pair (k,j)"""
    return _x(np.asarray(s, float), P, Q, delta, k, np.array([j]))[:, 0]
def _x(S, P, Q, delta, k, J):
    out = np.empty((len(S), len(J))); q = Q[J]
    for sel, sign in ((S > 0, 1), (S < 0, -1), (S == 0, 0)):
        s = S[sel]
        if not s.size: continue
        if sign == 0:
            b = np.cumsum(Q[k:]-P[k:])[J-k]; out[sel] = q*(1-b/q)**(1/delta); continue
        t = np.abs(s)[:, None]
        if sign > 0:                                              # masses relative to e^{s q_j}; A-part of (0,q_j) = (0,p_k) + gaps after the pieces k..j-1
            a0 = np.concatenate([[0.0], Q[k:-1]]); a1 = P[k:]                  # intervals of A: (0,p_k), (q_k,p_{k+1}), ...
            lm = t*a1+np.log(-np.expm1(-t*(a1-a0)))                            # log(e^{s a1}-e^{s a0})
            cum = np.logaddexp.accumulate(lm, axis=1)[:, J-k]                  # log of the A-part up to p_j
            lT = t*q+np.log(-np.expm1(-t*q))
            out[sel] = np.logaddexp(0, lT+(cum-lT)/delta)/t
        else:                                                     # masses relative to 1 at r = 0
            lm = -t*P[k:]+np.log(-np.expm1(-t*(Q[k:]-P[k:])))
            lb = np.logaddexp.accumulate(lm, axis=1)[:, J-k]-np.log(-np.expm1(-t*q))
            out[sel] = -log1mprod(-t*q, lb, delta)/t
    return np.where(np.isnan(out), np.inf, out)
def right_thresholds(P, Q, delta, refine=True):
    """for every k: infimum over j >= k and s of x_{k,j}(s), and the minimizing (j,s)"""
    m = len(P); th = np.empty(m); arg = [None]*m
    for k in range(m):
        J = np.arange(k, m); X = _x(S0, P, Q, delta, k, J)
        i, jj = np.unravel_index(np.argmin(X), X.shape); best = X[i, jj]; a = (int(J[jj]), S0[i])
        lim = Q[k:]-(Q[k:]-P[k:])/delta                            # limit s -> +infinity for y = q_j (last piece only)
        if lim.min() < best: best = lim.min(); a = (int(k+np.argmin(lim)), np.inf)
        elif refine and 0 < i < len(S0)-1:
            lo, hi = S0[i-1], S0[i+1]
            for _ in range(7):
                g = np.linspace(lo, hi, 21); w = xkj(g, P, Q, k, a[0], delta); q = int(np.argmin(w))
                if w[q] < best: best = w[q]; a = (a[0], g[q])
                lo, hi = g[max(q-1, 0)], g[min(q+1, 20)]
        th[k] = best; arg[k] = a
    return th, arg
def core(B, delta, refine=True, info=False):
    P = np.array([p for p, q in B], float); Q = np.array([q for p, q in B], float); m = len(B)
    th, a1 = right_thresholds(P, Q, delta, refine); tl, a2 = right_thresholds(1-Q[::-1], 1-P[::-1], delta, refine)
    out = []; ends = np.concatenate([[0.0], np.column_stack([P, Q]).ravel(), [1.0]])
    for k in range(m+1):
        e, f = ends[2*k], ends[2*k+1]
        if f <= e: continue
        c = e if k == 0 else max(e, 1-tl[m-k]); d = f if k == m else min(f, th[k])
        if c <= d: out.append((float(c), float(d)))
    return (out, a1, a2) if info else out
