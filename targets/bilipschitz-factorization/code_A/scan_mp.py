"""High-precision evaluation of B(conj(G)/G)(z0) via the residue formula (simple zeros).
  B nu(z0) = sum_j conj(P(a_j) - P(z0)) / (G'(a_j) (a_j - z0)^2),  P' = G.
Evidence only.  nice -n 10 python3 scan_mp.py
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 120


def setup(zeros):
    zs = [mp.mpc(complex(a)) for a in zeros]
    n = len(zs)
    # coefficients of G (high precision), low -> high
    c = [mp.mpc(1)]
    for a in zs:
        new = [mp.mpc(0)] * (len(c) + 1)
        for i, ci in enumerate(c):
            new[i + 1] += ci
            new[i] -= a * ci
        c = new
    pc = [mp.mpc(0)] + [c[i] / (i + 1) for i in range(len(c))]   # antiderivative, P(0)=0
    def pval(w):
        s = mp.mpc(0)
        for coef in reversed(pc):
            s = s * w + coef
        return s
    Pa = [pval(a) for a in zs]
    Gpa = []
    for j, a in enumerate(zs):
        prod = mp.mpc(1)
        for k, b in enumerate(zs):
            if k != j:
                prod *= (a - b)
        Gpa.append(prod)
    return zs, pval, Pa, Gpa


def bnu(data, z0):
    zs, pval, Pa, Gpa = data
    z0 = mp.mpc(complex(z0))
    Pz = pval(z0)
    s = mp.mpc(0)
    for a, pa, g in zip(zs, Pa, Gpa):
        d = a - z0
        if abs(d) < mp.mpf(10) ** (-60):
            continue
        s += mp.conj(pa - Pz) / (g * d * d)
    return complex(s)


def probe_points(zeros, R, ngrid=41, nscale=14, nang=8):
    x = np.linspace(-R, R, ngrid)
    pts = list((x[None, :] + 1j * x[:, None]).ravel())
    for a in zeros:
        for s in np.geomspace(1e-7, R, nscale):
            pts.extend(a + s * np.exp(1j * (np.linspace(0, 2 * np.pi, nang, endpoint=False) + 0.1)))
    return pts


def sup_abs(zeros, R=None, **kw):
    zeros = np.asarray(zeros, dtype=complex)
    if R is None:
        R = 1.5 * max(1e-9, np.max(np.abs(zeros))) + 1e-3
    data = setup(zeros)
    pts = probe_points(zeros, R, **kw)
    vals = np.array([bnu(data, p) for p in pts])
    k = int(np.argmax(np.abs(vals)))
    return np.abs(vals[k]), pts[k]


def hierarchical(levels, per, ratio, rng):
    zs = [0.0]
    for j in range(1, levels + 1):
        ang = rng.uniform(0, 2 * np.pi, per)
        zs.extend(ratio ** j * np.exp(1j * ang))
    return np.array(zs, dtype=complex)


def tree(depth, branch, shrink, center=0.0, scale=1.0):
    if depth == 0:
        return [center]
    out = []
    for k in range(branch):
        c = center + scale * np.exp(2j * np.pi * (k + 0.37 * depth) / branch)
        out.extend(tree(depth - 1, branch, shrink, c, scale * shrink))
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "random"):
        print("random uniform in disc:", flush=True)
        for n in (5, 10, 20, 40, 80):
            best = 0
            for _ in range(3):
                zs = np.sqrt(rng.uniform(0, 1, n)) * np.exp(2j * np.pi * rng.uniform(0, 1, n))
                v, p = sup_abs(zs, ngrid=31, nscale=10, nang=6)
                best = max(best, v)
            print(f"  n={n:3d}: max sup|Bnu| = {best:.4f}", flush=True)
    if which in ("all", "hier"):
        print("hierarchical (levels, per, ratio):", flush=True)
        for (L, per, ratio) in [(5, 1, 0.3), (10, 1, 0.3), (20, 1, 0.3), (10, 2, 0.2), (8, 3, 0.25), (12, 1, 0.5), (6, 6, 0.2)]:
            best = 0
            for _ in range(2):
                v, p = sup_abs(hierarchical(L, per, ratio, rng), ngrid=21, nscale=12, nang=6)
                best = max(best, v)
            print(f"  L={L} per={per} ratio={ratio}: {best:.4f}", flush=True)
    if which in ("all", "tree"):
        print("trees (depth, branch, shrink):", flush=True)
        for (d, b, s) in [(2, 3, 0.2), (3, 3, 0.15), (4, 2, 0.2), (3, 4, 0.1), (5, 2, 0.15), (6, 2, 0.1)]:
            zs = np.array(tree(d, b, s), dtype=complex)
            v, p = sup_abs(zs, ngrid=21, nscale=12, nang=6)
            print(f"  d={d} b={b} s={s}: nzeros={len(zs)} sup={v:.4f}", flush=True)
    if which in ("all", "line"):
        print("line of zeros:", flush=True)
        for n in (5, 20, 60):
            zs = np.linspace(-1, 1, n) + 0j
            v, p = sup_abs(zs, ngrid=31, nscale=10, nang=6)
            print(f"  n={n}: {v:.4f}", flush=True)
