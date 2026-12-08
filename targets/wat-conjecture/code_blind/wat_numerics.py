"""Evidence-only numerics for the blind reconstruction (wat-conjecture).

1. Coefficients b_n(k) = [z^(n-k)] phi(z)^n via a Cauchy integral on |z| = r = 1 - 1/n with an N-point FFT.
   Since |[z^l] phi^n| <= ||phi^n||_inf <= 1, the aliasing error is at most r^N / (1 - r^N) (rigorous, independent of
   how wild phi is); with N = 32 n this is about e^{-32}. Only floating-point error remains.
2. Remark 6.4: for the automorphism phi(z) = (z - a)/(1 - a z) the density of psi_*(m|_{O_>}) is unbounded near
   psi(zeta_+) (inverse square-root growth), so "locally bounded density" holds only locally in the source.

Run: OMP_NUM_THREADS=1 python3 wat_numerics.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np


def automorphism(a):
    return lambda z: (z - a) / (1 - a * z), f"automorphism a={a}"


def log_singular_inner(atoms, weights):
    atoms = np.asarray(atoms, dtype=complex)
    weights = np.asarray(weights, dtype=float)

    def logphi(z):
        out = np.zeros_like(z, dtype=complex)
        for zeta, w in zip(atoms, weights):
            out -= w * (zeta + z) / (zeta - z)
        return out

    return logphi


def log_outer_arc(t1, t2, c_log=np.log(0.5)):
    """log O for the outer function with |O| = exp(c_log) on the arc {e^{it}: t1 < t < t2} and |O| = 1 elsewhere.

    Must be called on z = r * exp(2 pi i j / N), j = 0..N-1; the Herglotz series u0 + 2 sum_{n>=1} uhat(n) z^n is summed
    by an inverse FFT (the neglected tail is below |c_log| r^N / (pi (1 - r)))."""

    def logO(z):
        N = len(z)
        r = np.abs(z[0])
        n = np.arange(1, N)
        uhat = (c_log / (2 * np.pi)) * (np.exp(-1j * n * t2) - np.exp(-1j * n * t1)) / (-1j * n)
        coef = np.zeros(N, dtype=complex)
        coef[1:] = 2 * uhat * r ** n
        return c_log * (t2 - t1) / (2 * np.pi) + N * np.fft.ifft(coef)

    return logO


def beta_singular_outer(theta, atoms, weights, arc=None, c_log=np.log(0.5), quad=20000):
    """beta = zeta phi'(zeta)/phi(zeta) on E for phi = S_sigma * O_arc (sigma atomic), at e^{i theta} off the atoms/arc."""
    zeta = np.exp(1j * theta)
    b = np.zeros_like(theta)
    for z0, w in zip(atoms, weights):
        b += 2 * w / np.abs(zeta - z0) ** 2
    if arc is not None:
        t = np.linspace(arc[0], arc[1], quad, endpoint=False) + (arc[1] - arc[0]) / (2 * quad)
        xi = np.exp(1j * t)
        dm = (arc[1] - arc[0]) / (2 * np.pi * quad)
        for start in range(0, len(theta), 2000):
            zz = zeta[start:start + 2000]
            b[start:start + 2000] += 2 * abs(c_log) * dm * np.sum(1.0 / np.abs(zz[:, None] - xi[None, :]) ** 2, axis=1)
    return b


def coeffs_power(logphi_or_phi, n, ks, is_log, Nfac=32):
    r = 1.0 - 1.0 / n
    N = int(2 ** np.ceil(np.log2(Nfac * n)))
    theta = 2 * np.pi * np.arange(N) / N
    z = r * np.exp(1j * theta)
    if is_log:
        f = np.exp(n * logphi_or_phi(z))
    else:
        f = logphi_or_phi(z) ** n
    F = np.fft.fft(f) / N
    out = {}
    for k in ks:
        m = n - k
        out[k] = F[m] / r ** m
    alias = r ** N / (1 - r ** N)
    return out, alias


def beta_summary(atoms, weights, arc=None, M=200000):
    theta = 2 * np.pi * (np.arange(M) + 0.5) / M
    keep = np.ones(M, dtype=bool)
    if arc is not None:
        keep &= ~((theta > arc[0]) & (theta < arc[1]))
    b = beta_singular_outer(theta[keep], atoms, weights, arc)
    frac_lt = np.sum(b < 1) / M
    frac_gt = np.sum(b > 1) / M
    return f"on E: min beta = {b.min():.3f}, m(beta<1) = {frac_lt:.3f}, m(beta>1) = {frac_gt:.3f}"


