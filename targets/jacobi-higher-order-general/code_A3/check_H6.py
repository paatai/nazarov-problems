# Curated by Paata Ivanisvili
# Checks for Lemma 4 of constructor_A3.md (evidence only): (1) the integration by parts identities for K_1, K_2, the
# decomposition of the part with four derivatives, R_0 >= 0 and the bound for |10.8 rho q' + 1.6 q^2 conj(q')|^2, for random
# trigonometric polynomials; (2) H_6(q) against (128/pi) int lambda^6 log|a(lambda)| d lambda for the system
# A' = q e^{2i lambda x} B, B' = conj(q) e^{-2i lambda x} A (transmission coefficient a), for two rapidly decreasing profiles.
import numpy as np
def ders(q, L):
    k = 2 * np.pi * np.fft.fftfreq(len(q), L / len(q)); Q = np.fft.fft(q); return [np.fft.ifft((1j * k) ** j * Q) for j in range(4)]
def parts(q, L):
    h = L / len(q); q0, q1, q2, q3 = ders(q, L); rho = np.abs(q0) ** 2; p = np.conj(q0) * q1; I = lambda f: np.sum(f) * h
    T = I(np.abs(q3) ** 2); E1 = I(rho * np.abs(q2) ** 2); E2 = I(np.abs(q1) ** 4)
    E3 = I((np.conj(q0) * np.conj(q2) * q1 ** 2).real); E5 = I((np.conj(q0) ** 2 * q2 ** 2).real)
    K1 = I(rho * (q3 * np.conj(q1)).real); K2 = I((q3 * np.conj(q0) ** 2 * q1).real)
    R0 = I(1.2 * rho * np.abs(q2) ** 2 + 0.4 * (np.conj(q0) ** 2 * q2 ** 2).real + 2.2 * (np.conj(q0) * np.conj(q2) * q1 ** 2).real + 2 * np.abs(q1) ** 4)
    S0 = I(rho * (70 * p.real ** 2 + 30 * p.imag ** 2)); Y2 = I(rho * (12.4 ** 2 * p.real ** 2 + 9.2 ** 2 * p.imag ** 2)); P = I(rho ** 4)
    quart = 12 * E1 - 5 * E2 + 6 * E3 + 2 * E5
    return dict(T=T, E1=E1, E2=E2, E3=E3, E5=E5, K1=K1, K2=K2, R0=R0, S0=S0, Y2=Y2, P=P, quart=quart, H6=T + quart + S0 + 5 * P)
rng = np.random.default_rng(4); L = 2 * np.pi; N = 1024; x = L / N * np.arange(N); worst = np.zeros(4); rmin = np.inf
for _ in range(20):
    K = 10; c = (rng.normal(size=2 * K + 1) + 1j * rng.normal(size=2 * K + 1)) / (1 + np.abs(np.arange(-K, K + 1))) ** 1.5 * rng.uniform(0.2, 2)
    d = parts(np.exp(1j * np.outer(x, np.arange(-K, K + 1))) @ c, L); sc = d["E1"] + d["E2"] + d["S0"]
    worst = np.maximum(worst, [abs(d["K1"] + d["E1"] - 0.5 * d["E2"] + 0.5 * d["E3"]) / sc, abs(d["K2"] - d["E2"] - d["E3"] + d["E5"]) / sc,
                               abs(d["quart"] + 10.8 * d["K1"] + 1.6 * d["K2"] - d["R0"]) / sc, d["Y2"] / d["S0"]])
    rmin = min(rmin, d["R0"] / sc, (d["H6"] - 0.16 * (d["T"] + d["P"])) / (d["T"] + d["P"]))
print(f"identities (relative errors): K1 {worst[0]:.1e}, K2 {worst[1]:.1e}, quartic part {worst[2]:.1e}; max |10.8 rho q' + 1.6 q^2 q'^*|^2 / S0 = {worst[3]:.4f} (bound 2.8214)")
print(f"min over samples of R0 and of H6 - 0.16(|q'''|^2+|q|^8), relative: {rmin:.4f} (>= 0)")
L = 24.0; N = 12000; x = -L / 2 + L / N * np.arange(N); h = L / N; lam = np.linspace(-26, 26, 5201)
for name, f in (("1.3 exp(-x^2)(1+0.6ix-0.3x^2)e^{0.8ix}", lambda y: 1.3 * np.exp(-y ** 2) * (1 + 0.6j * y - 0.3 * y ** 2) * np.exp(0.8j * y)),
                ("1.1 exp(-x^2/2)(x+0.4i)", lambda y: 1.1 * np.exp(-y ** 2 / 2) * (y + 0.4j))):
    A, B = np.ones(len(lam), complex), np.zeros(len(lam), complex)
    for xm in x + h / 2:                                  # midpoint rule, exact exponential of the frozen matrix
        w = f(xm) * np.exp(2j * lam * xm); c, sh = np.cosh(abs(f(xm)) * h), np.sinh(abs(f(xm)) * h) / max(abs(f(xm)), 1e-300)
        A, B = c * A + sh * w * B, c * B + sh * np.conj(w) * A
    tr = 128 / np.pi * np.sum(lam ** 6 * np.log(np.abs(A))) * (lam[1] - lam[0])
    print(f"q = {name}: H_6 = {parts(f(x), L)['H6']:.5f}, trace formula {tr:.5f}")
