"""Direct computation of C_nu(r) = (mu x mu' x mu x mu'){|x+y-x'-y'| <= r} for Theorems 1 and 3.

Every cylinder of size <= h is replaced by its left end point, so |x+y-x'-y'| is known up to +-2*err;
the two printed values are lower/upper bounds for C_nu(r) (up to double rounding).
They are compared with the lower bounds proved in the report:
  Thm 1: C_nu(2*3^-n)  >= (6 (p/2)^2)^n, p = 19/40
  Thm 3: C_nu(2*24^-n) >= Z_n 24^(-n D), n even, D = 2 sigma + log2/log24
"""
import sys
import numpy as np
from math import log
from scipy.optimize import brentq
from scipy.signal import fftconvolve

def cylinders(maps, wts, h):
    """left end points (f_u(0)) and masses of the cylinders u with lam_u <= h < lam_{u^-}; all attractors lie in [0,1]"""
    X, W, L = np.array([0.0]), np.array([1.0]), np.array([1.0])
    ox, ow = [], []
    while len(X):
        nx, nw, nl = [], [], []
        for (lam, t), p in zip(maps, wts):
            nx.append(X+L*t); nw.append(W*p); nl.append(L*lam)
        X, W, L = map(np.concatenate, (nx, nw, nl))
        done = L <= h*(1+1e-12)
        ox.append(X[done]); ow.append(W[done])
        X, W, L = X[~done], W[~done], L[~done]
    return np.concatenate(ox), np.concatenate(ow)

def corr_sorted(z, w, r):
    """sum of w_i w_j over |z_i-z_j| <= r, z sorted"""
    cs = np.concatenate([[0.0], np.cumsum(w)])
    hi = np.searchsorted(z, z+r, side='right'); lo = np.searchsorted(z, z-r, side='left')
    return float(np.dot(w, cs[hi]-cs[lo]))

print("=== Theorem 1 (grid + FFT) ===")
p = 19/40
N = int(sys.argv[1]) if len(sys.argv) > 1 else 11
h = 3.0**(-N)
A = cylinders([(1/3, 0), (1/3, 2/3), (1/4, 3/8)], [p, p, 1/20], h)
B = cylinders([(1/3, 0), (1/3, 2/3)], [.5, .5], h)
M = 3**N+2
a = np.bincount(np.floor(A[0]/h+1e-9).astype(np.int64), weights=A[1], minlength=M)
b = np.bincount(np.floor(B[0]/h+1e-9).astype(np.int64), weights=B[1], minlength=M)
print("cylinders:", len(A[0]), len(B[0]), " total masses:", a.sum(), b.sum())
nu = np.maximum(fftconvolve(a, b), 0)
cs = np.concatenate([[0.0], np.cumsum(nu)])
def C_grid(R):
    k = np.arange(len(nu)); R = int(R)
    return float(np.dot(nu, cs[np.minimum(k+R+1, len(nu))]-cs[np.maximum(k-R, 0)]))
prev = None
for n in range(1, N-2):
    r = 2*3.0**(-n)
    lo, up = C_grid(round(r/h)-4), C_grid(round(r/h)+4)
    bd = (6*(p/2)**2)**n
    mid = (lo*up)**.5
    s = "" if prev is None else " local exponent %.4f" % (log(prev/mid)/log(3))
    print("n=%2d  C_nu in [%.5e, %.5e]  proved lower bound %.5e  ok=%s%s" % (n, lo, up, bd, lo >= bd, s))
    prev = mid
print("bound for D_+ from the proof: %.6f (the identity would give 1)" % (log(3200/1083)/log(3)))

print("\n=== Theorem 3 (sorted sums) ===")
sg = brentq(lambda s: 16**-s+36**-s-1, .1, .5)
D = 2*sg+log(2)/log(24)
def Z(n):
    st = {0: 1.0}
    for i in range(n):
        new = {}
        for hh, w in st.items():
            if hh == 0: w *= 1.5
            for d in (-1, 1): new[hh+d] = new.get(hh+d, 0)+w/2
        st = new
    return st.get(0, 0.0)
m1 = [(1/16, 0), (1/16, .5), (1/36, .25), (1/36, .75)]
w1 = [16**-sg/2]*2+[36**-sg/2]*2
prev = None
for n in range(2, (int(sys.argv[2]) if len(sys.argv) > 2 else 6)+1, 2):
    h = 24.0**(-n)/(16 if n < 8 else 6)
    A = cylinders(m1, w1, h); B = cylinders([(1/24, 0), (1/24, .5)], [.5, .5], h)
    z = (A[0][:, None]+B[0][None, :]).ravel(); w = (A[1][:, None]*B[1][None, :]).ravel()
    o = np.argsort(z, kind='stable'); z, w = z[o], w[o]
    r = 2*24.0**(-n)
    lo, up = corr_sorted(z, w, r-2*h), corr_sorted(z, w, r+2*h)
    bd = Z(n)*24.0**(-n*D)
    mid = (lo*up)**.5
    s = "" if prev is None else " exponent over two steps %.4f" % (log(prev/mid)/(2*log(24)))
    print("n=%d  sums=%d mass=%.6f C_nu in [%.5e, %.5e]  proved lower bound %.5e ok=%s  C_nu/24^(-nD) >= %.3f, Z_n=%.3f%s" % (n, len(z), w.sum(), lo, up, bd, lo >= bd, lo*24.0**(n*D), Z(n), s))
    prev = mid
print("D(mu)+D(mu') = %.6f, bound for D_+ from the proof: %.6f" % (D, D-log(9/8)/(2*log(24))))
