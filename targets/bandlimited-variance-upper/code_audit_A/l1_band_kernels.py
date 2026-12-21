"""Hostile audit A, bandlimited-variance-upper: independent check of the L^1 norms of the normalized band kernels.

On S^m (round, V = v0 constant) the band kernel is zonal, K_T(x,y) = k(theta), theta = d(x,y), and
    iint |K~_T| dV dV = |S^m| |S^{m-1}| int_0^pi |k(theta)| sin^{m-1}(theta) d theta / k(0).
k is computed directly from the addition theorem (no Jacobi closed form, unlike code_A):
    S^2:  k(theta) = (1/4pi) sum_{l in band} (2l+1) P_l(cos theta)      (Legendre recurrence)
    S^3:  k(theta) = (1/2pi^2) sum_{l in band} (l+1) sin((l+1) theta) / sin(theta)
Band: eigenvalues l(l+m-1) + v0 in [alpha^2 T^2, T^2] (negative eigenvalues excluded when alpha = 0).
Printed: T^{m/2} iint|K~| (bounded by (V2)), T^{(m+1)/2} iint|K~| (bounded iff the hypothesis of (V3) holds),
and the explicit (V2) constant vol^{3/2} (8/k_W)^{1/2} for comparison.
Negative control: the monochromatic band {l = l_1} (alpha = 1), where T^{(m-1)/2} iint|K~| stays of order 1, so
T^{(m+1)/2} iint|K~| grows like T and the hypothesis of (V3) fails.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 l1_band_kernels.py > l1_band_kernels_output.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from math import pi, gamma


def area(m):
    return 2 * pi ** ((m + 1) / 2) / gamma((m + 1) / 2)


def band(m, T, alpha, v0=0.0, mono=False):
    ls = []
    l = 0
    while l * (l + m - 1) + v0 <= T * T:
        ev = l * (l + m - 1) + v0
        if ev >= alpha * alpha * T * T and ev >= 0:
            ls.append(l)
        l += 1
    if mono:
        ls = [max(ls)]
    return ls


def kernel_S2(ls, theta):
    x = np.cos(theta)
    p0, p1 = np.ones_like(x), x.copy()
    k = np.zeros_like(x)
    lset = set(ls)
    lmax = max(ls)
    for l in range(0, lmax + 1):
        if l == 0:
            pl = p0
        elif l == 1:
            pl = p1
        else:
            pl = ((2 * l - 1) * x * p1 - (l - 1) * p0) / l
            p0, p1 = p1, pl
        if l in lset:
            k += (2 * l + 1) * pl
    return k / (4 * pi)


def kernel_S3(ls, theta):
    s = np.sin(theta)
    k = np.zeros_like(theta)
    for l in ls:
        k += (l + 1) * np.sin((l + 1) * theta)
    return k / (2 * pi ** 2) / s


def l1_normalized(m, ls, npts_per_osc=60):
    lmax = max(ls)
    n = int(npts_per_osc * (lmax + 2)) + 2000
    # midpoint rule on (0, pi), avoids the endpoints
    theta = (np.arange(n) + 0.5) * pi / n
    if m == 2:
        k = kernel_S2(ls, theta)
        k0 = sum(2 * l + 1 for l in ls) / (4 * pi)
    else:
        k = kernel_S3(ls, theta)
        k0 = sum((l + 1) ** 2 for l in ls) / (2 * pi ** 2)
    integral = np.sum(np.abs(k) * np.sin(theta) ** (m - 1)) * (pi / n)
    return area(m) * area(m - 1) * integral / k0


def main():
    print("iint |K~_T| dV dV on round S^m (V = v0), direct addition-theorem sums")
    for m in (2, 3):
        omega_m = pi ** (m / 2) / gamma(m / 2 + 1)
        for alpha, v0 in ((0.0, 0.0), (0.5, 0.0), (0.9, 0.0), (0.0, -5.0), (0.5, 7.0)):
            kW = (2 * pi) ** (-m) * omega_m * (1 - alpha ** m)
            cV2 = area(m) ** 1.5 * (8 / kW) ** 0.5
            print(f" m={m} alpha={alpha} v0={v0}:  (V2) constant vol^1.5 (8/k_W)^0.5 = {cV2:.1f}")
            for T in (16, 32, 64, 128, 256, 512):
                ls = band(m, T, alpha, v0)
                I = l1_normalized(m, ls)
                print(f"   T={T:4d}  #l={len(ls):4d}  T^(m/2) I = {T ** (m / 2) * I:8.3f}   "
                      f"T^((m+1)/2) I = {T ** ((m + 1) / 2) * I:9.2f}   T^m I = {T ** m * I:10.1f}")
        print(f" m={m} NEGATIVE CONTROL: monochromatic band {{l = l_1}}")
        for T in (16, 32, 64, 128, 256, 512):
            ls = band(m, T, 0.0, 0.0, mono=True)
            I = l1_normalized(m, ls)
            print(f"   T={T:4d}  l={ls[0]:4d}  T^((m-1)/2) I = {T ** ((m - 1) / 2) * I:8.4f}   "
                  f"T^((m+1)/2) I = {T ** ((m + 1) / 2) * I:10.2f}")


if __name__ == "__main__":
    main()
