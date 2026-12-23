# Direct simulation of F with covariance (b-|x|^2) exp(-|x|^2/2) (spectral density ~ (b-2+|w|^2) exp(-|w|^2/2)), b>2, and Bargmann-Fock.
# Triangular-lattice connectivity (self-dual).  Crossings, circuits (box of side s inside a box of side 8s), joint crossings, tail of diam(G_0).
import sys
import numpy as np
from scipy.ndimage import label, find_objects

rng = np.random.default_rng(4)
N, dx = 1024, 0.36
w = 2 * np.pi * np.fft.fftfreq(N, dx)
W2 = w[:, None] ** 2 + w[None, :] ** 2
T = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]])


def cross(M, ax=0):
    """does M (bool) contain a path between the two sides orthogonal to axis ax"""
    lab, _ = label(M, T)
    a, b = (lab[0], lab[-1]) if ax == 0 else (lab[:, 0], lab[:, -1])
    return np.intersect1d(a[a > 0], b[b > 0]).size > 0


def circuit(M, n):
    """M: 8n x 8n window; circuit of M around the central n-box <=> no crossing of the annulus by the complement"""
    D = ~M
    o = 7 * n // 2
    D[o:o + n, o:o + n] = True
    lab, _ = label(D, T)
    outer = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return lab[o, o] not in outer


ns = int(sys.argv[1]) if len(sys.argv) > 1 else 60
B = [None if v == 'BF' else float(v) for v in sys.argv[2:]] or [2.05, 2.5, 4.0, None]   # None: Bargmann-Fock
for b in B:
    S = np.exp(-W2 / 2) if b is None else (b - 2 + W2) * np.exp(-W2 / 2)
    S = np.sqrt(S / S.sum())
    k = np.real(np.fft.ifft2(S**2)) * N * N
    sizes = [12, 24, 48, 96]
    res = {s: [] for s in sizes}
    tail = []
    for it in range(ns):
        F = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * S)) * N
        P = F > 0
        for s in sizes:
            r = []
            u = [circuit(P[i:i + 8 * s, j:j + 8 * s], s) for i in range(0, N - 8 * s + 1, 8 * s) for j in range(0, N - 8 * s + 1, 8 * s)]
            for i in range(0, N - 4 * s + 1, 4 * s):
                for j in range(0, N - 4 * s + 1, 4 * s):
                    A = P[i:i + 4 * s, j:j + 4 * s]
                    c1, c2 = cross(A[:s, :s]), cross(A[s:2 * s, :s])
                    r.append((c1, cross(A[:2 * s, :s]), np.mean(u), c1 and c2, c2))
            res[s].append(np.mean(r, axis=0))
        lab, m = label(P, T)
        ob = find_objects(lab)
        d = np.array([0] + [max(o[0].stop - o[0].start, o[1].stop - o[1].start) for o in ob])
        c = lab[3 * N // 8:5 * N // 8, 3 * N // 8:5 * N // 8]          # origins in the central part of the window only
        tail.append([(d[c] >= R).sum() / (c > 0).sum() for R in (16, 32, 64, 128, 256)])
    print("b=%s: var %.3f, min of covariance %.3f" % (b, k[0, 0], k.min()))
    for s in sizes:
        x = np.array(res[s]); m = x.mean(axis=0); e = x.std(axis=0) / np.sqrt(ns)
        print("   s=%5.1f: f_s(1)=%.3f(%.3f)  f_s(2)=%.3f(%.3f)  P(circuit)=%.4f(%.4f)  P(two adjacent)-product=%+.4f" % (s * dx, m[0], e[0], m[1], e[1], m[2], e[2], m[3] - m[0] * m[4]))
    t = np.mean(tail, axis=0)
    print("   P(extent of G_0 >= R), R=%s: %s, local exponents %s" % ([round(R * dx, 1) for R in (16, 32, 64, 128, 256)], t.round(3), (-np.diff(np.log(t)) / np.log(2)).round(3)))
    sys.stdout.flush()
