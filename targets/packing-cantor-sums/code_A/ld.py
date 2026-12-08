"""Local densities D_n(x) = nu(B(x, a^n)) / (2 a^n)^s at random x ~ nu (evidence only).

x = X + Y with X ~ mu_a, Y ~ mu_b, built from random bits exactly (Fractions).
nu(B(x, r)) = P(|X' + Y' - x| <= r) is computed by the pruned enumeration of
bb.py, with digits {0, (1-a)a^j} of weight 1/2. The result is sandwiched with
the tail bound T <= tol * r, so reported values are lower/upper bounds.
Reliable only while a^n >> 1e-30 (double-double partial sums).
"""
import sys
from fractions import Fraction as F
import numpy as np
from bb import dd_add, split


def local_mass(a, b, x, r, tol=1e-3):
    fa, fb, rf = float(a), float(b), float(r)
    xh, xl = split(-x)
    sh = np.array([xh])
    sl = np.array([xl])
    w = np.ones(1)
    ja = kb = 0
    while True:
        ta, tb = fa ** ja, fb ** kb
        if ta + tb <= tol * rf:
            break
        if (1 - fa) * ta >= (1 - fb) * tb:
            c = (1 - a) * a ** ja
            ja += 1
        else:
            c = (1 - b) * b ** kb
            kb += 1
        ch, cl = split(c)
        h2, l2 = dd_add(sh, sl, ch, cl)
        sh = np.concatenate((sh, h2))
        sl = np.concatenate((sl, l2))
        w = np.concatenate((0.5 * w, 0.5 * w))
        # remaining tails of X' + Y' lie in [0, T]
        T = fa ** ja + fb ** kb
        keep = (sh <= rf + 1e-300) & (sh >= -rf - T - 1e-300)
        sh, sl, w = sh[keep], sl[keep], w[keep]
    T = fa ** ja + fb ** kb
    v = sh + sl
    lo = float(w[(v >= -rf) & (v + T <= rf)].sum())
    hi = float(w[(v <= rf) & (v + T >= -rf)].sum())
    return lo, hi


def sample_point(a, b, rng, depth=200):
    x = F(0)
    for j in range(depth):
        if rng.random() < 0.5:
            x += (1 - a) * a ** j
        if rng.random() < 0.5:
            x += (1 - b) * b ** j
    return x


if __name__ == "__main__":
    from bb import CASES
    key = sys.argv[1]
    nmax = int(sys.argv[2])
    nsamp = int(sys.argv[3])
    a, b, _ = CASES[key]
    fa, fb = float(a), float(b)
    s = np.log(2) / np.log(1 / fa) + np.log(2) / np.log(1 / fb)
    rng = np.random.default_rng(12345)
    rows = []
    for i in range(nsamp):
        x = sample_point(a, b, rng)
        row = []
        for n in range(1, nmax + 1):
            r = a ** n
            lo, hi = local_mass(a, b, x, r)
            row.append(0.5 * (lo + hi) / (2 * float(r)) ** s)
        rows.append(row)
    D = np.array(rows)
    print(f"# {key}: a={fa} b={fb} s={s:.4f} samples={nsamp} scales a^n, n=1..{nmax}")
    print("# n  median  q10  q90  max   (of D_n(x) over samples)")
    for n in range(nmax):
        col = D[:, n]
        print(f"{n+1:3d} {np.median(col):8.4f} {np.quantile(col,0.1):8.4f} "
              f"{np.quantile(col,0.9):8.4f} {col.max():8.4f}")
    half = nmax // 2
    mins = D[:, half:].min(axis=1)
    print(f"# per-point min over n={half+1}..{nmax}: median {np.median(mins):.4f}, "
          f"q90 {np.quantile(mins,0.9):.4f}, max {mins.max():.4f}")
    for L in (0.5, 1.0, 2.0):
        frac = (D[:, half:] <= L).mean(axis=1)
        print(f"# L={L}: mean fraction of n>{half} with D_n<=L: {frac.mean():.3f}; "
              f"points with no such n: {(frac == 0).mean():.3f}")
