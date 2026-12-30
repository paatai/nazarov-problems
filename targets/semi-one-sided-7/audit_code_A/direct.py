# Curated by Paata Ivanisvili
# Direct examples for Theorem A: ratio R = max_{k>=0} log|f^(-k)| / (n + int log^+|f|), n = number of k >= 1 with f^(-k) != 0.
import numpy as np, sys
N = 2**16; x = np.arange(N) / N; z = np.exp(2j * np.pi * x)

def show(name, f, tol=1e-9):
    c = np.fft.fft(f) / N                         # c[-k] = f^(-k)
    scale = np.max(np.abs(c))
    neg = np.array([c[-k] for k in range(1, N // 2)])
    n = int(np.sum(np.abs(neg) > tol * scale))
    top = max(np.log(np.abs(neg).max() + 1e-300), np.log(abs(c[0]) + 1e-300))
    I = np.maximum(np.log(np.abs(f) + 1e-300), 0).mean()
    print(f"{name:66s} n={n:5d} int log+|f|={I:8.3f}  max log|f^(-k)|={top:8.3f}  R={top/(n+I):.3f}", flush=True)

def outer(D):                                       # outer function with log|G| = D
    h = np.fft.fft(D) / N; s = np.zeros(N, complex); s[0] = h[0]; s[1:N // 2] = 2 * h[1:N // 2]
    return np.exp(np.fft.ifft(s) * N)

def smooth(D, y):
    fr = np.abs(np.fft.fftfreq(N, 1 / N)); return np.fft.ifft(np.fft.fft(D) * np.exp(-fr * y)).real

ONLY512 = len(sys.argv) > 1                         # python3 direct.py 512: only the last family with m = 512
if not ONLY512:
    for n in [1, 5, 10, 20, 40]:
        show(f"(1 - 1/z)^{n}", (1 - 1 / z)**n)
    for m in [3, 6, 10, 20]:
        f = np.ones(N, complex)
        for k in range(1, m + 1): f *= 1 - z**(-k)
        show(f"prod_(k<= {m}) (1 - z^-k)", f)
    for m in [3, 6, 10]:
        f = np.ones(N, complex)
        for i in range(m): f *= 1 - z**(-2**i)
        show(f"prod_(i<{m}) (1 - z^(-2^i))", f)
    for m, r in [(3, 3), (4, 2), (2, 6), (6, 1)]:
        f = np.ones(N, complex)
        for i in range(m): f *= (1 - z**(-4**(i + 1)))**r
        show(f"prod_(i<={m}) (1 - z^(-4^i))^{r}", f)
    for l, b in [(5, .1), (15, .1), (15, .02), (25, .02)]:
        for dg in [3, 8]:
            for shape in ["arc", "comb16"]:
                E = (x < b) if shape == "arc" else ((16 * x) % 1 < b)
                G = outer(smooth(l * E.astype(float), .001))
                # the polynomial in 1/z that makes f = p(1/z) G small is not needed; two natural choices:
                show(f"(1 - 1/z)^{dg} * outer(l={l}, |E|={b}, {shape})", (1 - 1 / z)**dg * G)
                show(f"sum_(i<={dg}) z^(-2^i) * outer(l={l}, |E|={b}, {shape})", sum(z**(-2**i) for i in range(dg + 1)) * G)
    # exp(-t z) z^{-n}: singular behaviour of the factor (1+log 1/G)^n in Lemma 2.5 of the source
    for t in [5, 10, 20]:
        for n in [int(.3 * t), int(.5 * t), t]:
            show(f"z^-{n} exp(-{t} z)", z**(-n) * np.exp(-t * z))
# functions with few negative frequencies far away: f = z^{-m} (h - Taylor coefficients of h that are not allowed)
for m in ([512] if ONLY512 else [8, 64, 512]):
    for l, b in [(10, .1), (15, .1)]:
        G = outer(smooth(l * (x < b).astype(float), .001)); c = np.fft.fft(G) / N
        for K in [[m], [m, m // 2], [m, m // 2, m // 4], list(range(m - 3, m + 1))]:
            low = sum(c[q] * z**q for q in range(0, m) if (m - q) not in K)
            show(f"z^-{m} (G - forbidden Taylor terms), G outer l={l} |E|={b}, K={K if len(K)<5 else ''}", z**(-m) * (G - low))
