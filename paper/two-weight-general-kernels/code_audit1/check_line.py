# Curated by Paata Ivanisvili
# Attempt to refute Theorem 1.1 with Proposition 8.2 on the line: N <= C (A + T) for every kernel in K(C_0), common point masses allowed.
# sigma, w live on the same N points; kernel without truncation, zero on the diagonal (the supremum over (a,b) only increases the right side).
# A = one-tailed constants (for given atoms the hull is the best interval), T = the two local tests on indicators of all intervals.
# Hill climbing over positions (logarithms of the gaps, between -8 and 8) and masses; printed: the largest ratio N/(A + T) that was found.
import numpy as np, sys
rng = np.random.default_rng(11)
kernels = {
 '1/(x-y)': lambda x, y: 1/(x - y),
 '1/|x-y|': lambda x, y: 1/np.abs(x - y),
 'cos(3 log|x-y|)/|x-y|': lambda x, y: np.cos(3*np.log(np.abs(x - y)))/np.abs(x - y),
 '(1 + sin log(|x-y|+|x|))/(x-y)': lambda x, y: (1 + np.sin(np.log(np.abs(x - y) + np.abs(x) + 1e-300)))/(x - y),
}
def tail(p, w, s):
    n = len(p); W = np.concatenate([[0], np.cumsum(w)]); i, j = np.triu_indices(n)
    c = (p[i] + p[j])/2; l = p[j] - p[i]; out = (p[None, :] < p[i][:, None]) | (p[None, :] > p[j][:, None])
    den = np.where(out, l[:, None] + np.abs(p[None, :] - c[:, None]), 1.)
    return np.sqrt(((W[j + 1] - W[i])*(out*s/den**2).sum(1)).max())
def test(K, s, w):
    n = len(s); C = np.concatenate([np.zeros((n, 1)), np.cumsum(K*s, 1)], 1); S = np.concatenate([[0], np.cumsum(s)]); best = 0.
    for i in range(n):
        F = (C[:, i + 1:] - C[:, [i]])**2*w[:, None]; F = np.concatenate([np.zeros((1, n - i)), np.cumsum(F, 0)])
        js = np.arange(i, n); m = S[js + 1] - S[i]; v = F[js + 1, js - i] - F[i, js - i]; k = m > 0
        if k.any(): best = max(best, (v[k]/m[k]).max())
    return np.sqrt(best)
def ratio(th, n, ker):
    p = np.cumsum(np.exp(np.clip(th[:n], -8, 8))); p = p - p[n//2]; s, w = [np.where(t > -12, np.exp(np.minimum(t, 12)), 0) for t in (th[n:2*n], th[2*n:])]
    X, Y = p[:, None], p[None, :]; D = np.eye(n, dtype=bool); K = np.where(D, 0, ker(X, np.where(D, X + 1, Y)))
    N = np.linalg.norm(np.sqrt(w)[:, None]*K*np.sqrt(s), 2); R = tail(p, w, s) + tail(p, s, w) + test(K, s, w) + test(K.T, w, s)
    return N/R if R > 0 else 0
for name, ker in kernels.items():
    row = []
    for n in (4, 8, 16, 32):
        best = 0
        for start in range(6):
            th = np.concatenate([rng.normal(size=n)*2, rng.normal(size=2*n)*3 - 14*(rng.random(2*n) < .3)]); r = ratio(th, n, ker); h = 1.
            for step in range(2500 if n < 32 else 1500):
                q = th + h*rng.normal(size=3*n)*(rng.random(3*n) < 3/n/2); v = ratio(q, n, ker)
                if v > r: th, r, h = q, v, min(h*1.3, 4)
                else: h = max(h*.985, .02)
            best = max(best, r)
        row.append('N=%d: %.3f' % (n, best))
    print('%-32s %s' % (name, '   '.join(row))); sys.stdout.flush()
