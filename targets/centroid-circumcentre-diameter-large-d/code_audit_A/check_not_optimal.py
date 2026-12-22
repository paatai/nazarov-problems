# Are the bodies of Theorem 1 (a) optimal?  First order test (evidence only).  Cut K_eps by planes through the facets F_i x {0} of P x {0} with a small inclination: o, R and diam K do not change
# (all points (q_j,0) stay), and |g| grows iff the mean height of the part that is cut off, (n+1)/(n+2) E_F m^(n+2)/E_F m^(n+1), is smaller than E|z| = n/(n+1) E_P m^(n+1)/E_P m^n,  m = sqrt(1-|xi|^2).
import numpy as np
rng = np.random.default_rng(5); N = 2000000
def X2(k, N):   # |xi|^2 for a uniform point of the regular simplex with k vertices, circumradius 1
    if k == 1: return np.zeros(N)
    B = rng.exponential(size=(N, k)); s = B.sum(1); q = (B*B).sum(1)/s**2; return q-(1-q)/(k-1)
def ratio(x, a, b):   # E x^a / E x^b with standard error
    A, B = x**a, x**b; r = A.mean()/B.mean(); return r, (A-r*B).std()/B.mean()/np.sqrt(len(x))
for d in (5, 6, 7, 8, 9, 10, 12, 15, 20, 30):
    out = []
    M = N if d < 13 else N//4
    for k in range(max(2, d//2-1), min(d//2+2, d-1)+1):
        n = d-k+1; r, s = ratio(1-X2(k, M), (n+1)/2, n/2); c = 1/(k-1)**2; f, t = ratio(1-c-(1-c)*X2(k-1, M), (n+2)/2, (n+1)/2); v = np.sqrt((k-1)/(2*k))*n/(n+1)*r; out.append((v, k, n/(n+1)*r-(n+1)/(n+2)*f, np.hypot(s, t)))
    v, k, g, s = max(out); print('d=%2d best k=%d  |g|/D=%.5f   (mean height)-(mean height of the part cut off) = %+.5f (s.e. %.5f)' % (d, k, v, g, s))