def run_coefficients():
    rng = np.random.default_rng(12345)
    J = 64
    atoms = np.exp(2j * np.pi * rng.random(J))
    w_small = 0.2 / np.arange(1, J + 1) ** 2
    w_big = 1.0 / np.arange(1, J + 1) ** 2
    arc = (np.pi - 0.25, np.pi + 0.25)
    logS1 = log_singular_inner([1.0], [1.0])
    logS03 = log_singular_inner([1.0], [0.3])
    logS64s = log_singular_inner(atoms, w_small)
    logS64b = log_singular_inner(atoms, w_big)
    logOarc = log_outer_arc(*arc)
    logOhalf = log_outer_arc(0.5 * np.pi, 1.5 * np.pi)
    cases = [
        ("rotation omega=e^{i} (control: must NOT decay)", lambda z: np.exp(1j) * z, False, None),
        ("automorphism a=0.5", automorphism(0.5)[0], False, None),
        ("S(z)=exp(-(1+z)/(1-z))", logS1, True, beta_summary([1.0], [1.0])),
        ("singular inner, 64 random atoms, w_j=0.2/j^2", logS64s, True, beta_summary(atoms, w_small)),
        ("singular inner, 64 random atoms, w_j=1/j^2", logS64b, True, beta_summary(atoms, w_big)),
        ("non-inner exp(-0.3(1+z)/(1-z))*O, |O|=1/2 on arc of length 0.5 at -1",
         lambda z: logS03(z) + logOarc(z), True, beta_summary([1.0], [0.3], arc)),
        ("non-inner S*O, |O|=1/2 on left half circle", lambda z: logS1(z) + logOhalf(z), True,
         beta_summary([1.0], [1.0], (0.5 * np.pi, 1.5 * np.pi))),
    ]
    ns = [250, 500, 1000, 2000, 4000]
    ks = [0, 3, -3]
    lines = []
    for name, fun, is_log, summ in cases:
        lines.append(f"## {name}" + (f"   [{summ}]" if summ else ""))
        for n in ns:
            vals, alias = coeffs_power(fun, n, ks, is_log)
            s = "  ".join(f"|b_n({k})|={abs(vals[k]):.3e}" for k in ks)
            lines.append(f"n={n:5d}  {s}  sqrt(n)|b_n(0)|={np.sqrt(n) * abs(vals[0]):.3f}  alias<= {alias:.1e}")
    return lines


def run_density_automorphism(a=0.5):
    """Density of psi_*(m|_{O_>}) near psi(zeta_+) for phi(z) = (z - a)/(1 - a z)."""
    theta_p = np.arccos(a)
    M = 4_000_000
    th = np.linspace(-theta_p, theta_p, M, endpoint=False) + theta_p / M
    z = np.exp(1j * th)
    psi = np.conj(z) * (z - a) / (1 - a * z)
    Theta = np.unwrap(np.angle(psi))
    Theta_plus = Theta[-1]
    lines = [f"## Remark 6.4 check: automorphism a={a}, O_> = (-{theta_p:.4f}, {theta_p:.4f}); "
             "Theta is increasing on O_>, density of psi_* (normalized m restricted to O_>) near Theta(theta_+)"]
    dth = (2 * theta_p / M) / (2 * np.pi)
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        mask = (Theta_plus - Theta) < eps
        mass = mask.sum() * dth
        avg_density = mass / (eps / (2 * np.pi))
        lines.append(f"window Theta in (Theta_+ - {eps:.0e}, Theta_+): average density = {avg_density:9.3f}   "
                     f"avg_density*sqrt(eps) = {avg_density * np.sqrt(eps):.4f}")
    return lines


def run_laguerre_check():
    """S_w(z) = exp(-w(1+z)/(1-z)) = e^{-w} exp(-2wz/(1-z)), and exp(-xz/(1-z)) = sum_k L_k^{(-1)}(x) z^k, so
    [z^n] S_w^n = e^{-nw} L_n^{(-1)}(2nw) exactly. On the circle beta(zeta) = 2w/|1-zeta|^2 >= w/2, so O_> = T iff w > 2:
    the reconstruction predicts exponential decay for w > 2 (Remark 9.1) and power decay for w < 2."""
    import mpmath as mp

    mp.mp.dps = 60
    lines = ["## closed form [z^n] S_w^n = e^{-nw} L_n^{(-1)}(2nw)  (mpmath, 60 digits) vs FFT"]
    for w in [1.0, 1.9, 2.0, 2.1, 3.0]:
        row = []
        for n in [100, 200, 400, 800]:
            val = mp.e ** (-n * w) * mp.laguerre(n, -1, 2 * n * w)
            row.append(f"n={n}: {mp.nstr(abs(val), 4)}")
        fft_val, _ = coeffs_power(log_singular_inner([1.0], [w]), 400, [0], True)
        exact400 = mp.e ** (-400 * w) * mp.laguerre(400, -1, 800 * w)
        lines.append(f"w={w}: " + "  ".join(row) +
                     f"   |FFT - exact| at n=400: {abs(complex(fft_val[0]) - complex(exact400)):.1e}")
    return lines


if __name__ == "__main__":
    out = run_coefficients() + [""] + run_density_automorphism() + [""] + run_laguerre_check()
    print("\n".join(out))
