"""Normalisation check for Corollary A'' (m = 1).

X = CP^1, L = O(1), standard real structure, toric metric h = exp(-phi), phi(z) = Psi(|z|^2),
Psi(t) = log(1+t) + b t/(1+t), |b| < 1 (b = 0 is Fubini-Study).  omega = (i/2pi) d dbar phi.
Monomials z^k are orthogonal for the L^2 product of h^d and omega; ||z^k||^2 = int_0^oo t^k e^{-d Psi(t)} q(t) dt
with q(t) = phi_{z zbar} = ((1+b) + (1-b) t)/(1+t)^3.
Prediction: E N_d / sqrt(d) -> nu_BF * length_g(RP^1) = (1/pi) * int_R sqrt(q(x^2)) dx, with g = pi g_omega.
Also records the empirical lower tail P{N_d < (1-eps) E N_d}.
Run: nice -n 10 python3 toric_cp1.py   (OMP/BLAS threads limited to 2 below)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
import sys
import numpy as np


def log_norms(d, b):
    s = np.linspace(-60.0, 60.0, 240001)
    ds = s[1] - s[0]
    t = np.exp(s)
    log1pt = np.logaddexp(0.0, s)
    Psi = log1pt + b * np.exp(s - log1pt)
    logq = np.log((1 + b) + (1 - b) * t) - 3 * log1pt
    base = s - d * Psi + logq
    out = np.empty(d + 1)
    for k in range(d + 1):
        v = base + k * s
        mx = v.max()
        out[k] = mx + np.log(np.exp(v - mx).sum() * ds)
    return out  # log ||z^k||^2


def length_g(b):
    x = np.linspace(-2000.0, 2000.0, 4000001)
    t = x * x
    q = ((1 + b) + (1 - b) * t) / (1 + t) ** 3
    return np.trapezoid(np.sqrt(q), x) + 2 * np.sqrt(1 - b) / 2000.0  # tail ~ sqrt(1-b)/x^2


def count_zeros(d, b, nsamp, rng, ngrid=None):
    ln = log_norms(d, b)
    loga = -0.5 * ln
    if ngrid is None:
        ngrid = int(60 * np.sqrt(d)) + 400
    th = (np.arange(ngrid) + 0.5) * np.pi / ngrid
    c, sn = np.cos(th), np.sin(th)
    k = np.arange(d + 1)
    L = loga[None, :] + (d - k)[None, :] * np.log(np.abs(c))[:, None] + k[None, :] * np.log(np.abs(sn))[:, None]
    L -= L.max(axis=1, keepdims=True)
    sgn = np.where(c[:, None] < 0, (-1.0) ** (d - k)[None, :], 1.0)
    B = sgn * np.exp(L)
    counts = []
    done = 0
    while done < nsamp:
        m = min(500, nsamp - done)
        xi = rng.standard_normal((d + 1, m))
        S = B @ xi
        sg = np.sign(S)
        ch = (sg[1:] * sg[:-1] < 0).sum(axis=0)
        wrap = (sg[-1] * ((-1.0) ** d) * sg[0] < 0)
        counts.append(ch + wrap)
        done += m
    return np.concatenate(counts)


def main():
    # usage: toric_cp1.py [nsamp] [b-list] [d-list] [outfile]
    rng = np.random.default_rng(20261221)
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    bs = [float(v) for v in sys.argv[2].split(",")] if len(sys.argv) > 2 else [0.0, 0.5, -0.6]
    ds = [int(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [64, 256, 1024]
    outname = sys.argv[4] if len(sys.argv) > 4 else "toric_cp1_out.txt"
    rows = []
    for b in bs:
        lg = length_g(b)
        for d in ds:
            N = count_zeros(d, b, nsamp, rng)
            mean = N.mean()
            pred = lg / np.pi * np.sqrt(d)
            tail8 = (N < 0.8 * mean).mean()
            tail9 = (N < 0.9 * mean).mean()
            rows.append((b, d, lg, mean, pred, mean / pred, N.std(), tail9, tail8))
            print("b=%5.2f d=%5d length_g=%.6f  E N=%.3f  pred=%.3f  ratio=%.4f  sd=%.3f  "
                  "P{N<0.9EN}=%.4f  P{N<0.8EN}=%.4f" % rows[-1], flush=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), outname), "w") as f:
        f.write("b d length_g mean pred ratio sd tail0.9 tail0.8 (nsamp=%d)\n" % nsamp)
        for r in rows:
            f.write("%.2f %d %.6f %.4f %.4f %.5f %.4f %.5f %.5f\n" % r)


if __name__ == "__main__":
    main()
