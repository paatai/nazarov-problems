"""Auditor 2: independent floating-point re-evaluation (evidence only) of stored numerical witnesses.
Method (different from the paper's grids): on each circle |z| = r the boundary crossings of the
indicator are located on a uniform grid and refined by bisection; |p| (or |Re p|) is then integrated
piecewise (Gauss-Legendre on sub-pieces, or the exact antiderivative for Re p).  In r: composite
Gauss-Legendre; the run is repeated with a finer rule to estimate the error.
"""
import json
import sys
import numpy as np

D = "../code/"
GLX, GLW = np.polynomial.legendre.leggauss(8)


def horner(c, c0=0.0):
    def f(Z):
        acc = np.zeros_like(Z, dtype=complex)
        for ck in c[::-1]:
            acc = (acc + ck) * Z
        return acc + c0
    return f


def rnodes(npan, ng=10):
    x, w = np.polynomial.legendre.leggauss(ng)
    e = np.linspace(0, 1, npan + 1)
    R, W = [], []
    for a, b in zip(e[:-1], e[1:]):
        R.append(a + (b - a) * (x + 1) / 2)
        W.append((b - a) / 2 * w)
    return np.concatenate(R), np.concatenate(W)


def refine(h, a, b, it=45):
    ha = h(a)
    for _ in range(it):
        m = 0.5 * (a + b)
        hm = h(m)
        same = np.sign(hm) == np.sign(ha)
        a = np.where(same, m, a)
        ha = np.where(same, hm, ha)
        b = np.where(same, b, m)
    return 0.5 * (a + b)


def circle_sector(f, twist, r, eps, N):
    """returns (int_0^{2pi} |f| dt, int |f| 1{|arg(f*twist)|<eps} dt) on |z|=r"""
    t = 2 * np.pi * np.arange(N + 1) / N
    z = r * np.exp(1j * t)
    v = f(z)
    q = v * twist(z)
    tot = 2 * np.pi / N * np.abs(v[:-1]).sum()           # trapezoid, periodic
    hfun = lambda th: np.abs(np.angle(f(r * np.exp(1j * th)) * twist(r * np.exp(1j * th)))) - eps
    s = np.abs(np.angle(q)) < eps
    idx = np.nonzero(s[:-1] != s[1:])[0]
    cr = refine(hfun, t[idx], t[idx + 1]) if len(idx) else np.array([])
    # build inside-intervals: walk the grid
    pts = np.concatenate([[0.0], cr, [2 * np.pi]])
    mids = 0.5 * (pts[:-1] + pts[1:])
    inside = np.abs(np.angle(f(r * np.exp(1j * mids)) * twist(r * np.exp(1j * mids)))) < eps
    A, B = pts[:-1][inside], pts[1:][inside]
    if len(A) == 0:
        return tot, 0.0
    L = 8 * 2 * np.pi / N
    k = np.maximum(1, np.ceil((B - A) / L)).astype(int)
    starts = np.repeat(A, k) + (np.concatenate([np.arange(kk) for kk in k])) * np.repeat((B - A) / k, k)
    lens = np.repeat((B - A) / k, k)
    nodes = starts[:, None] + lens[:, None] * (GLX[None, :] + 1) / 2
    wts = lens[:, None] / 2 * GLW[None, :]
    sec = (np.abs(f(r * np.exp(1j * nodes))) * wts).sum()
    return tot, sec


def sector_ratio(c, eps_deg, npan, N, c0=0.0, halfplane=False):
    f = horner(np.asarray(c, dtype=complex), c0)
    twist = (lambda z: (1 - z) ** 4) if halfplane else (lambda z: np.ones_like(z))
    eps = np.radians(eps_deg)
    R, W = rnodes(npan)
    T = S = 0.0
    for r, w in zip(R, W):
        a, b = circle_sector(f, twist, r, eps, N)
        T += w * r * a
        S += w * r * b
    return S / T


def reabs_ratio(c, npan, N):
    """||p||_1 / ||Re p||_1, with int |Re p| dt computed exactly between refined zeros"""
    c = np.asarray(c, dtype=complex)
    n = len(c)
    k = np.arange(1, n + 1)
    f = horner(c)
    R, W = rnodes(npan)
    T = U = 0.0
    for r, w in zip(R, W):
        ck = c * r ** k
        t = 2 * np.pi * np.arange(N + 1) / N
        E = np.exp(1j * np.outer(t, k))
        v = E @ ck
        tot = 2 * np.pi / N * np.abs(v[:-1]).sum()
        re = v.real
        idx = np.nonzero(np.sign(re[:-1]) != np.sign(re[1:]))[0]
        hre = lambda th: (np.exp(1j * np.outer(th, k)) @ ck).real
        zs = refine(hre, t[idx], t[idx + 1]) if len(idx) else np.array([])
        pts = np.concatenate([[0.0], zs, [2 * np.pi]])
        Aprim = lambda th: (np.exp(1j * np.outer(th, k)) @ (ck / (1j * k))).real
        P = Aprim(pts)
        U_r = np.abs(np.diff(P)).sum()
        T += w * r * tot
        U += w * r * U_r
    return T / U


if __name__ == "__main__":
    out = []
    # C_00 witness
    rows = [l.split() for l in open(D + "c00_lower_deg16_coeffs.txt") if not l.startswith("#")]
    c16 = np.array([float(a) + 1j * float(b) for _, a, b in rows])
    for npan, N in [(40, 2048), (80, 4096)]:
        print(f"C00 witness deg 16: ||p||/||Re p|| = {reabs_ratio(c16, npan, N):.7f}   (r-panels {npan}x10, N={N})")
        sys.stdout.flush()
    # rotations: R(beta) = ||p||/||Re(e^{i beta} p)||; the witness is for beta = 0
    # polynomial sector witnesses
    cases = [("sector_min_eps30_hi.json", 30, "0.0343 (n=96)"),
             ("sector_min_eps45_hi2.json", 45, "0.0774 (n=128)"),
             ("sector_min_eps60.json", 60, "0.1690 (n=32)"),
             ("sector_min_eps90.json", 90, "0.3843 table / 0.385 text (n=24)")]
    for fn, e, claim in cases:
        d = json.load(open(D + fn))
        c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
        for npan, N in [(40, 8192), (80, 16384)]:
            print(f"{fn} deg {len(c)} eps {e}: ratio = {sector_ratio(c, e, npan, N):.6f}  claimed {claim}  "
                  f"stored {d['delta_n_upper'][str(len(c))]:.6f}  (r-panels {npan}x10, N={N})")
            sys.stdout.flush()
    d = json.load(open(D + "real_min_eps45.json"))
    c = np.array(d["best_coeffs"], dtype=complex)
    print(f"real_min_eps45 deg {len(c)}: ratio = {sector_ratio(c, 45, 80, 8192):.6f} claimed 0.0921 (running min n<=32)"
          f"  real coeffs: {np.all(np.isreal(c))}")
    d = json.load(open(D + "halfplane_eps45.json"))
    c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
    for npan, N in [(40, 8192), (80, 16384)]:
        print(f"halfplane_eps45 deg {len(c) - 1}: ratio = {sector_ratio(c[1:], 45, npan, N, c0=c[0], halfplane=True):.6f} "
              f"claimed <= 0.1789  stored {d['delta_H_upper'][str(len(c) - 1)]:.6f}")
