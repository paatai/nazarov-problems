# Curated by Paata Ivanisvili
# Three pairs (S,T) in which one set is not symmetric and for which no better partner was found, neither for S nor for T.
# Numerical, no proof. See ../../AUDIT.md, part P, second note on the symmetry conjecture (5.1).
#
# lambda_0(S,T) is the largest eigenvalue on L^2(S) of the kernel int_T exp(2 pi i(x-y)w) dw; eps = 1-lambda_0.
# The kernel is used in closed form, so there are Gauss nodes in S only.
# usage: python3 unsymmetric_pairs.py [number of starts per set, default 60] [seed, default 1]
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss

# product n = |S||T|, S with |S| = 1, T/n with |T/n| = 1
PAIRS = [
    (2.7398,
     [(0, .2276159), (.4255368, .6309167), (.7096209, .8410879), (1.0818337, 1.3266240), (1.5217269, 1.7124736)],
     [(0, .2591187), (.6849064, .9257877), (1.0011653, 1.2420465), (1.6678342, 1.9269529)]),
    (2.3718,
     [(0, .0758535), (.3429539, .4485328), (.5628677, .6669181), (.7209554, .7726432), (.9107830, 1.0370658),
      (1.1476613, 1.2423355), (1.2870924, 1.3702702), (1.4895685, 1.6134788), (1.7477017, 1.8059207),
      (1.8663415, 1.9506864), (2.0831741, 2.1753944)],
     [(0, .2572597), (1.4196070, 1.6623473), (2.2168445, 2.4595848), (3.6219320, 3.8791917)]),
    (3.,
     [(0, .1559203), (.2154340, .4006747), (.4598440, .6186831), (2.0145431, 2.1733822), (2.2325516, 2.4177922),
      (2.4773060, 2.6332263)],
     [(0, .0713780), (.1335665, .2517008), (.2908606, .4191499), (.4558572, .5800041), (.6299534, .7243152),
      (1.4624373, 1.5702525), (1.6148235, 1.7406040), (1.7784828, 1.9034100), (1.9497781, 2.0549449)]),
]


def size(A):
    return sum(b-a for a, b in A)


def centred(A):
    c = (A[0][0]+A[-1][1])/2
    return [(a-c, b-c) for a, b in A]


def defect(A):
    """largest distance between the ends of A and of its mirror image, divided by |A|"""
    e = np.array(centred(A)).ravel()
    return np.abs(e+e[::-1]).max()/size(A)


def kernel(d, B):
    return sum((b-a)*np.sinc(d*(b-a))*np.exp(1j*np.pi*(a+b)*d) for a, b in B)


class Fixed:
    """A is fixed, the partner B is sought in the window (-span/2, span/2)"""

    def __init__(self, A, span, grid=6001):
        X, W = [], []
        for a, b in A:
            x, w = leggauss(int(1.7*span*(b-a))+14)
            X.append((a+b)/2+(b-a)/2*x)
            W.append((b-a)/2*w)
        self.x, self.w = np.concatenate(X), np.concatenate(W)
        self.d, self.r = self.x[:, None]-self.x[None, :], np.sqrt(self.w)
        self.o = np.linspace(-span/2, span/2, grid)
        self.E = np.exp(-2j*np.pi*self.o[:, None]*self.x[None, :])

    def top(self, B):
        """eps(A,B) and the weighted values of the top function on A"""
        lam, V = np.linalg.eigh(self.r[:, None]*kernel(self.d, B)*self.r[None, :])
        return 1-lam[-1], V[:, -1]*self.r

    def density(self, c, y=None):
        """|Fourier transform of 1_A f|^2, on the grid or at the points y"""
        E = self.E if y is None else np.exp(-2j*np.pi*np.asarray(y)[:, None]*self.x[None, :])
        return np.abs(E@c)**2

    def superlevel(self, g, m):
        """the superlevel set of g with measure m (g piecewise linear on the grid)"""
        h, lo, hi = self.o[1]-self.o[0], 0., g.max()
        for _ in range(50):
            mu = (lo+hi)/2
            p, q = g[:-1]-mu, g[1:]-mu
            t = ((p > 0) & (q > 0)).astype(float)
            c = (p > 0) != (q > 0)
            t[c] = np.maximum(p[c], q[c])/np.abs(p[c]-q[c])
            lo, hi = (mu, hi) if h*t.sum() > m else (lo, mu)
        p = g-mu
        i = np.nonzero((p[:-1] > 0) != (p[1:] > 0))[0]
        z = list(self.o[i]+h*p[i]/(p[i]-p[i+1]))
        z = ([self.o[0]] if p[0] > 0 else [])+z+([self.o[-1]] if p[-1] > 0 else [])
        return list(zip(z[::2], z[1::2]))

    def climb(self, B, m):
        """B <- superlevel set of the density; every step raises lambda_0"""
        old = 2.
        for it in range(600):
            e, c = self.top(B)
            if it > 8 and abs(e-old) < 1e-11*e:
                break
            old, B = e, self.superlevel(self.density(c), m)
        return e, B


