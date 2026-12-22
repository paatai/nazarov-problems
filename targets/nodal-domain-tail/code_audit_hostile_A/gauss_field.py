# Theorem A on genuine additive Gaussian fields F = g1(x1)+g2(x2): exact projections of the component of the origin
# (interval exploration on a fine grid), many random origins per realization.  Normalization E g^2=1, E g'^2=4 pi^2.
import sys
import numpy as np
from math import log, pi

rng = np.random.default_rng(17)
n, dx = 2**21, 0.08
L = n * dx
xi = np.fft.rfftfreq(n, dx)


def spec(kind):
    if kind == "positive":      # K(t)=exp(-2 pi^2 t^2): lambda_2 = 4 pi^2
        s = np.exp(-(xi**2) / 2)
    else:                       # K(t)=cos(a t) exp(-b t^2), a^2+2b=4 pi^2, a=2 sqrt(b) *1.5 : strongly sign changing
        b = 4 * pi**2 / (2 + 9); a = 3 * np.sqrt(b)
        s = np.exp(-(pi**2) * (xi - a / (2 * pi)) ** 2 / b) + np.exp(-(pi**2) * (xi + a / (2 * pi)) ** 2 / b)
    s[0] = 0
    w = s.copy(); w[1:-1] *= 2
    return np.sqrt(s / w.sum())


def gp(sq):
    """stationary Gaussian process on the circle with spectral weights sq^2 (variance 1)"""
    z = (rng.standard_normal(n // 2 + 1) + 1j * rng.standard_normal(n // 2 + 1)) / np.sqrt(2)
    return np.fft.irfft(z * sq, n) * n


def ext(g, i, step, thr, M):
    """from index i move by step until g<=thr; return (stop index, max over the visited part)"""
    c = 64
    j = i
    while True:
        k = j + step * c
        seg = g[j:k] if step > 0 else g[k + 1:j + 1][::-1]
        if len(seg) == 0:
            return None, M
        low = seg <= thr
        if low.any():
            m = int(low.argmax())
            return j + step * m, max(M, seg[: m + 1].max())
        M = max(M, seg.max()); j = k; c = min(2 * c, 1 << 16)
        if j <= (1 << 16) or j >= n - (1 << 16):
            return None, M


def size(g1, g2, i, j, Rmax):
    M1, M2 = g1[i], g2[j]
    if M1 + M2 <= 0:
        M1, M2, g1, g2 = -M1, -M2, -g1, -g2
    a = [i, i]; b = [j, j]
    while True:
        ch = False
        for d, st in ((0, -1), (1, 1)):
            e, M1n = ext(g1, a[d], st, -M2, M1)
            if e is None: return np.inf
            ch |= e != a[d]; a[d] = e; M1 = M1n
        for d, st in ((0, -1), (1, 1)):
            e, M2n = ext(g2, b[d], st, -M1, M2)
            if e is None: return np.inf
            ch |= e != b[d]; b[d] = e; M2 = M2n
        s = max(a[1] - a[0], b[1] - b[0]) * dx
        if not ch or s > Rmax:
            return s


eta = 0.157764320676
for kind in ["positive", "sign-changing"]:
    sq = spec(kind)
    out = []
    for rep in range(int(sys.argv[1]) if len(sys.argv) > 1 else 40):
        g1, g2 = gp(sq), gp(sq)
        if rep == 0:
            print("%s: var %.3f, var' %.3f (39.48)" % (kind, g1.var(), np.var(np.diff(g1) / dx)))
        o = rng.integers(n // 4, 3 * n // 4, size=(150, 2))
        out.append([size(g1, g2, i, j, 3e4) for i, j in o])
    X = np.array(out)
    prev = None
    for R in [1, 3, 10, 30, 100, 300, 1000, 3000, 10000]:
        pr = (X >= R).mean(axis=1); p = pr.mean(); se = pr.std() / np.sqrt(len(pr))
        sl = "" if prev is None else " slope %.3f" % (-log(p / prev[1]) / log(R / prev[0]))
        print("   R=%6d  P=%.4f +- %.4f %s" % (R, p, se, sl)); prev = (R, p)
    sys.stdout.flush()
print("eta = %.4f" % eta)
