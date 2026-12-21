"""Evidence-only sanity check of L2/L4 (m = 1) for a real metric on O(1) -> CP^1 that is far from Fubini-Study.

h_t = h_FS exp(-t psi), psi(z) = exp(-|z|^2) (smooth on CP^1, flat at infinity), t = 0.5.
In s = |z|^2:  Laplacian(psi) = 4 (s-1) e^{-s},  omega_t / omega_FS = 1 + t (s-1)(1+s)^2 e^{-s} >= 1/2 for t = 0.5.
The metric is rotation invariant, so the monomials are orthogonal and a standard real Gaussian section is
P(z) = sum_k c_k z^k with independent c_k ~ N(0, 1/G_kk),
G_kk = int_0^inf s^k (1+s)^{-d} exp(-d t psi) [ (1+s)^{-2} + t (s-1) e^{-s} ] ds.
On RP^1 = {[cos phi : sin phi]}, the value in a real unit frame is a positive multiple of
g(phi) = sum_k c_k sin^k(phi) cos^{d-k}(phi) exp(-d t psi(tan^2 phi)/2), and the g-length element is
sqrt(omega_t/omega_FS)(tan^2 phi) d phi (g = pi g_omega; for t = 0 the length of RP^1 is pi).
Predictions: E N_d ~ length_g(RP^1) sqrt(d) / pi (L2 with nu_BF = 1/pi), and for even d,
-log P{N_d = 0} is of order sqrt(d) (L1 upper bound on the probability, L3 lower bound).
Zeros are counted as sign changes on a fine grid in phi (close pairs can be missed: slight undercount).
"""

import sys
import numpy as np

T_PERT = 0.5


def log_gram_diag(d, t, n_u=200001):
    u = np.linspace(-60.0, 60.0, n_u)
    s = np.exp(u)
    w = (1.0 + s) ** (-2) + t * (s - 1.0) * np.exp(-s)
    base = u - d * np.log1p(s) - d * t * np.exp(-s) + np.log(w)      # ds = e^u du
    out = np.empty(d + 1)
    du = u[1] - u[0]
    for k in range(d + 1):
        e = base + k * u
        mx = e.max()
        out[k] = mx + np.log(np.sum(np.exp(e - mx)) * du)
    return out


def g_length(t, n=400001):
    phi = np.linspace(-0.5 * np.pi, 0.5 * np.pi, n)
    s = np.tan(phi[1:-1]) ** 2
    ratio = 1.0 + t * (s - 1.0) * (1.0 + s) ** 2 * np.exp(-s)
    return np.trapezoid(np.sqrt(ratio), phi[1:-1])


def basis(d, t, M):
    phi = np.linspace(-0.5 * np.pi, 0.5 * np.pi, M)
    lg = log_gram_diag(d, t)
    with np.errstate(divide="ignore"):
        ls = np.log(np.abs(np.sin(phi)))
        lc = np.log(np.abs(np.cos(phi)))
    psi = np.exp(-np.tan(phi) ** 2)
    k = np.arange(d + 1)
    with np.errstate(invalid="ignore"):
        Ls = np.where(k[None, :] == 0, 0.0, ls[:, None] * k[None, :])
        Lc = np.where(k[None, :] == d, 0.0, lc[:, None] * (d - k)[None, :])
    L = Ls + Lc - 0.5 * lg[None, :] - 0.5 * d * t * psi[:, None]
    sgn = np.sign(np.sin(phi))[:, None] ** k[None, :]
    B = sgn * np.exp(L)
    B[0, :] = 0.0
    B[0, d] = (-1.0) ** d * np.exp(-0.5 * lg[d])     # phi = -pi/2: only k = d survives
    B[-1, :] = 0.0
    B[-1, d] = np.exp(-0.5 * lg[d])                  # phi = +pi/2
    return B


def count_zeros(B, n, rng, batch=2000):
    d1 = B.shape[1]
    counts = []
    done = 0
    while done < n:
        b = min(batch, n - done)
        C = rng.standard_normal((d1, b))
        G = B @ C
        sc = np.sum(np.signbit(G[1:, :]) != np.signbit(G[:-1, :]), axis=0)
        counts.append(sc)
        done += b
    return np.concatenate(counts)


def main():
    rng = np.random.default_rng(20261221)
    print("Part 1: mean number of real zeros, E N_d vs length_g(RP^1) sqrt(d)/pi")
    for t in (0.0, T_PERT):
        Lg = g_length(t)
        print(f"  t = {t}: length_g(RP^1) = {Lg:.6f}  (pi = {np.pi:.6f})")
        for d in (16, 64, 256, 1024):
            M = 12000
            B = basis(d, t, M)
            N = count_zeros(B, 4000, rng)
            pred = Lg * np.sqrt(d) / np.pi
            se = N.std(ddof=1) / np.sqrt(len(N))
            print(f"    d = {d:5d}: mean N_d = {N.mean():9.4f} +- {se:.4f}   prediction {pred:9.4f}   ratio {N.mean()/pred:.4f}   Var/sqrt(d) = {N.var(ddof=1)/np.sqrt(d):.3f}")
        sys.stdout.flush()
    print("Part 2: persistence P{N_d = 0} for even d (L1 + L3 predict -log P of order sqrt(d))")
    for t in (0.0, T_PERT):
        print(f"  t = {t}:")
        for d in (4, 16, 36, 64, 100):
            M = 3000
            B = basis(d, t, M)
            n = 200000
            N = count_zeros(B, n, rng, batch=5000)
            p = np.mean(N == 0)
            lp = -np.log(p) if p > 0 else float("inf")
            print(f"    d = {d:4d}: P(N_d = 0) = {p:.3e}  ({np.sum(N == 0)} of {n})   -log P / sqrt(d) = {lp/np.sqrt(d):.3f}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
