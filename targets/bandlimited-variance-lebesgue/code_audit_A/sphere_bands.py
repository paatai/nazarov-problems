"""Audit numerics (evidence only): Lebesgue constants of band projectors on the round S^2 and S^3 (V = 0).

K_T(x, y) = sum over l with alpha^2 T^2 <= l(l+m-1) <= T^2 of Z_l(x, y) (zonal, so the L^1 norm does not depend on x).
Prints, for alpha in {0, 0.5, 0.9}:
  leb   = int |K_T(x, .)| dV / T^((m-1)/2)                       (claim (L1): bounded)
  norm  = T^((m+1)/2) * iint |K~_T| = T^((m+1)/2) vol(S^m) int|K_T(x,.)| / K_T(x,x)   (claim (L2): bounded)
Negative control "mono": the single degree l = floor of the band top (a unit window, outside 0 <= alpha < 1);
  there T^((m+1)/2) iint |K~_T| must grow like T.
Smooth control "smooth": the band indicator (alpha = 0) replaced by a smooth multiplier; its L^1 norm must stay bounded.
Also prints the tail ratio of Prop. 3.4 for Q = (-Delta + 1)^(1/2) on S^3:
  max over r in [1/lambda, 1] of r * lambda^-(m-1) * int_{theta > r/2} |chi_lambda|^2 dV  (bounded).
"""
import numpy as np


def zonal_s2(ls, theta):
    t = np.cos(theta)
    lset = set(int(l) for l in ls)
    out = np.zeros_like(t)
    p_prev, p = np.ones_like(t), t.copy()
    if 0 in lset:
        out += 1.0 / (4 * np.pi)
    if 1 in lset:
        out += 3.0 / (4 * np.pi) * p
    for l in range(1, max(lset) if lset else 0):
        p_prev, p = p, ((2 * l + 1) * t * p - l * p_prev) / (l + 1)
        if l + 1 in lset:
            out += (2 * l + 3) / (4 * np.pi) * p
    return out


def zonal_s2_weighted(weights, theta):
    t = np.cos(theta)
    out = weights[0] / (4 * np.pi) * np.ones_like(t)
    p_prev, p = np.ones_like(t), t.copy()
    if len(weights) > 1:
        out += weights[1] * 3.0 / (4 * np.pi) * p
    for l in range(1, len(weights) - 1):
        p_prev, p = p, ((2 * l + 1) * t * p - l * p_prev) / (l + 1)
        out += weights[l + 1] * (2 * l + 3) / (4 * np.pi) * p
    return out


def zonal_s3_weighted(weights, theta):
    s = np.sin(theta)
    out = np.zeros_like(theta)
    for l, w in enumerate(weights):
        if w != 0.0:
            out += w * (l + 1) / (2 * np.pi ** 2) * np.sin((l + 1) * theta) / s
    return out


def band_ls(T, alpha, m):
    ls = np.arange(0, int(T) + 3)
    ev = ls * (ls + m - 1)
    return ls[(ev >= alpha ** 2 * T ** 2) & (ev <= T ** 2)]


def smooth_weight(x):
    out = np.zeros_like(x)
    inside = x < 1
    out[inside] = np.exp(-1.0 / np.maximum(1 - x[inside] ** 2, 1e-300)) * np.e
    return out


def run(m):
    vol = 4 * np.pi if m == 2 else 2 * np.pi ** 2
    Ts = [16, 32, 64, 128, 256] if m == 2 else [16, 32, 64, 128]
    print(f"S^{m}:  T   alpha  leb=int|K|/T^((m-1)/2)   norm=T^((m+1)/2)*iint|K~|")
    for T in Ts:
        n = 400 * T
        theta = (np.arange(n) + 0.5) * np.pi / n
        w = (2 * np.pi * np.sin(theta) if m == 2 else 4 * np.pi * np.sin(theta) ** 2) * (np.pi / n)
        for alpha in [0.0, 0.5, 0.9, "mono", "smooth"]:
            if alpha == "mono":
                ls = band_ls(T, 0.0, m)[-1:]
                weights = np.zeros(ls[0] + 1)
                weights[ls[0]] = 1.0
            elif alpha == "smooth":
                lmax = band_ls(T, 0.0, m)[-1]
                weights = smooth_weight(np.arange(lmax + 1) / (lmax + 1.0))
            else:
                ls = band_ls(T, alpha, m)
                weights = np.zeros(ls[-1] + 1)
                weights[ls] = 1.0
            k = zonal_s2_weighted(weights, theta) if m == 2 else zonal_s3_weighted(weights, theta)
            dim_over_vol = sum(wt * (2 * l + 1 if m == 2 else (l + 1) ** 2) for l, wt in enumerate(weights)) / vol
            leb = np.sum(np.abs(k) * w)
            norm = T ** ((m + 1) / 2) * vol * leb / dim_over_vol
            print(f"     {T:4d}  {str(alpha):6s}  {leb / T ** ((m - 1) / 2):9.4f}   {norm:10.4f}")


def tail_s3():
    print("S^3 tail ratio of Prop. 3.4 (c = 1, nu_l = sqrt(l(l+2)+1)):")
    for lam in [16, 32, 64, 128]:
        lmax = max(l for l in range(0, 2 * lam) if np.sqrt(l * (l + 2) + 1) <= lam)
        n = 400 * lam
        theta = (np.arange(n) + 0.5) * np.pi / n
        w = 4 * np.pi * np.sin(theta) ** 2 * (np.pi / n)
        k = zonal_s3_weighted(np.ones(lmax + 1), theta)
        tail = np.cumsum((k ** 2 * w)[::-1])[::-1]
        best = max(r * tail[np.searchsorted(theta, r / 2)] / lam ** 2 for r in np.geomspace(1.0 / lam, 1.0, 40))
        print(f"   lambda={lam:4d} lmax={lmax:4d}  tail_ratio={best:.4f}")


if __name__ == "__main__":
    run(2)
    run(3)
    tail_s3()
