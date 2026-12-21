"""Evidence-only Monte Carlo for constructor_A.md (target whitenoise-variance-lower).

d = 2, F = q * W with q(x) = (|x|^2 - 2) exp(-|x|^2/2) = Laplacian of exp(-|x|^2/2), so that
int q = 0 (outside all earlier positivity results).

Discretisation: grid of spacing h on a torus of side T (margin >= 10 around the counting box, q is
Gaussian-decaying, so wrap-around is negligible); W(cell) = h * Z with Z i.i.d. N(0,1), so
F(x) = h * sum_c q(x - y_c) Z_c, computed by FFT.

Counts (grid approximations; components that touch the box boundary are discarded, which is the
"contained in the box" count by the locality lemma 5.3(b)):
  ES(l): components of {F >= l} (4-connectivity),
  LS(0): nodal components = nodal domains contained in the box (planar duality), i.e. components of
         {F > 0} (4-conn.) plus components of {F <= 0} (8-conn.).

Experiment 1: Var N / (2R)^2 for several R (should stabilise at a positive value).
Experiment 2: the plane-wave bump of Section 9 on a box Q of side L: compares E N(Lambda_R; F),
  E N(Q interior; F) (the gain), and E N(Lambda_R; F^(j) + t psi) for t = t_1(M).

Usage: nice -n 10 python3 wn_mc.py [seed] [quick]
"""

import json
import sys
import time

import numpy as np
from scipy import ndimage

H = 0.2
S4 = ndimage.generate_binary_structure(2, 1)
S8 = ndimage.generate_binary_structure(2, 2)


def q_fun(x1, x2):
    r2 = x1 ** 2 + x2 ** 2
    return (r2 - 2.0) * np.exp(-r2 / 2.0)


def torus(T):
    n = int(round(T / H))
    x = (np.arange(n) - n // 2) * H
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    return n, x, X1, X2


def kernel_fft(n, X1, X2):
    # q sampled at (minimal-image) offsets, centred at index 0 for circular convolution
    qg = q_fun(X1, X2)
    return np.fft.rfft2(np.fft.ifftshift(qg))


def conv(kf, arr):
    n = arr.shape[0]
    return np.fft.irfft2(kf * np.fft.rfft2(arr), s=(n, n))


def count_inside(mask, structure):
    lab, k = ndimage.label(mask, structure=structure)
    if k == 0:
        return 0
    border = np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))
    return k - np.count_nonzero(border)


def counts(Fbox):
    return {
        "ES0": count_inside(Fbox >= 0.0, S4),
        "ES1": count_inside(Fbox >= 1.0, S4),
        "LS0": count_inside(Fbox > 0.0, S4) + count_inside(Fbox <= 0.0, S8),
    }


def box_slice(x, a):
    idx = np.nonzero(np.abs(x) <= a + 1e-9)[0]
    return slice(idx[0], idx[-1] + 1)


def experiment1(rng, Rs, nsamp):
    out = {}
    for R in Rs:
        T = 2 * R + 20.0
        n, x, X1, X2 = torus(T)
        kf = kernel_fft(n, X1, X2)
        sl = box_slice(x, R)
        data = {"ES0": [], "ES1": [], "LS0": []}
        for _ in range(nsamp):
            F = H * conv(kf, rng.standard_normal((n, n)))
            c = counts(F[sl, sl])
            for key in data:
                data[key].append(c[key])
        res = {}
        for key, v in data.items():
            v = np.asarray(v, dtype=float)
            var = v.var(ddof=1)
            # standard error of the sample variance via the fourth central moment
            m4 = np.mean((v - v.mean()) ** 4)
            se = np.sqrt(max(m4 - var ** 2, 0.0) / len(v))
            area = (2 * R) ** 2
            res[key] = {"mean": v.mean(), "var": var, "var_over_area": var / area,
                        "se_var_over_area": se / area}
        out[str(R)] = res
    return out


def experiment2(rng, R, L, Ms, nsamp):
    T = 2 * R + 20.0
    n, x, X1, X2 = torus(T)
    kf = kernel_fft(n, X1, X2)
    sl = box_slice(x, R)
    slQ = box_slice(x, L / 2)
    om = np.sqrt(2.0)  # |q^(omega)| = 2 pi |omega|^2 exp(-|omega|^2/2) is maximal at |omega|^2 = 2
    inQ = (np.abs(X1) <= L / 2 + 1e-9) & (np.abs(X2) <= L / 2 + 1e-9)
    phi = np.where(inQ, np.cos(om * X1), 0.0)
    phi /= np.sqrt(H ** 2 * np.sum(phi ** 2))  # discrete orthonormality: Var xi = 1 exactly
    psi = H ** 2 * conv(kf, phi)  # psi(x) = Cov(F(x), xi) in the discrete model
    qhat = 2 * np.pi * om ** 2 * np.exp(-om ** 2 / 2)
    amp = np.max(np.abs(psi[slQ, slQ]))  # ~ a_L |q^(omega)|
    res = {"R": R, "L": L, "omega": [om, 0.0], "|qhat(omega)|": qhat, "max|psi| on Q": amp,
           "sd F(0)": float(np.sqrt(2 * np.pi))}
    keys = ["ES0", "ES1", "LS0"]
    base = {k: [] for k in keys}
    gain = {k: [] for k in keys}
    bumped = {M: {k: [] for k in keys} for M in Ms}
    for _ in range(nsamp):
        Z = rng.standard_normal((n, n))
        F = H * conv(kf, Z)
        xi = H * np.sum(phi * Z)
        Fj = F - xi * psi
        c0 = counts(F[sl, sl])
        cQ = counts(F[slQ, slQ])
        for k in keys:
            base[k].append(c0[k])
            gain[k].append(cQ[k])
        for M in Ms:
            t = M / amp
            cb = counts((Fj + t * psi)[sl, sl])
            for k in keys:
                bumped[M][k].append(cb[k])
    for k in keys:
        b = np.asarray(base[k], float)
        g = np.asarray(gain[k], float)
        res[k] = {"E N(Lambda_R;F)": b.mean(), "se": b.std(ddof=1) / np.sqrt(nsamp),
                  "E N(Q;F) (gain)": g.mean(), "se gain": g.std(ddof=1) / np.sqrt(nsamp)}
        for M in Ms:
            v = np.asarray(bumped[M][k], float)
            res[k]["E N(Lambda_R;F^(j)+t1 psi), M=%g" % M] = v.mean()
            # paired (same white noise) difference: drop = E N(F) - Psi_j(t_1)
            res[k]["drop, M=%g" % M] = b.mean() - v.mean()
            res[k]["se drop, M=%g" % M] = (b - v).std(ddof=1) / np.sqrt(nsamp)
    return res


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    quick = len(sys.argv) > 2 and sys.argv[2] == "quick"
    rng = np.random.default_rng(seed)
    t0 = time.time()
    out = {"seed": seed, "h": H, "q": "(|x|^2-2)exp(-|x|^2/2), int q = 0"}
    n1, n2 = (20, 10) if quick else (3000, 1000)
    out["experiment1"] = experiment1(rng, Rs=[5.0, 10.0, 20.0, 40.0, 60.0], nsamp=n1)
    out["experiment2"] = experiment2(rng, R=40.0, L=32.0, Ms=[5.0, 10.0, 15.0], nsamp=n2)
    out["seconds"] = round(time.time() - t0, 1)
    with open("wn_mc_results_quick.json" if quick else "wn_mc_results.json", "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
