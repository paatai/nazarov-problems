"""Independent floating-point exploration (evidence only) of a candidate theta in a real GEF sample.
g(z) = sum_{k<K} xi_k z^k / sqrt(k!), xi = default_rng(seed).standard_normal(260)[:K] (the sampler of
real_theta_search.py; the pipeline used more coefficients, whose contribution in the box is far below 1e-30).
Finds zeros and critical points of U = log|g| - |z|^2/2 in a box, classifies them by |w|, traces all four separatrices
of every saddle in the box with an adaptive Dormand-Prince integrator in arclength, and prints the face structure.
usage: theta_explore.py SEED XMIN XMAX YMAX [K=120]"""
import os
import sys
import math
import tempfile

os.environ["NUMBA_CACHE_DIR"] = os.path.join(tempfile.gettempdir(), "numba_cache_codeB")
import numpy as np
import numba as nb

seed = int(sys.argv[1])
XMIN, XMAX, YMAX = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
K = int(sys.argv[5]) if len(sys.argv) > 5 else 120
rng = np.random.default_rng(seed)
xi = rng.standard_normal(260)[:K]
C = np.array([xi[k] * math.exp(-0.5 * math.lgamma(k + 1)) for k in range(K)]).astype(np.complex128)


@nb.njit(cache=True)
def ev(c, z):
    f = 0j; f1 = 0j; f2 = 0j
    for k in range(c.shape[0] - 1, -1, -1):
        f2 = f2 * z + 2 * f1
        f1 = f1 * z + f
        f = f * z + c[k]
    return f, f1, f2


@nb.njit(cache=True)
def grad(c, z):
    f, f1, f2 = ev(c, z)
    return (f1 / f).conjugate() - z


@nb.njit(cache=True)
def wfun(c, z):
    f, f1, f2 = ev(c, z)
    L = f1 / f
    return f2 / f - L * L


@nb.njit(cache=True)
def newton_crit(c, z):
    for it in range(80):
        f, f1, f2 = ev(c, z)
        L = f1 / f
        w = f2 / f - L * L
        G = L - z.conjugate()
        a11 = (w - 1).real; a12 = -(w + 1).imag; a21 = (w - 1).imag; a22 = (w + 1).real
        det = a11 * a22 - a12 * a21
        if abs(det) < 1e-14:
            return complex(np.nan, np.nan)
        dx = (-G.real * a22 + a12 * G.imag) / det
        dy = (-a11 * G.imag + a21 * G.real) / det
        z = z + complex(dx, dy)
        if abs(complex(dx, dy)) < 1e-14:
            return z
    return complex(np.nan, np.nan)


@nb.njit(cache=True)
def newton_zero(c, z):
    for it in range(80):
        f, f1, f2 = ev(c, z)
        st = f / f1
        z = z - st
        if abs(st) < 1e-15:
            return z
    return complex(np.nan, np.nan)


@nb.njit(cache=True)
def rhs(c, z, sgn):
    v = sgn * grad(c, z)
    return v / abs(v)


@nb.njit(cache=True)
def trace(c, z0, sgn, targets, rcap, xmin, xmax, ymax, smax, tol, path):
    """Dormand-Prince in arclength; stop when within rcap[j] of targets[j]. Returns (j, length, npath)."""
    z = z0; s = 0.0; h = 1e-4
    npth = 0
    path[0] = z; npth = 1
    nstep = 0
    while s < smax and nstep < 400000:
        nstep += 1
        k1 = rhs(c, z, sgn)
        k2 = rhs(c, z + h * (1 / 5) * k1, sgn)
        k3 = rhs(c, z + h * (3 / 40 * k1 + 9 / 40 * k2), sgn)
        k4 = rhs(c, z + h * (44 / 45 * k1 - 56 / 15 * k2 + 32 / 9 * k3), sgn)
        k5 = rhs(c, z + h * (19372 / 6561 * k1 - 25360 / 2187 * k2 + 64448 / 6561 * k3 - 212 / 729 * k4), sgn)
        k6 = rhs(c, z + h * (9017 / 3168 * k1 - 355 / 33 * k2 + 46732 / 5247 * k3 + 49 / 176 * k4
                             - 5103 / 18656 * k5), sgn)
        zn = z + h * (35 / 384 * k1 + 500 / 1113 * k3 + 125 / 192 * k4 - 2187 / 6784 * k5 + 11 / 84 * k6)
        k7 = rhs(c, zn, sgn)
        zs = z + h * (5179 / 57600 * k1 + 7571 / 16695 * k3 + 393 / 640 * k4 - 92097 / 339200 * k5
                      + 187 / 2100 * k6 + 1 / 40 * k7)
        err = abs(zn - zs)
        if err < tol or h < 1e-10:
            z = zn; s += h
            if npth < path.shape[0]:
                path[npth] = z; npth += 1
            for j in range(targets.shape[0]):
                if abs(z - targets[j]) < rcap[j]:
                    return j, s, npth
            if z.real < xmin - 3 or z.real > xmax + 3 or abs(z.imag) > ymax + 3:
                return -2, s, npth
            if s > 1e-3 and abs(grad(c, z)) < 1e-9:
                return -3, s, npth
        h = min(0.02, 0.9 * h * (tol / max(err, 1e-300)) ** 0.2)
    return -1, s, npth


