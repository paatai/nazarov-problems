"""Skeleton of random samples of the Gaussian entire function: degrees and loops.

f(z) = sum_{l<K} zeta_l z^l / sqrt(l!)  is replaced, near each point c of the integer lattice, by
the Taylor polynomial of  T_c f(h) = exp(-h conj(c) - |c|^2/2) f(c+h)  (same Gaussian law,
well scaled); f'/f (c+h) = conj(c) + (T_c f)'/(T_c f)(h).
All zeros and critical points in |z| < RW are found by Newton's method from a grid; the count is
checked with the argument principle (zeros + maxima - saddles = winding number of grad U).
Usage: python3 gef_skeleton.py  <samples> <seed>
"""
import sys
import time
from collections import Counter
import numpy as np
from skeleton_tools import split, trace

RW, RC, K, D = 9.0, 5.0, 235, 36      # window, core, number of terms, local degree


def setup():
    C = int(np.ceil(RW)) + 2
    gx = np.arange(-C, C + 1)
    lg = np.concatenate([[0], np.cumsum(np.log(np.arange(1, K)))]) / 2     # log sqrt(l!)
    m = 128
    r = 2.0
    h = r * np.exp(2j * np.pi * np.arange(m) / m)
    k = np.arange(D)
    lgk = lg[:D]
    scale = np.exp(-k * np.log(r))                    # coefficient of h^k itself
    M = np.zeros((len(gx), len(gx), D, K), complex)
    l = np.arange(K)
    for i, a in enumerate(gx):
        for j, b in enumerate(gx):
            c = a + 1j * b
            z = c + h
            with np.errstate(divide='ignore'):
                lz = np.log(z.astype(complex) + 1e-300)
            E = np.exp((-h * np.conj(c) - abs(c) ** 2 / 2)[:, None] + l[None, :] * lz[:, None] - lg[None, :])
            F = np.fft.fft(E, axis=0)[:D] / m
            M[i, j] = F * scale[:, None]
    return M, C


class Sample:
    def __init__(self, M, C, zeta):
        self.C = C
        self.B = M @ zeta                              # local coefficients, shape (.,.,D)
        self.B1 = self.B[..., 1:] * np.arange(1, D)
        self.B2 = self.B1[..., 1:] * np.arange(1, D - 1)

    def _loc(self, z):
        a = np.clip(np.rint(z.real), -self.C, self.C).astype(int)
        b = np.clip(np.rint(z.imag), -self.C, self.C).astype(int)
        c = a + 1j * b
        return a + self.C, b + self.C, c, z - c

    @staticmethod
    def _horner(A, h):
        r = A[..., -1].copy()
        for j in range(A.shape[-1] - 2, -1, -1):
            r = r * h + A[..., j]
        return r

    def L(self, z):
        i, j, c, h = self._loc(z)
        with np.errstate(all='ignore'):
            return np.conj(c) + self._horner(self.B1[i, j], h) / self._horner(self.B[i, j], h)

    def step0(self, z):
        """Newton step -T/T' for the zeros of T = T_c f (no division by f)"""
        i, j, c, h = self._loc(z)
        with np.errstate(all='ignore'):
            return -self._horner(self.B[i, j], h) / self._horner(self.B1[i, j], h)

    def dL(self, z):
        i, j, c, h = self._loc(z)
        with np.errstate(all='ignore'):
            f = self._horner(self.B[i, j], h)
            q = self._horner(self.B1[i, j], h) / f
            return self._horner(self.B2[i, j], h) / f - q * q


def uniq(z, tol=1e-5):
    if len(z) == 0:
        return z
    o = np.lexsort((np.round(z.imag, 4), np.round(z.real, 4)))
    z = z[o]
    keep = []
    for w in z:
        if all(abs(w - v) > tol for v in keep[-12:]):
            keep.append(w)
    z = np.array(keep)
    d = abs(z[:, None] - z[None, :]) + np.eye(len(z))
    bad = {j for i, j in zip(*np.nonzero(d < tol)) if j > i}
    return np.array([w for i, w in enumerate(z) if i not in bad])


def newton(fun, z, it, tol):
    z = z.copy()
    for _ in range(it):
        d = fun(z)
        d[~np.isfinite(d)] = 0
        z += d * np.minimum(1, .15 / np.maximum(abs(d), 1e-300))
        z = np.where(abs(z) > RW + 1.4, z / abs(z) * (RW + 1.4), z)
    d = fun(z)
    return z[np.isfinite(d) & (abs(d) < tol)]


