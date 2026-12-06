"""The family P_N = G_N^2, G_N(s) = sum_{k<N} (k+1)^{-1/2} e(ks), of Section 5 (removable section).

P_N has positive coefficients a_n on {0,...,2N-2}, ||P_N||_{L^1(T)} = H_N and sum_n a_n/(n+1) = S_N.  For the dilated
frequencies g*{0,...,2N-2} the ranks are n+1, so W(a) = S_N, and since |P_N| = |G_N|^2,
    int_I |P_N(g t)| dt = sum_{k,l} x_k x_l sinc(g(k-l)),
    T_N(eps) = int_{eps<=|s|<=1/2} |P_N| = H_N - sum_{k,l} x_k x_l sin(2 pi (k-l) eps)/(pi (k-l))   (2 eps on the diagonal).
These Toeplitz forms are evaluated with the FFT autocorrelation of x.  For small N they are compared with direct
quadrature (core.l1norm_acc).  The bounds of Proposition 5.2 are printed next to the exact values.

usage: python3 -u hardy_family.py > hardy_family.txt
"""
import numpy as np

from core import l1norm_acc


def data(N):
    x = 1.0 / np.sqrt(np.arange(1, N + 1))
    L = 1 << int(np.ceil(np.log2(2 * N)))
    X = np.fft.rfft(x, L)
    a = np.fft.irfft(X * X, L)[: 2 * N - 1]
    c = np.fft.irfft(X * np.conj(X), L)[:N]
    S = float(np.sum(a / np.arange(1, 2 * N)))
    H = float(np.sum(x * x))
    return x, a, c, S, H


def dilated_l1(c, g):
    m = np.arange(1, len(c))
    return float(c[0] + 2 * np.sum(c[1:] * np.sinc(g * m)))


def tail(c, H, eps):
    m = np.arange(1, len(c))
    return float(H - (2 * eps * c[0] + 2 * np.sum(c[1:] * np.sin(2 * np.pi * m * eps) / (np.pi * m))))


if __name__ == "__main__":
    print("cross-check of the closed forms against quadrature (relative differences)")
    for N in [5, 20, 60]:
        x, a, c, S, H = data(N)
        n = np.arange(2 * N - 1, dtype=float)
        for g in [1.0, 1.5, 1.9]:
            q = l1norm_acc(g * n, a, per_unit=16)
            print(f"  N={N:3d} g={g:.1f}: closed {dilated_l1(c, g):.12f}  quadrature {q:.12f}  "
                  f"rel.diff {abs(q / dilated_l1(c, g) - 1):.1e}")
        eps = 0.05
        g = 2 - 2 * eps
        print(f"  N={N:3d} identity g*int = H_N + T_N(eps), eps=0.05: "
              f"{abs(g * dilated_l1(c, g) - H - tail(c, H, eps)):.1e}")
    print()
    print("consecutive integers {0,...,2N-2}: rho = H_N/S_N and the bound (1+log N)/(pi log(N+1) - 8)")
    print("        N        rho     bound   S_N - pi*log N")
    rows = {}
    for N in [10, 100, 1000, 10**4, 10**5, 10**6]:
        x, a, c, S, H = data(N)
        rows[N] = (c, S, H)
        bnd = (1 + np.log(N)) / (np.pi * np.log(N + 1) - 8) if N >= 13 else np.nan
        print(f"  {N:8d}   {H / S:.5f}   {bnd:.5f}   {S - np.pi * np.log(N):.4f}")
    print()
    print("dilated frequencies g*{0,...,2N-2}, g = 2 - 2 eps: rho_N(g), the bound"
          " [1+log N+(2/pi)cot(pi eps)]/[(2-2eps)(pi log(N+1)-8)], and T_N(eps)")
    for g in [1.5, 1.8, 1.9]:
        eps = 1 - g / 2
        line = []
        for N, (c, S, H) in rows.items():
            if N < 100:
                continue
            r = dilated_l1(c, g) / S
            bnd = (1 + np.log(N) + 2 / np.pi / np.tan(np.pi * eps)) / ((2 - 2 * eps) * (np.pi * np.log(N + 1) - 8))
            line.append(f"N={N:.0e}: {r:.4f} (<= {bnd:.4f}, T={tail(c, H, eps):.4f})")
        print(f"  g={g}: limit 1/(g pi) = {1 / (g * np.pi):.4f};  " + ";  ".join(line))
