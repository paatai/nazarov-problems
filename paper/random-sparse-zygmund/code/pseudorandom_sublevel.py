"""B6(c): adaptive pseudorandom sets (Section 6 of constructor_B.md).

f = sum_{a in A} g_a e_a with i.i.d. standard complex Gaussian g_a; E = union of the round(mG)
grid cells (G = 2^16) with the smallest values of |f| at the cell midpoints, so mu(E) = m exactly.
Prints:  sqrt(n) * max_{0<r<n} |chi_E^(r)|  (large spectrum? Section 6 predicts O(sqrt(log n)));
         R = int_E |f|^2 / ||f||^2 = <T_E c, c>/||c||^2 for c = conj(g) (T_aa' = chi_E^(a'-a)),
         against phi(m) = 1-(1-m)(1+log(1/(1-m)));
         lambda(E, A) and lambda(arc of length m, A) for comparison.
Section 6 claim: S_tau(E) is empty for fixed tau, so the block part is mu(E) I, while
<(T_E - m I) c, c> = (R - m)||c||^2 is about -(m - m^2/2)||c||^2: the remainder is not small.

Usage: nice -n 10 timeout 600 python3 pseudorandom_sublevel.py > pseudorandom_sublevel.txt
"""
import numpy as np

from common import arcs_fhat, cells_fhat, gram, lam_min, random_A

G = 1 << 16
P = 0.6
NS = [1000, 2000, 4000, 8000]
MS = [0.25, 0.5]
SEEDS = range(3)


def main():
    print("p    n     N    seed m    | sqrt(n)max|chi^| R=int_E|f|^2/|f|^2 phi(m)   lambda(E)  lambda(arc) m-R")
    for n in NS:
        for seed in SEEDS:
            rng = np.random.default_rng(7 + 100 * seed + n)
            A, N = random_A(n, P, rng)
            g = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2)
            a = np.zeros(G, complex)
            a[A % G] = g * np.exp(1j * np.pi * A / G)
            vals = np.abs(np.fft.ifft(a) * G)
            for m in MS:
                k = int(round(m * G))
                mask = np.zeros(G, bool)
                mask[np.argpartition(vals, k)[:k]] = True
                fh = cells_fhat(mask, n)
                T = gram(A, fh)
                R = np.real(g @ T @ np.conj(g)) / np.real(np.conj(g) @ g)
                phi = 1 - (1 - m) * (1 + np.log(1 / (1 - m)))
                lam = lam_min(T)
                lam_arc = lam_min(gram(A, arcs_fhat([0.0], [m], n)))
                big = np.sqrt(n) * np.max(np.abs(fh[1:]))
                print(f"{P:<4} {n:<5} {N:<4} {seed:<4} {m:<4} | {big:<16.3f} {R:<18.4f} {phi:<8.4f} "
                      f"{lam:<10.3e} {lam_arc:<11.3e} {m - R:.4f}", flush=True)


if __name__ == "__main__":
    main()
