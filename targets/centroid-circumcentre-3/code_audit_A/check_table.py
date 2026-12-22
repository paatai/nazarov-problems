# Own numbers for the table in Section 6 of constructor_A.md (evidence only).  Q_kappa = {xi in P, 0 <= y <= m(xi)}, m = min( sqrt(1-|xi|^2), kappa*min_j(1/(k-1)+<xi,q_j>) ).
# Every such Q lies in the unit ball and has diam Q = sqrt(2k/(k-1)) exactly: |x-x'|^2 <= 2-2<xi,xi'> <= 2+2/(k-1), since min of <xi,xi'> over PxP is attained at vertices.
import numpy as np
from scipy.optimize import minimize_scalar
def simplex(k):
    E = np.eye(k)-1/k; P = E@np.linalg.svd(E)[2].T[:, :k-1]; return P/np.linalg.norm(P, axis=1)[:, None]
def nodes(k, n):   # midpoint rule in barycentric coordinates by symmetric subdivision (k = 2,3), quasi random (k = 4)
    P = simplex(k)
    if k == 2: t = (np.arange(n*n)+.5)/(n*n); B = np.c_[t, 1-t]
    elif k == 3:
        i, j = np.meshgrid(np.arange(n), np.arange(n), indexing='ij'); a = i+j < n; u = np.c_[(i[a]+1/3)/n, (j[a]+1/3)/n]; b = i+j < n-1; w = np.c_[(i[b]+2/3)/n, (j[b]+2/3)/n]; B = np.r_[u, w]; B = np.c_[B, 1-B.sum(1)]
    else:
        g = np.array([1.2207440846057596, 1.4902161200999531, 1.8191725133961645]); x = np.sort((np.arange(400000)[:, None]/g+.5) % 1, axis=1); B = np.diff(np.c_[np.zeros(len(x)), x, np.ones(len(x))], axis=1)
    return B@P, P
N = {k: nodes(k, {2: 400, 3: 500, 4: 0}[k]) for k in (2, 3, 4)}
def val(d, k, kap):
    X, P = N[k]; m = np.minimum(np.sqrt(np.maximum(1-(X**2).sum(1), 0)), kap*(1/(k-1)+(X@P.T).min(1))); return (m**(d-k+2)).mean()/(d-k+2)/((m**(d-k+1)).mean()/(d-k+1))/np.sqrt(2*k/(k-1))
print(' d   ' + '   '.join('k=%d (best kappa)' % k for k in (2, 3, 4)) + '     k=3, kappa=inf')
for d in (3, 4, 5, 6, 8, 10, 20, 50):
    r = []
    for k in (2, 3, 4):
        if d < k: r.append((0, 0)); continue
        g = np.exp(np.linspace(np.log(.3), np.log(60), 60)); v = [val(d, k, x) for x in g]; j = int(np.argmax(v)); o = minimize_scalar(lambda x: -val(d, k, x), bounds=(g[max(j-1, 0)], g[min(j+1, 59)]), method='bounded'); r.append((-o.fun, o.x))
    print('%2d   ' % d + '   '.join('%.4f (%.2f)' % x for x in r) + '     %.4f' % val(d, 3, 1e9))
