"""Corollary D, direct test: ratios 1/4,1/16 and 1/8,1/8, weights 1/2; lambda_* = 45/56 against a generic lambda.
Exponents of C_nu(r) for r = 3*2^-k over 6 levels (period of the common lattice); evidence only."""
import math
import numpy as np
def cyl(maps, wts, h):
    X, W, L = np.array([0.0]), np.array([1.0]), np.array([1.0]); ox, ow = [], []
    while len(X):
        a, b, c = [], [], []
        for (l, s), p in zip(maps, wts): a.append(X+L*s); b.append(W*p); c.append(L*l)
        X, W, L = map(np.concatenate, (a, b, c)); d = L <= h*(1+1e-12)
        ox.append(X[d]); ow.append(W[d]); X, W, L = X[~d], W[~d], L[~d]
    return np.concatenate(ox), np.concatenate(ow)
def C2(z, w, r):
    cs = np.concatenate([[0.0], np.cumsum(w)])
    return float(np.dot(w, cs[np.searchsorted(z, z+r, side='right')]-cs[np.searchsorted(z, z-r, side='left')]))
h = 2.0**-33
A = cyl([(1/4, 0.0), (1/16, 15/16)], [.5, .5], h); B = cyl([(1/8, 0.0), (1/8, 7/8)], [.5, .5], h)
print("points:", len(A[0])*len(B[0]), "; sum of the dimensions 0.65482, proved bound at lambda_*: 0.62001")
for name, lam in (("lambda_* = 45/56", 45/56), ("lambda_*/4 (= lambda_* lambda_w)", 45/224), ("generic 0.7130417", 0.7130417), ("generic -0.9371", -0.9371)):
    z = (A[0][:, None]+lam*B[0][None, :]).ravel(); w = (A[1][:, None]*B[1][None, :]).ravel()
    o = np.argsort(z, kind='stable'); z, w = z[o], w[o]
    v = [C2(z, w, 3*2.0**-k) for k in (5, 11, 17, 23, 29)]
    print("  %-34s exponents over 6 levels: %s" % (name, [round(math.log(a/b)/(6*math.log(2)), 4) for a, b in zip(v, v[1:])]))
