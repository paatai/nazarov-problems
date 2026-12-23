"""Curated by Paata Ivanisvili
Audit A2, check 5: the complete dual function Phi = sum T_k G_k of Section 4 for sets in Z u (theta+Z) with long runs, random phases u_j.
Printed: sup |Phi| * eps/(2B);  max_j r_j |Phi^(lambda_j) - b_j| / (24 B eps)  (the proof says <= 1 for both);  B = max_k (sup|T_k|, 2^(k/2) ||T_k||_2, decay constant)."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
from common import *
def run(theta, L, q, eps, seed):
    N = 2 ** q - 1; lam = alternating(theta, L, N); r = np.arange(1, N + 1); rnd = np.random.default_rng(seed); u = np.exp(2j * np.pi * rnd.random(N)) if seed else np.exp(1j * np.pi * lam) * np.where(np.cumsum(np.r_[0, np.abs(np.diff(np.mod(lam, 1))) > 1e-6]) % 2, 1j, 1); b = u / r
    X = int(4 * lam[-1]) + 60; z, pos, f = complete(lam, 0.0, X, X); G = np.linalg.inv(np.sinc(z[:, None] - z[None, :])); M = 2 ** 14; t = -.5 + np.arange(M) / M; s = .5; ys = np.arange(-X, X) + s; Tk = []; B = 1.
    for k in range(q):
        J = np.where((r >= 2 ** k) & (r < 2 ** (k + 1)))[0]; bp = np.zeros(len(z), complex); bp[pos[J]] = b[J] / V(lam[J], k); c = G @ bp; E = V(ys, k) * (np.sinc(ys[:, None] - z[None, :]) @ c)
        A = np.zeros(M, complex); A[np.mod(np.rint(ys - s).astype(int), M)] = E; T = np.fft.fft(A * np.exp(2j * np.pi * np.fft.fftfreq(M, 1 / M) * .5)) * np.exp(-2j * np.pi * s * t); Tk.append(T)
        dec = max(y ** 2 * 2.0 ** (-1.5 * k) * np.linalg.norm((V(ys_, k) * (np.sinc(ys_[:, None] - z[None, :]) @ c))) for y in (1.0, lam[min(N - 1, 2 ** (k + 1) - 1)]) for ys_ in [np.arange(0, X // 2) + y + 1e-9]); B = max(B, np.abs(T).max(), 2 ** (k / 2) * np.sqrt(np.mean(np.abs(T) ** 2)), dec)
    H = np.zeros(M, complex); Phi = np.zeros(M, complex); lo = np.fft.fftfreq(M, 1 / M)
    for k in reversed(range(q)):
        g = np.exp(-eps * H); Phi += Tk[k] * g; v = np.fft.fft(np.abs(Tk[k]) / B); v[lo > 0] *= 2; v[lo < 0] = 0; H = H + np.fft.ifft(v)
    hat = np.array([np.mean(Phi * np.exp(2j * np.pi * l * t)) for l in lam]); h0 = np.array([np.mean(sum(Tk) * np.exp(2j * np.pi * l * t)) for l in lam])
    return B, np.abs(Phi).max() * eps / (2 * B), (r * np.abs(hat - b)).max() / (24 * B * eps), (r * np.abs(h0 - b)).max(), np.abs(sum(Tk)).max()
for theta in (.25, .45, .49):
    for L in (4, 16, 64):
        for q in (5, 7):
            for seed in (0, 1):
                B, s, e, e0, sT = run(theta, L, q, .02, seed); print("theta=%.2f L=%2d blocks=%d phases %s: B = %5.2f;  sup|Phi| eps/2B = %.3f;  error/(24 B eps) = %.4f;  without damping: error %.0e, sup|sum T_k| = %.1f" % (theta, L, q, "critical" if seed == 0 else "random  ", B, s, e, e0, sT), flush=True)
