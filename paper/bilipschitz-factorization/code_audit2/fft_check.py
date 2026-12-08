"""Paper audit 2: independent spectral solver for h_zbar = b nu_N chi h_z (evidence only).

Own implementation (not derived from code/beltrami_fft.py): sigma = mu (1 + B sigma) by Neumann
iteration, B the Fourier multiplier conj(xi)/xi on the periodic box [-8, 8)^2, H_z = 1 + B sigma.
Cutoffs: (A) cosine profile on 3 <= |z| <= 4 (the profile of the paper's script, for comparison with
the table of Section 9(d)); (B) a different smooth profile, 1 on |z| <= 3.5, exp-type transition to 0 at
|z| = 4; (C) the sharp indicator of D(0, 4), which is the coefficient nu_N 1_{D(0,4)} of Theorem B.
Reported: D(b) = log|H_z(1)| - log|H_z(0)|, and the symmetric difference quotient (D(b) - D(-b))/(2b)
at b = 0.02 against f'(0) = 1 - H_N + 1/(N(N-1)).
Run:  python3 fft_check.py > fft_check_output.txt   (two FFT workers)
"""
import time

import numpy as np
import scipy.fft as sfft


def cutoff(kind, r):
    if kind == "A":
        t = np.clip(r - 3.0, 0.0, 1.0)
        return 0.5 * (1 + np.cos(np.pi * t))
    if kind == "B":
        t = np.clip((r - 3.5) / 0.5, 0.0, 1.0)
        f = lambda x: np.where(x > 0, np.exp(-1.0 / np.maximum(x, 1e-300)), 0.0)
        return f(1 - t) / (f(1 - t) + f(t))
    if kind == "C":
        return (r < 4.0).astype(float)
    raise ValueError(kind)


class Beltrami:
    def __init__(self, N, kind, L=8.0, n=1024):
        h = 2 * L / n
        x = -L + h * np.arange(n)
        Z = x[None, :] + 1j * x[:, None]
        G = np.polyval(np.ones(N), Z)
        nu = np.zeros_like(Z)
        good = np.abs(G) > 0
        nu[good] = np.conj(G[good]) / G[good]
        self.nuchi = nu * cutoff(kind, np.abs(Z))
        k = 2 * np.pi * sfft.fftfreq(n, d=h)
        xi = k[None, :] + 1j * k[:, None]
        self.m = np.zeros_like(xi)
        nz = xi != 0
        self.m[nz] = np.conj(xi[nz]) / xi[nz]
        self.iy = int(round(L / h))
        self.ix0 = int(round(L / h))
        self.ix1 = int(round((1 + L) / h))
        assert abs(Z[self.iy, self.ix0]) < 1e-12 and abs(Z[self.iy, self.ix1] - 1) < 1e-12

    def B(self, f):
        return sfft.ifft2(self.m * sfft.fft2(f, workers=2), workers=2)

    def D(self, b, tol=1e-12, maxit=1000):
        mu = b * self.nuchi
        s = mu.copy()
        for it in range(maxit):
            s_new = mu * (1 + self.B(s))
            if np.max(np.abs(s_new - s)) < tol:
                s = s_new
                break
            s = s_new
        Hz = 1 + self.B(s)
        return np.log(abs(Hz[self.iy, self.ix1])) - np.log(abs(Hz[self.iy, self.ix0])), it + 1


def main():
    t0 = time.time()
    paper = {8: {0.3: -0.477, -0.3: 0.544, 0.6: -0.851, -0.6: 1.134},
             16: {0.3: -0.675, -0.3: 0.753, 0.6: -1.286, -0.6: 1.579},
             32: {0.3: -0.880, -0.3: 0.959}}
    for N, n in [(8, 1024), (16, 1024), (32, 2048)]:
        HN = sum(1.0 / j for j in range(1, N + 1))
        fp = 1 - HN + 1.0 / (N * (N - 1))
        kinds = ["A", "B", "C"] if N < 32 else ["A"]
        for kind in kinds:
            s = Beltrami(N, kind, n=n)
            dq = (s.D(0.02)[0] - s.D(-0.02)[0]) / 0.04
            dqi = (s.D(0.02j)[0] - s.D(-0.02j)[0]) / 0.04
            line = f"N={N:2d} n={n} cutoff {kind}: (D(.02)-D(-.02))/.04 = {dq:+.5f} (Re f'(0) = {fp:+.5f}); imaginary direction {dqi:+.1e};"
            vals = []
            for b in ([0.3, -0.3, 0.6, -0.6] if N < 32 else [0.3, -0.3]):
                Db, its = s.D(b)
                ref = paper[N][b] if kind == "A" else None
                vals.append(f"D({b:+.1f}) = {Db:+.4f}" + (f" [table {ref:+.3f}]" if ref is not None else ""))
            print(line)
            print("      " + ";  ".join(vals))
    print()
    print(f"runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