def dedupe(pts, tol=1e-8):
    out = []
    for p in pts:
        if np.isnan(p) or not (XMIN - 0.6 <= p.real <= XMAX + 0.6 and abs(p.imag) <= YMAX + 0.6):
            continue
        if all(abs(p - q) > tol for q in out):
            out.append(p)
    return out


def main():
    xs = np.linspace(XMIN - 0.5, XMAX + 0.5, 140)
    ys = np.linspace(-YMAX - 0.5, YMAX + 0.5, 110)
    crit = dedupe([newton_crit(C, complex(x, y)) for x in xs for y in ys])
    zeros = dedupe([newton_zero(C, complex(x, y)) for x in xs for y in ys])
    W = [wfun(C, p) for p in crit]
    maxima = [p for p, w in zip(crit, W) if abs(w) < 1]
    saddles = [(p, w) for p, w in zip(crit, W) if abs(w) > 1]
    print("seed %d, K=%d, box [%g,%g]x[-%g,%g]" % (seed, K, XMIN, XMAX, YMAX, YMAX))
    print("zeros:", len(zeros), " maxima:", len(maxima), " saddles:", len(saddles))
    allp = zeros + maxima + [p for p, _ in saddles]

    def nn(p):
        return min(abs(p - q) for q in allp if q != p)

    sadpts = [p for p, _ in saddles]
    path = np.zeros(200000, np.complex128)
    res = []
    for i, (s, w) in enumerate(saddles):
        if not (XMIN <= s.real <= XMAX and abs(s.imag) <= YMAX):
            continue
        phi = math.atan2(w.imag, w.real)
        eu = complex(math.cos(-phi / 2), math.sin(-phi / 2))
        ed = 1j * eu
        eps = 1e-5
        out = []
        for d, sgn in ((ed, -1.0), (-ed, -1.0), (eu, 1.0), (-eu, 1.0)):
            tg = zeros if sgn < 0 else maxima
            rc = [min(0.01, 0.3 * nn(p)) for p in tg]
            others = [q for q in sadpts if q != s]
            rco = [min(0.002, 0.2 * nn(q)) for q in others]
            j, L, npth = trace(C, s + eps * d, sgn, np.array(tg + others, np.complex128),
                               np.array(rc + rco), XMIN, XMAX, YMAX, 80.0, 1e-12, path)
            if j >= len(tg):
                out.append(("SADDLE", others[j - len(tg)], L))
            elif j >= 0:
                out.append((tg[j], L))
            else:
                out.append(("FAIL%d@%.4f%+.4fi" % (j, path[npth - 1].real, path[npth - 1].imag), L))
        res.append((s, w, out))
    zi = {a: k for k, a in enumerate(zeros)}
    mi = {m: k for k, m in enumerate(maxima)}
    print("\nsaddles (index, position, |w|, [desc1, desc2, asc1, asc2] endpoints, lengths):")
    Sz, deg = {}, {}
    for k, (s, w, out) in enumerate(res):
        lab = []
        for t in out:
            if isinstance(t[0], complex) and t[0] in zi:
                lab.append("Z%d" % zi[t[0]])
            elif isinstance(t[0], complex) and t[0] in mi:
                lab.append("M%d" % mi[t[0]])
            elif t[0] == "SADDLE":
                lab.append("SAD(%.4f%+.4fi)" % (t[1].real, t[1].imag))
            else:
                lab.append(str(t[0]))
        for t in out[:2]:
            if isinstance(t[0], complex) and t[0] in zi:
                Sz.setdefault(zi[t[0]], []).append(k)
        for t in out[2:]:
            if isinstance(t[0], complex) and t[0] in mi:
                deg.setdefault(mi[t[0]], []).append(k)
        print("  s%d %.6f%+.6fi |w|=%.4f  %s  lengths %s" % (k, s.real, s.imag, abs(w), lab,
                                                              ["%.3f" % t[-1] for t in out]))
    print("\nzeros (index, position, S(a), saddles):")
    for k, a in enumerate(zeros):
        if XMIN <= a.real <= XMAX and abs(a.imag) <= YMAX:
            print("  Z%d %.6f%+.6fi  S=%d %s" % (k, a.real, a.imag, len(Sz.get(k, [])), Sz.get(k, [])))
    print("\nmaxima (index, position, U, |w|, deg, saddles):")
    for k, m in enumerate(maxima):
        f, _, _ = ev(C, m)
        if XMIN <= m.real <= XMAX and abs(m.imag) <= YMAX:
            print("  M%d %.6f%+.6fi U=%.5f |w|=%.4f deg=%d %s" % (k, m.real, m.imag,
                                                                 math.log(abs(f)) - 0.5 * abs(m) ** 2,
                                                                 abs(wfun(C, m)), len(deg.get(k, [])),
                                                                 deg.get(k, [])))


main()
