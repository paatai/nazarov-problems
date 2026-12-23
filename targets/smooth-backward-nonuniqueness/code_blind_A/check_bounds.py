"""
Curated by Paata Ivanisvili

Sanity checks for blind_reconstruction_A.md (evidence only, the proof does not use them).

Evaluates, with the parameters of the text, the exact closed formulas for
    log ||B_k(z)||,  log ||B~_k(z)||
on complex discs of radius w_k/2 around the points of the switching windows and compares them with
the claimed bound  -(3/20) eps N_k w_k .  Also prints the size of the correction Q and of e.
"""
import numpy as np


def run(eps, N0, kmax):
    th = 3 * eps / 5
    k = np.arange(kmax + 2)
    N = N0 * (1 + th) ** k
    n = np.ceil(N / (k + 1.0) ** 2)
    tau = np.pi * n / (2 * eps * N)
    alpha = np.pi / (2 * tau)
    w = np.minimum(tau[:-1], tau[1:]) / 100
    worst = -np.inf
    worst_t = -np.inf
    phi = np.linspace(0, 2 * np.pi, 41)
    for j in range(kmax):
        W = w[j]
        r = np.linspace(-2 * W, -W, 41)
        for rho in (0.0, 0.25, 0.5):
            z = (r[:, None] + rho * W * np.exp(1j * phi)[None, :]).ravel()
            x, yy = z.real, z.imag
            # on-window: block j is dominant, block j+1 is switched on
            num = 0.5 * n[j + 1] * np.log(np.cosh(2 * alpha[j + 1] * yy) + 0.6 * np.sin(2 * alpha[j + 1] * x))
            den = n[j] * np.log(np.abs(np.cos(alpha[j] * z) - 0.6 * np.sin(alpha[j] * z)))
            val = -(N[j + 1] - N[j]) * x + num - den
            worst = max(worst, np.max(val / (0.15 * eps * N[j] * W)))
            # off-window: block j+1 is dominant, block j is switched off
            z2 = -z
            x, yy = z2.real, z2.imag
            num = 0.5 * n[j] * np.log(np.cosh(2 * alpha[j] * yy) - 0.6 * np.sin(2 * alpha[j] * x))
            den = n[j + 1] * np.log(np.abs(np.cos(alpha[j + 1] * z2) + 0.6 * np.sin(alpha[j + 1] * z2)))
            val = (N[j + 1] - N[j]) * x + num - den
            worst_t = max(worst_t, np.max(val / (0.15 * eps * N[j] * W)))
    gain = 0.15 * eps * N[:-1] * w
    Qb = -gain - np.log(N[:-1] * w)
    print(f"eps={eps:<6} N0={N0:<9g} t_*~{tau.sum():.3f}  max log|B|/bound: on {worst:.3f}, off {worst_t:.3f} (must be <= -1);"
          f"  max over k of log(e^-gain/(N w)) = {Qb.max():.2f},  smallest gain = {gain.min():.3g}")


if __name__ == "__main__":
    for eps in (1 / 8, 0.05, 0.01):
        for N0 in (1e2, 1e5, 1e8):
            run(eps, N0, int(40 / eps))
