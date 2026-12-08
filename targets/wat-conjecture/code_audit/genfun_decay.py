"""Hostile-audit numerics for constructor_A.md, Prop 5.2 and the Main Theorem (evidence only, not proof).

(1) Prop 5.2(b): sum_n c_n w^n = 1/(1 - Theta(w)), Theta(w) = w phi'(z(w)), z(w) = w phi(z(w)).
    Test map: phi = M_{0.6}(z^2 M_{0.3}(z)), an inner function with phi(0) = 0.6.
    c_n = [z^n] phi^n by DFT on |z| = r = 1 - 30/N (aliasing <= r^N/(1-r^N) since all coefficients of phi^n are <= 1);
    Taylor coefficients of 1/(1-Theta) by DFT on |w| = 0.95, with z(w) by fixed-point iteration.
(2) c_n for singular inner functions S_J(z) = exp(-sum_{j<=J} w_j (q_j + z)/(q_j - z)), q_j = exp(2 pi i j g), g = golden
    ratio, w_j = 0.5 * 2^{-j}.  S_J(0) = exp(-sum w_j) != 0; for J -> infinity the atoms are dense, the singular set is T
    (NS Cor 2.4 does not apply), and beta(zeta) = sum_j 2 w_j/|zeta - q_j|^2 is finite a.e., so the Main Theorem goes
    through Theorem 2 (E_fin of full measure).  The beta < 1 and beta > 1 regions both have positive measure.
    For fixed n, |c_n(S_J) - c_n(S_inf)| <= n * ||S_J - S_inf||_{H^2} <= n * sqrt(2 tau_J), tau_J = sum_{j>J} w_j.

Run: OMP_NUM_THREADS=1 python3 genfun_decay.py
"""
import numpy as np

TWO_PI = 2 * np.pi


def Ms(s, w):
    return (s - w) / (1 - s * w)


def phi1(z):
    return Ms(0.6, z * z * Ms(0.3, z))


def dphi1(z, h=1e-6):
    return (phi1(z + h) - phi1(z - h)) / (2 * h)


def coeffs_diag(phi_vals, t, r, ns):
    e = np.exp(-1j * t)
    g = phi_vals * e
    out = {}
    for n in ns:
        out[n] = np.mean(g ** n) * r ** (-n)
    return out


def part1():
    print("== (1) Prop 5.2(b): generating function identity ==")
    N = 1 << 14
    r = 1 - 30 / N
    t = np.arange(N) * TWO_PI / N
    ns = list(range(1, 81))
    cn = coeffs_diag(phi1(r * np.exp(1j * t)), t, r, ns)
    rho = 0.95
    M = 1 << 12
    tw = np.arange(M) * TWO_PI / M
    w = rho * np.exp(1j * tw)
    z = np.zeros_like(w)
    for _ in range(400):
        z = w * phi1(z)
    resid = np.max(np.abs(z - w * phi1(z)))
    Theta = w * dphi1(z)
    gen = 1 / (1 - Theta)
    a = np.fft.fft(gen) / M
    an = {n: a[n] * rho ** (-n) for n in ns}
    err = max(abs(an[n] - cn[n]) for n in ns)
    print(f"  fixed-point residual {resid:.1e}; max|Theta| on |w|=0.95: {np.abs(Theta).max():.4f} (<1 predicted)")
    print(f"  max_n<=80 |[w^n] 1/(1-Theta) - c_n| = {err:.2e};  c_1..c_5 = " +
          " ".join(f"{cn[n].real:+.4f}{cn[n].imag:+.4f}i" for n in range(1, 6)))
    print(f"  |c_n| at n=20,40,80: {abs(cn[20]):.3e} {abs(cn[40]):.3e} {abs(cn[80]):.3e}")


def part2():
    print("== (2) singular inner functions with many atoms, phi(0) != 0 ==")
    g = (np.sqrt(5) - 1) / 2
    N = 1 << 20
    r = 1 - 30 / N
    t = np.arange(N) * TWO_PI / N
    z = r * np.exp(1j * t)
    ns = [8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768]
    ns = [n for n in ns if n <= N // 30]
    for J in (5, 10, 20, 40):
        js = np.arange(1, J + 1)
        q = np.exp(2j * np.pi * js * g)
        wj = 0.5 * 2.0 ** (-js)
        expo = np.zeros(N, dtype=complex)
        for qq, ww in zip(q, wj):
            expo -= ww * (qq + z) / (qq - z)
        S = np.exp(expo)
        cn = coeffs_diag(S, t, r, ns)
        tauJ = 0.5 * 2.0 ** (-J)
        # beta on a fine grid of the circle (finite-atom formula), fraction of circle with beta < 1
        tt = np.linspace(0, TWO_PI, 1 << 16, endpoint=False)
        zz = np.exp(1j * tt)
        beta = np.zeros_like(tt)
        for qq, ww in zip(q, wj):
            beta += 2 * ww / np.abs(zz - qq) ** 2
        frac = np.mean(beta < 1)
        print(f"  J={J:2d} S(0)={np.exp(-wj.sum()):.4f} frac(beta<1)={frac:.3f} tail bound n*sqrt(2 tau_J) at n=1024: "
              f"{1024 * np.sqrt(2 * tauJ):.1e} | " + " ".join(f"n={n}:{abs(cn[n]):.2e}" for n in ns))


if __name__ == "__main__":
    part1()
    part2()
