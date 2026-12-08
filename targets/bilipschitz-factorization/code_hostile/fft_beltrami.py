"""Hostile audit: nonlinear sanity check of the mechanism of Theorem 5.

Solve H_zbar = mu H_z, mu = b * nu_N * chi(|z|), nu_N = conj(G_N)/G_N, G_N = (w^N-1)/(w-1),
chi = 1 on |z|<=3, smooth decay to 0 at |z|=4 (any radial cutoff equal to 1 on a disc containing the zeros and
{0,1} has the same first-order term, by Theorem 4 applied to each disc D(0,r)).
Periodic spectral method on the box [-Lb,Lb)^2: Beurling multiplier conj(xi)/xi (isometry), Neumann iteration
sigma = mu (1 + S sigma); H_z = 1 + S sigma. Report D_N(b) = log|H_z(1)| - log|H_z(0)| vs the first-order
prediction Re(b f'(0)), f'(0) = 1 - H_N - 1/N + 1/(N-1). Periodization changes H by a conformal post-composition
that is close to affine (images at distance >= 2Lb-4); estimated by comparing two box sizes. Evidence only.
"""
import sys
import numpy as np
import scipy.fft as sfft


def solve(N, b, Lb=8.0, n=2048, tol=1e-11, maxit=400):
    h = 2 * Lb / n
    x = -Lb + h * np.arange(n)
    X, Y = np.meshgrid(x, x, indexing="xy")
    Z = X + 1j * Y
    R = np.abs(Z)
    t = np.clip((R - 3.0) / 1.0, 0, 1)
    chi = np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, 0.5 * (1 + np.cos(np.pi * t))))
    G = np.zeros_like(Z)
    for j in range(N):
        G = G * Z + 1.0          # Horner for sum_{j<N} Z^j
    with np.errstate(divide="ignore", invalid="ignore"):
        nu = np.conj(G) / G
    nu[~np.isfinite(nu)] = 0.0
    mu = b * nu * chi
    del G, nu, chi, t, R
    k = 2 * np.pi * sfft.fftfreq(n, d=h)
    KX, KY = np.meshgrid(k, k, indexing="xy")
    xi = KX + 1j * KY
    with np.errstate(divide="ignore", invalid="ignore"):
        mult = np.conj(xi) / xi
    mult[0, 0] = 0.0
    del KX, KY, xi
    S = lambda f: sfft.ifft2(mult * sfft.fft2(f, workers=2), workers=2)
    sigma = mu.copy()
    for it in range(maxit):
        new = mu * (1 + S(sigma))
        err = np.max(np.abs(new - sigma))
        sigma = new
        if err < tol:
            break
    Hz = 1 + S(sigma)
    i0 = int(round((0 - (-Lb)) / h))
    i1 = int(round((1 - (-Lb)) / h))
    hz0 = Hz[i0, i0]
    hz1 = Hz[i0, i1]
    # sanity: Beltrami residual is exact by construction; report max |mu| and iterations
    return hz0, hz1, it, err


if __name__ == "__main__":
    lines = []
    Ns = [int(a) for a in sys.argv[1].split(",")] if len(sys.argv) > 1 else [4, 8, 16, 32]
    Lb = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 2048
    bs = [complex(a) for a in sys.argv[4].split(",")] if len(sys.argv) > 4 else [0.3, -0.3, 0.3j, 0.6, -0.6]
    for N in Ns:
        HN = sum(1.0 / j for j in range(1, N + 1))
        fp = 1 - HN - 1.0 / N + 1.0 / (N - 1)
        for b in bs:
            hz0, hz1, it, err = solve(N, b, Lb=Lb, n=n)
            D = np.log(abs(hz1)) - np.log(abs(hz0))
            line = (f"Lb={Lb} n={n} N={N:3d} b={b}: D=log|Hz(1)/Hz(0)|={D:+.4f}  first-order Re(b f'(0))={np.real(b*fp):+.4f}"
                    f"  (f'(0)={fp:+.4f}; Hz(0)={hz0:.4f}, Hz(1)={hz1:.4f}; it={it}, err={err:.1e})")
            print(line, flush=True)
            lines.append(line)
    tag = f"_{Lb:g}_{n}_{'-'.join(map(str, Ns))}"
    with open(__file__.replace("fft_beltrami.py", f"out_fft_beltrami{tag}.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
