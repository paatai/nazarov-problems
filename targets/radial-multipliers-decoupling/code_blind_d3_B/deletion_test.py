"""Curated by Paata Ivanisvili
Random walk along a light ray (see random_walk_L2.py): effect of removing the directions |omega+e_1| <= X^{-1/2} from all packets.
E|sum_n e(-rho pi_omega(P_n))|^2 = Re[ N + 2 sum_{0<l<N} (N-l) z^l ],  z = exp(-2 pi i rho (1-cos th) - 2 pi^2 rho^2 sin^2 th), th = angle to -e_1.
Printed: expectation of the squared L^2 norm / (r_0^2 N) with and without the deletion, and the relative L^1 cost of the deletion."""
import numpy as np
rho = np.linspace(0.5, 1.5, 161)[1:-1]; dr = rho[1] - rho[0]
chi2 = np.exp(-2.0 / (1 - (2 * (rho - 1)) ** 2) + 2.0)
def val(N, th0):
    a = np.log(max(th0, 1e-3 / np.sqrt(N))); b = np.log(np.pi); m = 6000
    th = np.exp(a + (np.arange(m) + .5) / m * (b - a)); w = 2 * np.pi * np.sin(th) * th * (b - a) / m
    R, T = np.meshgrid(rho, th, indexing="ij")
    lz = -2j * np.pi * R * 2 * np.sin(T / 2) ** 2 - 2 * np.pi ** 2 * R ** 2 * np.sin(T) ** 2
    z = np.exp(lz); one = -np.expm1(lz)
    s = z / one - z * (-np.expm1(N * lz)) / (N * one ** 2)      # sum_{0<l<N} (1-l/N) z^l
    f = 1 + 2 * s.real
    return float(np.sum(chi2 * dr * np.sum(f * w, axis=1)))
print("      N     no deletion    X=2^6     X=2^10    X=2^14     (deleted part of each packet in L^1: about X^{-1}/4)")
for e in range(6, 25, 2):
    N = 2 ** e
    print(f"{N:9d}  {val(N, 0):10.4f} " + "".join(f"{val(N, 2.0 ** (-k / 2)):10.4f}" for k in (6, 10, 14)))
