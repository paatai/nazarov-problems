# Curated by Paata Ivanisvili
# Numerical search (evidence only) for the infimum of R(u) = F(u)/N(u), F(u) = 2 H(u/2),
#   F = int [u4^2/2 - (9/2)u u3^2 + 5 u2^3 + (63/4)u^2 u2^2 - (35/8)u1^4 - (105/4)u^3 u1^2 + (21/16)u^6],
#   N = int [u4^2 + u^6].
# u is a periodic function on [0,L) with n Fourier points (spectral derivatives), minimized with
# L-BFGS and the exact functional gradient. u is restricted to Fourier modes |m| <= n/7, so that all
# products of degree <= 6 are integrated exactly by the grid sums (no aliasing). R is invariant under
# u -> lam^2 u(lam t), so the box and the band limit the possible scales; several boxes are printed.
import sys
import numpy as np
from scipy.optimize import minimize

def setup(L, n):
    k = 2 * np.pi * np.fft.fftfreq(n, L / n)
    keep = np.abs(np.fft.fftfreq(n, 1 / n)) <= n // 7
    D = lambda f, m: np.fft.ifft((1j * k) ** m * np.fft.fft(f)).real
    dt = L / n
    def FN(u):
        d = [u] + [D(u, m) for m in range(1, 5)]
        u0, u1, u2, u3, u4 = d
        rho = (0.5 * u4 ** 2 - 4.5 * u0 * u3 ** 2 + 5 * u2 ** 3 + 15.75 * u0 ** 2 * u2 ** 2
               - 4.375 * u1 ** 4 - 26.25 * u0 ** 3 * u1 ** 2 + 1.3125 * u0 ** 6)
        F = rho.sum() * dt
        N = (u4 ** 2 + u0 ** 6).sum() * dt
        # partial derivatives of rho_F w.r.t. u_k
        p0 = -4.5 * u3 ** 2 + 31.5 * u0 * u2 ** 2 - 78.75 * u0 ** 2 * u1 ** 2 + 7.875 * u0 ** 5
        p1 = -17.5 * u1 ** 3 - 52.5 * u0 ** 3 * u1
        p2 = 15 * u2 ** 2 + 31.5 * u0 ** 2 * u2
        p3 = -9 * u0 * u3
        p4 = u4
        gF = p0 - D(p1, 1) + D(p2, 2) - D(p3, 3) + D(p4, 4)
        gN = 6 * u0 ** 5 + D(2 * u4, 4)
        return F, N, gF * dt, gN * dt
    P = lambda f: np.fft.ifft(np.where(keep, np.fft.fft(f), 0)).real   # projection to the band
    return FN, P

def run(L, n, starts, seed):
    FN, P = setup(L, n)
    rng = np.random.default_rng(seed)
    t = np.arange(n) * L / n
    best = (np.inf, None)
    def obj(z):
        F, N, gF, gN = FN(P(z))
        R = F / N
        return R, P((gF - R * gN) / N)
    for s in range(starts):
        kind = rng.integers(3)
        if kind == 0:      # random smooth
            c = (rng.normal(size=12) + 1j * rng.normal(size=12)) * np.exp(-0.3 * np.arange(12))
            u = sum((c[m] * np.exp(2j * np.pi * m * t / L)).real for m in range(12))
        elif kind == 1:    # a few sech^2 bumps of both signs
            u = sum(rng.normal() * 2 / np.cosh(rng.uniform(0.5, 1.5) * (t - rng.uniform(0.2, 0.8) * L)) ** 2
                    for _ in range(rng.integers(1, 5)))
        else:              # oscillating packet
            u = rng.normal() * np.exp(-((t - L / 2) / rng.uniform(2, 6)) ** 2) * np.cos(rng.uniform(0.5, 2.5) * t)
        res = minimize(obj, u, jac=True, method="L-BFGS-B", options=dict(maxiter=5000, maxcor=30, ftol=1e-15, gtol=1e-12))
        if res.fun < best[0]:
            best = (res.fun, P(res.x))
    return best

if __name__ == "__main__":
    starts = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for L, n in [(20.0, 256), (40.0, 512), (80.0, 1024)]:
        R, u = run(L, n, starts, seed=int(L))
        umax = np.abs(u).max()
        print(f"L={L:5.1f} n={n}: min F/N = {R:.6f}   sup|u| = {umax:.3f}")
        sys.stdout.flush()
