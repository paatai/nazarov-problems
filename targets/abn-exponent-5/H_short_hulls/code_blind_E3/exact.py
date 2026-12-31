# Curated by Paata Ivanisvili
# Levels of unions of N intervals from the closed formula u'(x) = +-P(x)/sqrt|prod (x-a_i)(x-b_i)|, P monic of degree N, int_{block j} u' = 0 for all j.
# Substitution t = g sinh^2 s at an end with neighbouring gap g, t = v^2 at an outer end; composite Gauss-Legendre. Accurate for all gaps (1e-300 ... 1).
import numpy as np
X16, W16 = np.polynomial.legendre.leggauss(16)
def _setup(L, g):
    L = [np.atleast_1d(np.asarray(x, float)) for x in L]; g = [np.atleast_1d(np.asarray(x, float)) for x in g]; Z = np.broadcast_arrays(*L, *g); N = len(L)
    return N, np.array(Z[:N]), np.array(Z[N:])
def _dist(N, L, g, j, t, left):
    # signed differences x-a_i, x-b_i, x-c_i (c_i = centre of block i), x = point of block j at distance t from its left (right) end; no cancellation
    tl, tr = (t, L[j][:, None]-t) if left else (L[j][:, None]-t, t); A = []; B = []; C = []
    for i in range(N):
        if i == j: A.append(tl); B.append(-tr); C.append(tl-L[j][:, None]/2 if left else L[j][:, None]/2-tr)
        elif i < j:
            s = sum(g[k] for k in range(i, j))+sum((L[k] for k in range(i+1, j)), np.zeros_like(L[0])); B.append(s[:, None]+tl); A.append((s+L[i])[:, None]+tl); C.append((s+L[i]/2)[:, None]+tl)
        else:
            s = sum(g[k] for k in range(j, i))+sum((L[k] for k in range(j+1, i)), np.zeros_like(L[0])); A.append(-(s[:, None]+tr)); B.append(-((s+L[i])[:, None]+tr)); C.append(-((s+L[i]/2)[:, None]+tr))
    return A, B, C
def _half(N, L, g, j, left, T, coef=None):
    # int over the part of block j within distance T of its left/right end of q_k/sqrt|Pi| for k = 0..N (q_0 = prod(x-c_i), q_k = prod_{i != k}); with coef: of the combination
    gap = None if (left and j == 0) or (not left and j == N-1) else (g[j-1] if left else g[j]); n = L.shape[1]
    smax = np.sqrt(T) if gap is None else np.arcsinh(np.sqrt(T/gap)); K = 2 if gap is None else int(np.ceil(smax.max()/1.2))+1; out = np.zeros((N+1, n)) if coef is None else np.zeros(n)
    for p in range(K):
        s = smax[:, None]*(p+(X16[None]+1)/2)/K; w = smax[:, None]/K*W16[None]/2; t = s*s if gap is None else gap[:, None]*np.sinh(s)**2
        A, B, C = _dist(N, L, g, j, t, left); R = np.ones_like(t)
        for i in range(N):
            if i == j: R = R*(-B[i] if left else A[i])          # far end of the block; the near end is absorbed by the substitution
            elif gap is not None and i == (j-1 if left else j+1): R = R*np.abs(A[i] if left else B[i])     # the near end of the neighbour is absorbed too
            else: R = R*np.abs(A[i])*np.abs(B[i])
        w = 2*w/np.sqrt(R); q = [np.prod(C, axis=0)]+[np.prod([C[i] for i in range(N) if i != k], axis=0) if N > 1 else np.ones_like(t) for k in range(N)]
        if coef is None:
            for k in range(N+1): out[k] += (q[k]*w).sum(1)
        else: out += (sum(coef[k][:, None]*q[k] for k in range(N+1))*w).sum(1)
    return out
def level(L, g, j, kappa=None, full=False):
    # 2 max u on block j (j = 0..N-1); with kappa: 2 max u on the part of block j within kappa of its left end
    N, L, g = _setup(L, g); n = L.shape[1]; I = np.array([_half(N, L, g, i, True, L[i]/2)+_half(N, L, g, i, False, L[i]/2) for i in range(N)])   # (block, k, n)
    al = np.linalg.solve(np.moveaxis(I[:, 1:], 2, 0), -np.moveaxis(I[:, :1], 2, 0))[:, :, 0]; coef = [np.ones(n)]+[al[:, k] for k in range(N)]
    def P(t, left): A, B, C = _dist(N, L, g, j, t[:, None], left); return sum(coef[k]*(np.prod(C, axis=0) if k == 0 else np.prod([C[i] for i in range(N) if i != k-1], axis=0) if N > 1 else 1.)[:, 0] for k in range(N+1))
    h = L[j]/2; sl = np.sign(P(np.zeros(n), True)); inleft = sl*P(h, True) <= 0          # the zero of P lies in the left half
    lo = np.zeros(n); hi = h.copy(); s0 = np.where(inleft, sl, np.sign(P(np.zeros(n), False)))
    for _ in range(60): c = (lo+hi)/2; v = np.where(inleft, P(c, True), P(c, False))*s0 > 0; lo = np.where(v, c, lo); hi = np.where(v, hi, c)
    z = (lo+hi)/2; vl = 2*np.abs(_half(N, L, g, j, True, z, coef)); vr = 2*np.abs(_half(N, L, g, j, False, z, coef)); lev = np.where(inleft, vl, vr)
    if full: return lev, al, z, inleft          # al[k]: P = q_0 + sum_k al[k] q_{k+1}; zero of P in block j at distance z from the left (inleft) or right end
    if kappa is None: return lev
    kappa = np.broadcast_to(np.asarray(kappa, float), (n,)).copy(); first = (inleft & (kappa >= z)) | (~inleft & (kappa >= L[j]-z)); k1 = np.minimum(kappa, h); v1 = 2*np.abs(_half(N, L, g, j, True, k1, coef))
    return np.where(first | (kappa > h), lev, v1)        # (for kappa > half the block the full level is returned: an upper bound)
if __name__ == '__main__':
    from two import V1, V2
    from lev3 import lev3
    for m, e in [(.1, 1e-3), (.1, 1e-9), (.05, 1e-30), (.3, .2), (1e-4, .004)]: print(m, e, 'V1 %.12f %.12f' % (V1(m, e), level([1-m, m], [e], 0)[0]), 'V2 %.12f %.12f' % (V2(m, e), level([1-m, m], [e], 1)[0]))
    for a in [(.05, .02, .85, .03, .1), (.05, 1e-20, .85, .03, .1), (.2, .01, .1, .02, .7), (1., .01, .01, .02, .03)]: print(a, 'mid %.10f' % level([a[0], a[2], a[4]], [a[1], a[3]], 1)[0], 'lev3 n=64: %.10f' % lev3(a[1], a[2], a[3], a[4], A=a[0], n=64))
