# Curated by Paata Ivanisvili
# Evidence for (E2) of R6 in the range that is new: m=3, s=4 (m/2+2 = 3.5 < 4 <= 4.5 = 3m/2), gamma = 5/2.
# Field: Matern in R^3 with smoothness 5/2, covariance (1+a+a^2/3)e^{-a}, a=|x|; spectral density c(1+|xi|^2)^{-4}.
# Kac-Rice for the mean number (per unit volume of x1) of ordered pairs of critical points with
#   |F(x1)| <= h1,   d <= |x1-x2| <= 2d,   |F(x2)| <= h2 d^gamma.
# (E2) predicts   mean <= C h1 h2   for all d; a union over positions would allow a factor d^{-3}.
import numpy as np, mpmath as mp, itertools
from numpy.polynomial.legendre import leggauss
mp.mp.dps = 50
rng = np.random.default_rng(1)
g = 2.5

def radial(r):
    # D = (1/r) d/dr applied 0..4 times to (1+r+r^2/3)e^{-r}
    r = mp.mpf(r); e = mp.e**(-r)
    if r == 0: return [mp.mpf(1), -mp.mpf(1)/3, mp.mpf(1)/3, mp.mpf(0), mp.mpf(0)]
    return [(1+r+r*r/3)*e, -(1+r)*e/3, e/3, -e/(3*r), e*(1+r)/(3*r**3)]

def dk(z, idx):
    # partial derivative of k at z; idx = list of coordinate indices (length <= 4)
    R = radial(mp.sqrt(sum(c*c for c in z))); n = len(idx)
    dl = lambda i, j: 1 if i == j else 0
    if n == 0: return R[0]
    if n == 1: return z[idx[0]]*R[1]
    if n == 2: i, j = idx; return dl(i, j)*R[1] + z[i]*z[j]*R[2]
    if n == 3:
        i, j, l = idx
        return (dl(i, j)*z[l]+dl(i, l)*z[j]+dl(j, l)*z[i])*R[2] + z[i]*z[j]*z[l]*R[3]
    i, j, l, q = idx
    s2 = dl(i, j)*dl(l, q)+dl(i, l)*dl(j, q)+dl(i, q)*dl(j, l)
    s3 = sum(dl(idx[a], idx[b])*z[idx[c]]*z[idx[e]] for a, b, c, e in
             [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2), (1, 2, 0, 3), (1, 3, 0, 2), (2, 3, 0, 1)])
    return s2*R[2] + s3*R[3] + z[i]*z[j]*z[l]*z[q]*R[4]

H = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
def setup(t):
    P = [(mp.mpf(0),)*3, (mp.mpf(t), mp.mpf(0), mp.mpf(0))]
    lin = [(p, a) for p in (0, 1) for a in [()]+[(i,) for i in range(3)]] + [(p, h) for p in (0, 1) for h in H]
    n = len(lin); S = mp.zeros(n)
    for a in range(n):
        for b in range(n):
            (p, al), (q, be) = lin[a], lin[b]
            z = [P[p][i]-P[q][i] for i in range(3)]
            S[a, b] = (-1)**len(be)*dk(z, list(al)+list(be))
    A = S[0:8, 0:8]; B = S[8:20, 0:8]; C = S[8:20, 8:20]
    Ai = A**-1; M = B*Ai; V = C-M*B.T
    V = np.array([[float(V[i, j]) for j in range(12)] for i in range(12)])
    w, U = np.linalg.eigh((V+V.T)/2); L = U*np.sqrt(np.maximum(w, 0))
    return Ai, mp.det(A), M, L

def dets(X):
    a, b, c, d, e, f = X
    return a*(d*f-e*e)-b*(b*f-c*e)+c*(b*e-c*d)

Z = rng.standard_normal((12, 20000))
def intensity(t, d, h1, h2):
    Ai, det, M, L = setup(t); LZ = L@Z
    nrm = float(1/mp.sqrt(det))/(2*np.pi)**4
    q11, q12, q22 = float(Ai[0, 0]), float(Ai[0, 4]), float(Ai[4, 4])
    M0 = np.array([float(M[i, 0]) for i in range(12)]); M4 = np.array([float(M[i, 4]) for i in range(12)])
    x, w = leggauss(24); tot = 0.0
    b2 = h2*d**g
    for v2, w2 in zip(b2*x, w):
        c = -q12*v2/q11; hw = 9/np.sqrt(q11)
        lo, hi = max(-h1, c-hw), min(h1, c+hw)
        if hi <= lo: continue
        for v1, w1 in zip((lo+hi)/2+(hi-lo)/2*x, w):
            q = q11*v1*v1+2*q12*v1*v2+q22*v2*v2
            X = (M0*v1+M4*v2)[:, None]+LZ
            tot += w1*(hi-lo)/2*w2*b2*np.exp(-q/2)*np.mean(np.abs(dets(X[:6])*dets(X[6:])))
    return tot*nrm

xs, ws = leggauss(4)
for h2 in (1.0, 0.1):
    for d in (0.4, 0.1, 0.025, 0.00625):
        for lab, h1 in (("d^g", d**g), ("1", 1.0)):
            v = sum(w*0.5*d*4*np.pi*(d*(1.5+0.5*x))**2*intensity(d*(1.5+0.5*x), d, h1, h2) for x, w in zip(xs, ws))
            print(f"h2={h2} d={d:8.5f} h1={lab:3s}: mean/(h1 h2) = {v/(h1*h2):.3e}   (positions: d^-3 = {d**-3:.1e})", flush=True)
