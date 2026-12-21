#!/usr/bin/env python3
"""Monte Carlo evidence (not proof) for Var N_*(box) >= c R^d, d = 2, for long-range white-noise fields F = q*W.

Kernel: q(x) = (1 + |x|^2)^(-beta/2), with Fourier transform
    G_beta(xi) = 2 pi^{d/2} Gamma(beta/2)^{-1} (|xi|/2)^nu K_nu(|xi|),  nu = (beta - d)/2.
For d/2 < beta <= d the kernel is not integrable and K = q*q decays like |x|^{d - 2 beta}.

Synthesis: F = ifft2(fft2(w) * G_beta(xi_k)) on an N x N periodic grid with spacing h, w i.i.d. N(0,1).
The zero mode is set to 0 (G_beta(0) is infinite when beta <= d), i.e. the field has mean zero over
the torus. F is standardised by its exact grid variance.

Counts in a box (a square of side s, tiling the torus):
    N_ES = number of components of {F >= l} (8-connectivity) that do not touch the border of the box,
    N_LS = N_ES + number of components of {F < l} (4-connectivity) that do not touch the border.
(A level curve contained in the box is the outer boundary of exactly one component of {F != l} whose
closure lies in the box.) The box Lambda_R = (-R, R)^2 has side s = 2R, so the output reports Var/R^2.

Run with at most 2 cores at nice -n 10, single-threaded numerical libraries.
"""
import argparse
import json
import os
import time

import numpy as np
from scipy import ndimage, special

S8 = np.ones((3, 3), dtype=bool)
S4 = ndimage.generate_binary_structure(2, 1)


def symbol(beta, n, h, d=2):
    k = 2 * np.pi * np.fft.fftfreq(n, d=h)
    kx, ky = np.meshgrid(k, k, indexing="ij")
    r = np.hypot(kx, ky)
    nu = (beta - d) / 2
    m = np.zeros_like(r)
    nz = r > 0
    m[nz] = 2 * np.pi ** (d / 2) / special.gamma(beta / 2) * (r[nz] / 2) ** nu * special.kv(nu, r[nz])
    return m


def check_symbol():
    r = np.array([0.1, 1.0, 3.0])
    nu = 0.5
    g = 2 * np.pi / special.gamma(1.5) * (r / 2) ** nu * special.kv(nu, r)
    assert np.allclose(g, 2 * np.pi * np.exp(-r)), "G_3 should be 2 pi exp(-|xi|) in d = 2"


def count_inside(mask, structure):
    lab, n = ndimage.label(mask, structure=structure)
    if n == 0:
        return 0
    border = np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]])
    return n - np.count_nonzero(np.unique(border))


def jackknife_var(per_sample):
    """per_sample: array (S, B) of counts. Pooled variance about the grand mean, with a
    leave-one-sample-out jackknife standard error."""
    x = np.asarray(per_sample, dtype=float)
    s = x.shape[0]

    def est(y):
        return float(np.mean((y - y.mean()) ** 2))

    v = est(x)
    if s < 3:
        return v, float("nan")
    loo = np.array([est(np.delete(x, i, axis=0)) for i in range(s)])
    se = float(np.sqrt((s - 1) / s * np.sum((loo - loo.mean()) ** 2)))
    return v, se


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beta", type=float, required=True)
    ap.add_argument("--N", type=int, default=2048)
    ap.add_argument("--h", type=float, default=0.25)
    ap.add_argument("--samples", type=int, default=40)
    ap.add_argument("--levels", type=float, nargs="+", default=[0.0, 0.5])
    ap.add_argument("--sides", type=float, nargs="+", default=[8, 16, 32, 64, 128])
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    check_symbol()
    n, h = args.N, args.h
    rng = np.random.default_rng(args.seed)
    m = symbol(args.beta, n, h)
    sigma = np.sqrt(np.sum(m ** 2)) / n
    pix = {s: int(round(s / h)) for s in args.sides}
    for s, p in pix.items():
        assert n % p == 0, f"side {s} does not tile the torus"

    data = {(l, kind, s): [] for l in args.levels for kind in ("ES", "LS") for s in args.sides}
    t0 = time.time()
    for it in range(args.samples):
        w = rng.standard_normal((n, n))
        f = np.fft.ifft2(np.fft.fft2(w) * m).real / sigma
        for l in args.levels:
            ge = f >= l
            for s in args.sides:
                p = pix[s]
                nb = n // p
                es, ls = [], []
                for a in range(nb):
                    for b in range(nb):
                        sub = ge[a * p:(a + 1) * p, b * p:(b + 1) * p]
                        n1 = count_inside(sub, S8)
                        n2 = count_inside(~sub, S4)
                        es.append(n1)
                        ls.append(n1 + n2)
                data[(l, "ES", s)].append(es)
                data[(l, "LS", s)].append(ls)
        print(f"sample {it + 1}/{args.samples} done, {time.time() - t0:.1f}s", flush=True)

    rows = []
    for (l, kind, s), per_sample in data.items():
        x = np.asarray(per_sample)
        v, se = jackknife_var(x)
        r = s / 2
        rows.append({
            "beta": args.beta, "level": l, "kind": kind, "side": s, "R": r,
            "boxes_per_sample": x.shape[1], "samples": x.shape[0],
            "mean": float(x.mean()), "var": v, "var_se": se,
            "var_over_R2": v / r ** 2, "var_over_R2_se": se / r ** 2,
        })
    info = {k: v for k, v in vars(args).items()}
    info["torus_side"] = n * h
    info["field_sd_raw"] = float(sigma)
    info["seconds"] = time.time() - t0
    info["threads"] = {k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")}
    with open(args.out, "w") as fh:
        json.dump({"info": info, "rows": rows}, fh, indent=1)

    print(f"beta={args.beta}  torus side={n * h}  samples={args.samples}")
    print(f"{'level':>6} {'kind':>4} {'side':>6} {'mean':>10} {'Var':>12} {'Var/R^2':>10} {'+-':>8}")
    for row in sorted(rows, key=lambda z: (z["level"], z["kind"], z["side"])):
        print(f"{row['level']:6.2f} {row['kind']:>4} {row['side']:6.0f} {row['mean']:10.2f} {row['var']:12.2f} "
              f"{row['var_over_R2']:10.3f} {row['var_over_R2_se']:8.3f}")


if __name__ == "__main__":
    main()
