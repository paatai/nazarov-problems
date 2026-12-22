# Curated by Paata Ivanisvili
# Independent numerical test of Proposition 6.1 (floating point, evidence only).  F = v sum_q f_q G_q on an FFT grid; Gamma = run of integers of ranks l+1..M,
# the other frequencies are y_i above and below the run.  Printed: largest r(n)|F^(n)-u_n/r(n)| on Gamma, and sum |F^(y)| over the frequencies above / below.
import numpy as np
rng = np.random.default_rng(5); eps = 1 / 64
def hat(F, y):                                         # int_I F(t) e(yt) dt from the Fourier coefficients of F
    n = np.fft.fftfreq(len(F), 1 / len(F)); c = np.fft.fft(F) / len(F); k = np.abs(c) > 1e-14; return np.sinc(np.asarray(y)[:, None] + n[None, k]) @ c[k]
def run(M, l, shift, phases, G):
    t = np.arange(G) / G; t = np.where(t >= .5, t - 1, t); r = np.arange(l + 1, M + 1); n = r - l - 1                                  # Gamma = {0,...,M-l-1}
    u = {"one": np.ones(len(r)), "random": np.exp(2j * np.pi * rng.random(len(r))), "alt": (-1.0) ** n, "sing": np.exp(1j * np.pi * n) * np.sign(np.sin(np.log(r) * 3) + .1)}[phases]
    q = np.floor(np.log2(r) + 1e-12).astype(int); f = {}
    for k in np.unique(q):
        c = np.zeros(G, complex); m = q == k; c[(-n[m]) % G] = u[m] / r[m]; f[k] = np.fft.ifft(c) * G
    ks = sorted(f); H = {}
    for k in ks:                                        # h with Re h = |f_k| and only nonnegative frequencies
        c = np.fft.fft(np.abs(f[k])) / G; c[1:G // 2] *= 2; c[G // 2:] = 0; H[k] = np.fft.ifft(c) * G
    F = sum(f[k] * np.exp(-eps * sum((H[j] for j in ks if j > k), np.zeros(G, complex))) for k in ks)
    e = np.exp(2j * np.pi * t); d = eps ** 2 / M; F = F * (1 + e) / (1 + e + d); own = np.abs(r * hat(F, n) - u).max()
    up = hat(F, n[-1] + 1 + shift + np.arange(3 * M)); lo = hat(F, -1 - shift - np.arange(l)) if l else np.zeros(1); return own, np.abs(up).sum(), np.abs(lo).sum()
for l_frac in (0, .5, .95):
    for phases in ("one", "random", "alt", "sing"):
        row = []
        for M in (32, 128, 512):
            own, up, lo = run(M, int(l_frac * M), .5, phases, 2 ** 15); row.append(f"M={M}: own {own:.3f} above {up:.2f} below {lo:.2f}")
        print(f"l={l_frac}M {phases:6s} | " + " | ".join(row), flush=True)
# The sums above grow like log M as long as log M < 1/eps (alternating phases, l = 0); the proof bounds them by C/eps.  With larger eps the saturation is visible:
for e0 in (1 / 64, .25, .5, 1.0):
    eps = e0; print("eps=%.4f, alternating phases, l=0: sum above for M=32,128,512,2048: " % eps + ", ".join("%.3f" % run(M, 0, .5, "alt", 2 ** 16)[1] for M in (32, 128, 512, 2048)), flush=True)
