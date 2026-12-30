# Curated by Paata Ivanisvili
# Direct test of Lemma 2.1 and Theorem 1.3: the pairing (2.4) for nu_a on m = 2 or 3 lines, with a test function f that charges the origin.
import numpy as np
from numpy.polynomial.legendre import leggauss
u, wu = leggauss(48); u = (u+1)/2; wu = wu/2; p = 7
ph = u**p/(u**p+(1-u)**p); dph = p*(u*(1-u))**(p-1)/(u**p+(1-u)**p)**2
def panels(br):
    br = np.unique(np.array(br, float)); br = br[np.insert(np.diff(br) > 1e-12, 0, True)]
    x = np.concatenate([a+(b-a)*ph for a, b in zip(br[:-1], br[1:])]); w = np.concatenate([(b-a)*wu*dph for a, b in zip(br[:-1], br[1:])]); return x, w
def run(a, s, m, J):
    E = [np.array([np.cos(np.pi*l/m), np.sin(np.pi*l/m)]) for l in range(m)]
    P, Q = np.array([0.3, 0.1]), np.array([-0.2, -1.4])
    bump = lambda X, C: np.maximum(0, 1-np.hypot(X[..., 0]-C[0], X[..., 1]-C[1]))
    def br(l, C):                                    # kinks of the bump on the line l
        c = C @ E[l]; d2 = C @ C-c*c; h = [c]
        if d2 < 1: h += [c-np.sqrt(1-d2), c+np.sqrt(1-d2)]
        return h
    kink = [br(l, P)+br(l, Q) for l in range(m)]
    I = [0, 0]
    for l in range(m):
        x, w = panels([-J, 0, J]+kink[l]); X = x[:, None]*E[l]; W = w*np.abs(x)**a
        I[0] += (W*bump(X, P)).sum(); I[1] += (W*bump(X, Q)).sum()
    c = I[0]/I[1]; f = lambda X: bump(X, P)-c*bump(X, Q)
    tot = np.zeros(2); S = 0
    for l in range(m):
        lo, hi = min(kink[l]), max(kink[l]); x, w = panels([lo, 0, hi]+kink[l]) if lo < 0 < hi else panels([lo, hi]+kink[l])
        for xi, wi in zip(x, w):
            X = xi*E[l]; fx = f(X[None])[0]
            for q in range(m):
                y, v = panels([-J, 0, J, -4, 4, xi*(E[l] @ E[q])]+kink[q]); Y = y[:, None]*E[q]; D = X-Y; r = np.hypot(D[:, 0], D[:, 1]); ok = r > 1e-13
                fy = f(Y); insup = (fy != 0) | (np.abs(y) <= 0)
                # each unordered pair with both points in the support region is met twice, others once: weight 1/2 or 1
                supp = (y > min(kink[q])) & (y < max(kink[q])); fac = np.where(supp, 0.5, 1.0)
                g = np.where(ok, (fy-fx)*fac*v*np.abs(y)**a*np.where(ok, r, 1)**(-s-1), 0)
                tot += wi*abs(xi)**a*(g[:, None]*D).sum(0); S += wi*abs(xi)**a*(np.abs(g)*r).sum()
    return tot, S
if __name__ == '__main__':
    for m, s, a in [(2, 1.5, None), (3, 1.5, 0.59994044)]:
        if a is None: a = 0.371
        for J in (20, 200, 2000):
            t, S = run(a, s, m, J); print(m, s, a, J, t, 'sum of absolute values', round(S, 3))
