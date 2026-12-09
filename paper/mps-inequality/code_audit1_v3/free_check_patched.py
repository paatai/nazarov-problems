"""Drop-in replacement for code/large_search/free_check.py, written by paper audit 1 (version 3) and tested.

Independent re-evaluation of the free optima of Table 4 (configs/free_N*.txt) by composite Gauss-Legendre at two
resolutions, separation check, ratio to the independent integer references (fft_int.json, written by
python3 fft_opt.py int); and the bounded-gap claim at G = 1.5, N = 64, 128: optimum over a for the pure dilation
1.5*{0..N-1} (FFT, q = 2).

usage (in code/large_search):  python3 fft_opt.py int; python3 free_check.py
Run this way, it reproduced the shipped free_check.txt byte for byte (see free_check_patched.txt)."""
import numpy as np, json, sys
from numpy.polynomial.legendre import leggauss
sys.path.insert(0, ".")
from fft_opt import optimise, hardy


def l1(lam, a, per_unit, nodes=32):
    x, w = leggauss(nodes)
    span = lam.max() - lam.min()
    P = int(np.ceil(per_unit * max(span, 1))) + 32
    e = np.linspace(-0.5, 0.5, P + 1)
    c = 0.5 * (lam.max() + lam.min())
    tot = 0.0
    for s in range(0, P, 256):
        ee = e[s:s + 257]
        tt = ((ee[:-1] + ee[1:]) / 2)[:, None] + ((ee[1:] - ee[:-1]) / 2)[:, None] * x[None, :]
        ww = ((ee[1:] - ee[:-1]) / 2)[:, None] * w[None, :]
        tt, ww = tt.ravel(), ww.ravel()
        tot += ww @ np.abs(np.exp(2j * np.pi * np.outer(tt, lam - c)) @ a)
    return float(tot)


def W(a):
    return float(np.sum(np.abs(a) / np.arange(1, len(a) + 1)))


if __name__ == "__main__":
    out = open("free_check.txt", "w")
    ints = {int(k): v for k, v in json.load(open("fft_int.json")).items()}
    claimed = {192: 0.25280, 256: 0.24666, 384: 0.23928, 512: 0.23480}
    for N in [192, 256, 384, 512]:
        c = np.loadtxt("configs/free_N%d.txt" % N, ndmin=2)
        lam = c[:, 0]
        g = np.diff(lam)
        a = c[:, 1] + 1j * c[:, 2]
        r1 = l1(lam, a, 8) / W(a)
        r2 = l1(lam, a, 16) / W(a)
        ph = np.angle(a * np.exp(-1j * np.angle(a[np.argmax(np.abs(a))])))
        out.write("free N=%d: min gap %.4f (>= 1: %s), median %.4f, max %.4f | rho = %.6f (8/unit) %.6f (16/unit) "
                  "claimed %.5f | ratio to independent C_ZN %.5f = %.4f | max |phase dev| %.3e\n" %
                  (N, g.min(), bool(g.min() >= 1 - 1e-12), np.median(g), g.max(), r1, r2, claimed[N], ints.get(N, np.nan),
                   r2 / ints.get(N, np.nan) if N in ints else np.nan, np.abs(ph).max()))
        out.flush()
    # bounded gaps G = 1.5: pure dilation 1.5 * {0, ..., N-1}, k = 3j, q = 2
    for N in [64, 128]:
        k = 3 * np.arange(N)
        best = np.inf
        for a0 in [hardy(N), np.ones(N), hardy(N) * (-1.0) ** np.arange(N)]:
            r, a = optimise(k, 2, a0.astype(complex), 32 * 3 * N)
            best = min(best, r)
        out.write("dilation by 1.5, N=%d: best rho = %.5f, ratio to C_ZN = %.4f  (constructor's joint optimum over gaps "
                  "in [1,1.5]: ratio %s)\n" % (N, best, best / ints[N], {64: "0.7022", 128: "0.6960"}[N]))
    out.close()
    print(open("free_check.txt").read())