def run(M, C, rng, stats, verbose=False):
    zeta = (rng.normal(size=K) + 1j * rng.normal(size=K)) / np.sqrt(2)
    S = Sample(M, C, zeta)
    g = np.arange(-RW - 1, RW + 1.001, .16)
    X, Y = np.meshgrid(g, g)
    z = (X + 1j * Y).ravel() + rng.random() * .05
    z = z[abs(z) < RW + 1]
    ze = uniq(newton(S.step0, z, 40, 1e-9))

    def step(w):
        F = S.L(w) - np.conj(w)
        A = S.dL(w)
        return (-np.conj(A) * F - np.conj(F)) / (abs(A) ** 2 - 1)
    cr = uniq(newton(step, z, 40, 1e-8))
    mx, sd, e = split(S.dL, cr)
    # completeness check on |z| = RW
    th = np.linspace(0, 2 * np.pi, 60001)
    b = RW * np.exp(1j * th)
    G = np.conj(S.L(b)) - b
    dphi = np.angle(G[1:] / G[:-1])
    wind = int(round(dphi.sum() / (2 * np.pi)))
    fw = S.L(b[:-1]) * 1j * b[:-1]
    nz = int(round((fw.sum() * (th[1] - th[0]) / (2j * np.pi)).real))
    cnt = lambda w: int((abs(w) < RW).sum())
    stats['samples'] += 1
    if cnt(ze) != nz or cnt(ze) + cnt(mx) - cnt(sd) != wind or abs(dphi).max() > 2:
        stats['skipped (count check failed)'] += 1
        return
    inw = abs(sd) < RW
    sd, e = sd[inw], e[inw]
    n = len(sd)
    asc, _ = trace(S.L, np.concatenate([sd + 2e-3 * 1j * e, sd - 2e-3 * 1j * e]), -1, maxima=mx, h=.02, nmax=1500, rm=.01, rout=RW + .9)
    des, _ = trace(S.L, np.concatenate([sd + 2e-3 * e, sd - 2e-3 * e]), +1, zeros=ze, h=.02, nmax=1500, rz=.01, rout=RW + .9)
    core = np.nonzero(abs(mx) < RC)[0]
    deg = Counter(asc[asc >= 0].tolist())
    for k in core:
        stats['deg', deg.get(k, 0)] += 1
        if deg.get(k, 0) <= 1:
            print("LOW DEGREE", deg.get(k, 0), "at", mx[k], "sample", stats['samples'])
    cs = abs(sd) < RC
    stats['saddles in core'] += int(cs.sum())
    stats['maxima in core'] += len(core)
    stats['zeros in core'] += int((abs(ze) < RC).sum())
    stats['unfinished ascents (core saddles)'] += int((asc[:n][cs] == -1).sum() + (asc[n:][cs] == -1).sum())
    stats['unfinished descents (core saddles)'] += int((des[:n][cs] == -1).sum() + (des[n:][cs] == -1).sum())
    a1, a2 = asc[:n], asc[n:]
    for w, k in ((sd, a1), (sd, a2)):
        ok = cs & (k >= 0)
        if ok.any():
            stats['max edge half-length'] = max(stats['max edge half-length'], abs(w[ok] - mx[k[ok]]).max())
    lp = np.nonzero(cs & (des[:n] >= 0) & (des[:n] == des[n:]))[0]
    for i in lp:
        # zeros enclosed: follow both descending separatrices again and store the path
        p = np.array([sd[i] + 2e-3 * e[i], sd[i] - 2e-3 * e[i]])
        P1, P2 = [sd[i]], [sd[i]]
        for _ in range(3000):
            P1.append(p[0]); P2.append(p[1])
            t, p = trace(S.L, p, +1, zeros=ze, h=.02, nmax=2, rz=.01)
            if (t >= 0).all():
                break
        q = ze[des[i]]
        loop = np.array(P1 + [q] + P2[::-1])
        w = [int(round(np.diff(np.unwrap(np.angle(loop - v))).sum() / (2 * np.pi))) for v in ze if abs(v - q) > 1e-6]
        enc = int(np.sum(np.abs(w)))
        stats['loop, zeros enclosed', enc] += 1
        print("LOOP saddle at", np.round(sd[i], 3), "encloses", enc, "zeros; sample", stats['samples'])


if __name__ == "__main__":
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    t0 = time.time()
    M, C = setup()
    print("setup %.1fs" % (time.time() - t0), flush=True)
    rng = np.random.default_rng(seed)
    stats = Counter()
    for t in range(ns):
        run(M, C, rng, stats)
        if t in (0, 4, 19) or (t + 1) % 50 == 0:
            print("%d samples, %.0fs:" % (t + 1, time.time() - t0),
                  {str(k): (round(v, 3) if isinstance(v, float) else v) for k, v in sorted(stats.items(), key=lambda kv: str(kv[0]))}, flush=True)
