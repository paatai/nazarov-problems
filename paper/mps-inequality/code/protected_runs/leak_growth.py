"""Leakage of the lower-block dual T^A into a long upper block theta + [M+1, M+L], with and without cutoffs.
Theory (constructor_B.md, Thm B / F1): with cutoffs the total is <= (1/pi)(1/eps^2 + 2 log(1/eps) + 2.47) for all L;
without cutoffs it grows like (|T^A(-1)| / pi) log L.   Usage: nice -n 10 python leak_growth.py
"""
import numpy as np
from dual_check import mps_dual, coeffs_of, sinc_corr, NG

rng = np.random.default_rng(7)
eta, eps, theta, M = 0.03, 0.25, 0.5, 16
A = np.arange(1, M + 1)
u = np.exp(2j * np.pi * rng.random(M))
with open("leak_growth.txt", "w") as log:
    for label, e in (("cut", eps), ("nocut", None)):
        TA = mps_dual(A, A.astype(float), u, eta, e)
        TAc = coeffs_of(TA)
        Lmax = 2 ** 18
        X = np.abs(sinc_corr(TAc, theta, M + 1, M + Lmax))
        cums = np.cumsum(X)
        val_m1 = abs(TA[NG // 2])  # z = -1
        row = f"{label}: |T^A(-1)|={val_m1:.4f} " + " ".join(f"L={L}:{cums[L-1]:.4f}" for L in (64, 1024, 8192, 65536, Lmax))
        print(row); log.write(row + "\n")
