"""R8: L^infty Bernstein constant on P^n_k.

By translation invariance and averaging over coordinate permutations (both preserve degree and the sup norm and commute
with Delta), sup{||Delta g||_inf/||g||_inf : g in P^n_k} = (n/2) M(n,k), where
    M(n,k) = max{ G(0) - G(1) : deg G <= k, |G(j)| <= 1 for j = 0..n }   (G = profile of g in the Hamming weight).
This script solves the LP (Chebyshev basis in u = 1 - 2j/n) and compares with:
  * the stretched Chebyshev construction G(x) = T_k(1 - 2x/lam), lam = max(n, 2/(1-cos(pi/k))), which gives
    G(0) = 1 and G(1) = cos(k*arccos(1-2/lam));
  * the threshold kstar(n) = pi/(2*arcsin(n^{-1/2})) above which M = 2 (sup = n exactly).
Run: OMP_NUM_THREADS=1 nice -n 10 python3 r8_linf_bernstein_lp.py > r8_linf_bernstein_lp.txt
"""
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.optimize import linprog


def M_lp(n, k):
    j = np.arange(n + 1)
    u = 1.0 - 2.0 * j / n
    V = C.chebvander(u, k)  # (n+1) x (k+1)
    c = -(V[0] - V[1])  # maximize G(0)-G(1)
    A = np.vstack([V, -V])
    b = np.ones(2 * (n + 1))
    res = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * (k + 1), method="highs")
    assert res.status == 0, res.message
    return -res.fun


def M_cheb(n, k):
    lam = max(n, 2.0 / (1.0 - np.cos(np.pi / k)))
    return 1.0 - np.cos(k * np.arccos(1.0 - 2.0 / lam))


def kstar(n):
    return np.pi / (2.0 * np.arcsin(1.0 / np.sqrt(n)))


def main():
    print("R8 LP: B(n,k) = sup ||Delta g||_inf/||g||_inf over P^n_k equals (n/2)*M(n,k)")
    print("columns: n k kstar (pi/2)sqrt(n) | n-B_LP  n-B_cheb  [deficit from n]")
    for n in [25, 64, 100, 200, 400, 800, 1600]:
        ks = kstar(n)
        k0 = int(np.floor(ks))
        for k in range(max(1, k0 - 3), k0 + 3):
            mlp = M_lp(n, k)
            mch = M_cheb(n, k)
            print(f"{n:5d} {k:3d} {ks:8.4f} {np.pi/2*np.sqrt(n):8.4f} | {n - n/2*mlp:10.6f} {n - n/2*mch:10.6f}")
        print()
    print("Smallest k with M(n,k) >= 2 - 1e-9 (LP) versus ceil(kstar):")
    for n in [16, 25, 36, 49, 64, 100, 144, 225, 400, 900]:
        ks = kstar(n)
        k = 1
        while M_lp(n, k) < 2 - 1e-9:
            k += 1
        print(f"n={n:4d}  kmin_LP={k:3d}  ceil(kstar)={int(np.ceil(ks)):3d}  kstar={ks:.4f}")
    print()
    print("Literal '(1+o(1))' reading: k = floor((pi/2) sqrt(n) (1 - n^{-1/4})), deficit n - B_LP:")
    for n in [100, 400, 1600, 3600]:
        k = int(np.floor(np.pi / 2 * np.sqrt(n) * (1 - n ** -0.25)))
        mlp = M_lp(n, k)
        print(f"n={n:5d} k={k:3d} k/((pi/2)sqrt n)={k/(np.pi/2*np.sqrt(n)):.4f}  n-B_LP={n - n/2*mlp:.4f}")


if __name__ == "__main__":
    main()
