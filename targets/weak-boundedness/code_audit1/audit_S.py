"""Hostile audit 1: numerical checks for Example S (constructor_A.md section 4). Evidence only, not proof.

(1) Lemma 4.1 (periodisation) for a random 2^-j-periodic step function.
(2) Lemma 4.2 with M = 6 (the lemma's hypothesis M >= 6), k = 3: per-scale terms of B(chi_G,chi_G) and B(1_I,chi_G)
    versus the predicted main terms (4/pi)E[m_i 1{S'_i=0}] and (2/pi)P(S'_i=0).
(3) Lemma 4.3(a),(c) on random intervals and truncations.
Grid: midpoint grid on I = [-1/2,1/2) with h = 2^-P; convolutions by FFT with zero padding.
"""
import itertools
import numpy as np

P = 23
n = 2 ** P
h = 1.0 / n
t = -0.5 + (np.arange(n) + 0.5) * h

def make_g(hs=1e-5):
    s = np.arange(0.0, 2.0 + hs, hs)
    wg = np.arange(-0.125, 0.125 + hs / 2, hs)
    w = np.zeros_like(wg)
    m = np.abs(wg) < 0.12
    w[m] = np.exp(-1.0 / (1 - (wg[m] / 0.12) ** 2))
    w /= w.sum() * hs
    ind = ((s >= 0.75) & (s < 1.75)).astype(float)
    g = np.convolve(ind, w, mode="same") * hs
    return s, g

SG, GG = make_g()

def theta_kernel(j, eps=0.0):
    L = int(np.ceil(2.0 ** (1 - j) / h)) + 1
    offs = np.arange(-L, L + 1) * h
    th = 2.0 ** j * np.interp(np.abs(offs) * 2.0 ** j, SG, GG, right=0.0)
    th[np.abs(offs) <= eps] = 0.0
    return th

def conv(f, th):
    m = len(f) + len(th) - 1
    N = 1 << int(np.ceil(np.log2(m)))
    out = np.fft.irfft(np.fft.rfft(f, N) * np.fft.rfft(th, N), N)[:m]
    L = (len(th) - 1) // 2
    return out[L:L + len(f)] * h

def digit_sign(pos):
    f = np.mod(t * 2.0 ** pos, 1.0)
    q = np.floor(f * 4).astype(int)
    return np.where((q == 0) | (q == 3), 1.0, -1.0)

def check_periodisation():
    rng = np.random.default_rng(1)
    j = 9
    per = 2.0 ** (-j)
    vals = rng.uniform(0, 1, 7)
    idx = np.floor(np.mod(t, per) / per * 7).astype(int)
    Pf = vals[idx]
    c = conv(Pf, theta_kernel(j))
    mid = c[n // 8: 7 * n // 8]
    print(f"(1) periodisation: theta*P in [{mid.min():.6f},{mid.max():.6f}], 2*mean(P) = {2*Pf.mean():.6f}")

def check_lemma42(M=6, k=3):
    s = [digit_sign(M * i) for i in range(1, k + 1)]
    S = sum(s)
    chiG = (S > 0).astype(float)
    one = np.ones(n)
    tot1 = tot2 = 0.0
    for i in range(1, k + 1):
        j = M * i
        th = theta_kernel(j)
        ci = np.cos(2 * np.pi * 2.0 ** j * t)
        cG = conv(chiG, th)
        c1 = conv(one, th)
        T = np.sum(ci * chiG * cG) * h
        b1 = (np.sum(ci * chiG * c1) + np.sum(ci * one * cG)) * h
        # predictions
        pred1 = 0.0
        pS = 0.0
        for sig in itertools.product((1, -1), repeat=k):
            x = sum(sig[:i - 1])
            Sp = sum(sig) - sig[i - 1]
            if Sp != 0:
                continue
            pS += 2.0 ** (-k) * 2  # s_i free: both values of s_i counted below -> correct by /2
            rest = [sum(r) for r in itertools.product((1, -1), repeat=k - i + 1)]
            mi = np.mean([1.0 if x + r > 0 else 0.0 for r in rest])
            pred1 += mi * 2.0 ** (-k)
        pS /= 2
        # pred1 sums over both s_i values: E[m_i 1{S'_i=0}] = pred1
        print(f"(2) M={M},k={k}, scale i={i}: 2T_i={2*T:.5f} pred (4/pi)E[m_i1(S'=0)]={4/np.pi*pred1:.5f};"
              f"  B(1_I,chiG)_i={b1:.5f} pred (2/pi)P(S'=0)={2/np.pi*pS:.5f}")
        tot1 += 2 * T
        tot2 += b1
    bound1 = np.sqrt(k) / (2 * np.sqrt(2) * np.pi) - k * (8 * np.pi + 256) * 2.0 ** (-M)
    bound2 = np.sqrt(2) / np.pi * np.sqrt(k) - k * (8 * np.pi + 144) * 2.0 ** (-M)
    print(f"    B(chiG,chiG)={tot1:.5f} (lemma lower bound {bound1:.4f}); B(1_I,chiG)={tot2:.5f} (lower bound {bound2:.4f})")
    return chiG

def Beps(f, fp, M, k, eps):
    tot = 0.0
    for i in range(1, k + 1):
        j = M * i
        th = theta_kernel(j, eps)
        ci = np.cos(2 * np.pi * 2.0 ** j * t)
        tot += (np.sum(ci * fp * conv(f, th)) + np.sum(ci * f * conv(fp, th))) * h
    return tot

def check_lemma43(M=6, k=3, trials=12):
    rng = np.random.default_rng(2)
    worst_a = worst_c = 0.0
    for _ in range(trials):
        L = 10 ** rng.uniform(-5.5, -0.05)
        c0 = rng.uniform(-0.5 + L / 2, 0.5 - L / 2)
        J = ((t >= c0 - L / 2) & (t <= c0 + L / 2)).astype(float)
        eps = rng.choice([0.0, 10 ** rng.uniform(-6, -2)])
        ra = abs(Beps(J, J, M, k, eps)) / max(J.sum() * h, h)
        worst_a = max(worst_a, ra)
        # (c): F = middle interval, E = two adjacent intervals
        Fm = ((t >= c0 - L / 4) & (t <= c0 + L / 4)).astype(float)
        E = J - Fm
        rc = abs(Beps(E, Fm, M, k, eps)) / max(J.sum() * h, h)
        worst_c = max(worst_c, rc)
    print(f"(3) Lemma 4.3: max |B(1_J,1_J)|/|J| = {worst_a:.3f} (claimed <= 37); "
          f"max |B(1_E,1_F)|/l = {worst_c:.3f} (claimed <= 66)")

if __name__ == "__main__":
    check_periodisation()
    check_lemma42()
    check_lemma43()
