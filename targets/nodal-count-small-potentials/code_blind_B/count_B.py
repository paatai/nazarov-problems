"""Number of nodal domains of ALL eigenfunctions of Pi_n V_0 Pi_n (or of a sample) for the potentials of
Theorem B, K_{V_0} = (1 - z3^(2N)) cos(2 phi). Illustration only.
Usage: python3 count_B.py n N [step] [points per n]
For N = 1 the potential is a quadratic form (separable, nodal lines cross): plain pixel connectivity.
For N > 1 near-crossings are resolved by the bilinear saddle value.
Domains on which |phi| < 1e-8 max|phi| everywhere are not counted (rounding errors in the shadow)."""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
import nodal_tools as nt
from potentials_B import cluster_matrix


def main(n, N, step=1, ppn=12):
    nth = ppn * n
    nph = 2 * nth
    th = (np.arange(nth) + 0.5) * np.pi / nth
    P = nt.legendre_table(n, th, n)
    res = []
    for parity in (0, 1):
        for trig in ("cos", "sin"):
            ms, al, be = cluster_matrix(n, N, parity, trig)
            w, U = eigh_tridiagonal(al, be)
            for i in range(0, len(w), step):
                if w[i] < 0:                      # rotation by 90 degrees maps E to -E
                    continue
                v = nt.eigvec(al, be, w[i], U[:, i])
                if np.abs(np.abs(v) - np.abs(U[:, i])).max() > 1e-6:
                    v = U[:, i]
                coef = np.zeros((nth, nph // 2 + 1), dtype=complex)
                F = (P[ms] * v[:, None]).T
                coef[:, ms] = (F if trig == "cos" else -1j * F) * nph / 2
                if ms[0] == 0:
                    coef[:, 0] *= np.sqrt(2)
                phi = np.fft.irfft(coef, n=nph, axis=1)
                D, Ds = nt.count(phi, saddle_rule=(N > 1))
                res.append((w[i], Ds / n**2))
    res = np.array(sorted(res))
    q = np.quantile(res[:, 1], [0.1, 0.25, 0.5, 0.75, 0.9, 1.0])
    print(f"n={n} N={N} eigenfunctions={len(res)}  D/n^2 quantiles 10/25/50/75/90/100%: "
          + " ".join(f"{a:.4f}" for a in q))
    for d in (0.01, 0.02, 0.05, 0.1):
        print(f"   fraction with D <= {d} n^2: {np.mean(res[:, 1] <= d):.3f}", end="")
    print()
    k = max(1, len(res) // 10)
    print("   mean D/n^2 in ten bins of E:", " ".join(f"{b[:,0].mean():.2f}:{b[:,1].mean():.4f}" for b in
                                                     (res[j:j + k] for j in range(0, len(res) - k + 1, k))), flush=True)


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:]]
    main(*a)