def start(k, F, B, m, rng):
    """k = 0: an interval; then in turn a random union, the level set of a random function on A, B with moved ends"""
    if k == 0:
        return [(-m/2, m/2)]
    if k % 3 == 1:
        K = int(rng.integers(1, 9))
        L = rng.dirichlet(np.ones(K)*rng.choice([1., 3., 20.]))*m
        g = rng.exponential(m*np.exp(rng.uniform(np.log(.03), np.log(.6))), K)
        a = np.concatenate([[0], np.cumsum(L+g)[:-1]])
        return centred(list(zip(a, a+L)))
    if k % 3 == 2:
        f = rng.normal(size=len(F.x))+1j*rng.normal(size=len(F.x))
        f = np.exp(-.5*(F.d/(.15*rng.uniform(.3, 3)))**2)@(f*F.w)
        return F.superlevel(F.density(f*F.w), m)
    v = np.sort(np.array(B).ravel()+.3*m*np.exp(rng.uniform(np.log(.02), np.log(.5)))*rng.normal(size=2*len(B)))
    C = list(zip(v[::2], v[1::2]))
    return [(a*m/size(C), b*m/size(C)) for a, b in C]


def study(A, B, name, starts, rng):
    B, m = centred(B), size(B)
    F = Fixed(A, max(3.2*(B[-1][1]-B[0][0]), 5*m))
    own, c = F.top(B)
    v = F.density(c, np.array(B).ravel())
    g, inside = F.density(c), np.zeros(len(F.o), bool)
    for a, b in B:
        inside |= (F.o > a) & (F.o < b)
    wrong = np.count_nonzero((g > v.mean()) != inside)
    print("  %s is a superlevel set: values at its ends agree up to %.0e, %d of %d grid points on the wrong side"
          % (name, np.ptp(v)/v.mean(), wrong, len(g)))
    res = sorted((F.climb(start(k, F, B, m, rng), m) for k in range(starts)), key=lambda t: t[0])
    ends = sum(abs(e/own-1) < 1e-6 for e, _ in res)
    sym = [e for e, C in res if defect(C) < 1e-4]
    print("  best partner %s: smallest eps found / eps of the pair - 1 = %.0e; %d of %d starts end at the pair;"
          " smallest eps with a symmetric %s: %s"
          % (name, res[0][0]/own-1, ends, starts, name, "%.6f" % sym[0] if sym else "not found"), flush=True)


if __name__ == "__main__":
    starts = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    for n, S, T in PAIRS:
        T = [(n*a, n*b) for a, b in T]
        e = Fixed(S, 3*(T[-1][1]-T[0][0])).top(centred(T))[0]
        e0 = Fixed([(-.5, .5)], 3*n).top([(-n/2, n/2)])[0]
        print("n = %.4f: S has %d intervals, T has %d; symmetry defects %.4f and %.4f; eps = %.7f (two intervals: %.5f)"
              % (n, len(S), len(T), defect(S), defect(T), e, e0))
        study(S, T, "T", starts, rng)
        study(T, S, "S", starts, rng)
