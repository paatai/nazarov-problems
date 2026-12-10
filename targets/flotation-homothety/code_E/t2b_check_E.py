"""Constructor E, section 4 (Proposition E.4): numerical evidence only.
(a) For the class multipliers T_c (symbol phi_c(k beta_0) on k = c mod 4) compare the true C(T)-norm
    (= L^1 norm of the periodic kernel, computed by FFT) with the Carlson bound (||phi_c|| ||phi_c'||)^(1/2)
    (norms computed by quadrature) and with the certified bound of constants_E.py.
(b) Single-frequency lower bound for the inverse: max over |k| > N_0 of 1/|m_k|.
"""
import numpy as np

xc = 3.0


def mu(c, x, lam):
    b0 = np.arcsin(lam)
    s = np.sinc(x / np.pi)
    return np.cos(b0) + (b0 / lam) * s if c == 0 else np.cos(b0) - (b0 / lam) * s


def phi(c, x, lam, kap):
    ax = np.abs(x)
    w = np.clip(2 * ax / kap - 1, 0, 1)
    v = np.clip(2 - ax / xc, 0, 1)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(w * v > 0, w * v / mu(c, x, lam), 0.0)
    return r


def l2norms(c, lam, kap):
    x = np.linspace(kap / 2, 2 * xc, 2_000_001)
    p = phi(c, x, lam, kap)
    dp = np.gradient(p, x)
    n0 = np.sqrt(2 * np.trapezoid(p ** 2, x))
    n1 = np.sqrt(2 * np.trapezoid(dp ** 2, x))
    return n0, n1


def kernel_l1(c, lam, kap):
    b0 = np.arcsin(lam)
    nmax = int(2 * xc / (4 * b0)) + 3
    M = 1 << int(np.ceil(np.log2(64 * nmax)))
    n = np.fft.fftfreq(M, 1.0 / M).astype(int)
    s = phi(c, (4 * n + c) * b0, lam, kap)
    K = np.fft.ifft(s) * M            # K(t_j) = sum_n s_n e^{i n t_j}
    return np.mean(np.abs(K))         # (1/2pi) int |K| dt = norm of g -> s*g on C(T)


if __name__ == '__main__':
    kap = 0.091
    lines = []
    for lam in [0.005, 0.0025, 0.00125]:
        for c in [0, 2]:
            n0, n1 = l2norms(c, lam, kap)
            kl1 = kernel_l1(c, lam, kap)
            lines.append("lam=%.5f c=%d: kernel L1 = %.2f, Carlson (|phi||phi'|)^1/2 = %.2f, |phi|=%.3f |phi'|=%.3f"
                         % (lam, c, kl1, np.sqrt(n0 * n1), n0, n1))
        b0 = np.arcsin(lam)
        N0 = int(np.ceil(kap / lam))
        ks = np.arange(N0 + 1, int(20 / b0))
        ks = ks[ks % 2 == 0]
        mk = np.cos(b0) + (1j ** ks).real * np.sin(ks * b0) / (ks * lam)
        lines.append("lam=%.5f: N0=%d, max_{|k|>N0} 1/|m_k| = %.1f (single-frequency lower bound for C_L)"
                     % (lam, N0, np.max(1 / np.abs(mk))))
    for s in lines:
        print(s)
    open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(lines) + "\n")
