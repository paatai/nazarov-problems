# Curated by Paata Ivanisvili
"""Numerical check of the dual function in the proof of the main theorem (constructor_A.md): evidence only, not used in the proof.

On I = [-L/2, L/2] (circle of length L): f_m = sum_{2^m <= j < 2^{m+1}} e(-lambda_j t)/j, h_m = |f_m| + i * conjugate function
(computed by FFT on the circle R/LZ), G_m = exp(-eps sum_{l>m} h_l), F = sum_m f_m G_m, test function F*phi with
phi = psi*psi, psi a smooth even bump on [-L/4, L/4], phi_hat(0) = 1.
Prints sup|F|, and min_k k*Re P_k and max_k k*|P_k - M_k| where P_k = int_I e(lambda_k t) F phi dt and
M_k = sum_j phi_hat(lambda_k - lambda_j)/j (the main term; the proof needs k*Re P_k >= 1/2 after choosing eps small).
"""
import sys
import numpy as np


def bump(s):
    out = np.zeros_like(s)
    ins = np.abs(s) < 1
    out[ins] = np.exp(-1.0 / (1 - s[ins] ** 2))
    return out


def run(lam, L=1.0, eps=0.1, logM=17):
    lam = np.asarray(lam, float) - lam[0]          # translation only changes phases, not |f|
    N = len(lam)
    M = 2 ** logM
    t = (np.arange(M) - M // 2) * (L / M)          # grid on [-L/2, L/2)
    dt = L / M
    j = np.arange(1, N + 1)
    blocks = [np.where((j >= 2 ** m) & (j < 2 ** (m + 1)))[0] for m in range(int(np.log2(N)) + 1)]
    fs = [np.exp(-2j * np.pi * np.outer(t, lam[b])) @ (1.0 / j[b]) for b in blocks]
    # analytic completion on the circle of length L: spectrum of |f_m| on frequencies s/L, keep s >= 0 (double s >= 1)
    hs = []
    for f in fs:
        c = np.fft.fft(np.abs(f)) / M
        c[1:M // 2] *= 2; c[M // 2:] = 0
        hs.append(np.fft.ifft(c) * M)
    F = np.zeros(M, complex)
    tail = np.zeros(M, complex)
    for f, h in zip(reversed(fs), reversed(hs)):
        F += f * np.exp(-eps * tail)
        tail += h
    # window phi = psi*psi with psi supported on [-L/4, L/4]
    psi = bump(4 * t / L)
    psi /= psi.sum() * dt
    phi = np.real(np.fft.ifft(np.fft.fft(np.fft.ifftshift(psi)) ** 2)) * dt
    phi = np.fft.fftshift(phi)
    # P_k and M_k
    P = np.array([np.sum(np.exp(2j * np.pi * l * t) * F * phi) * dt for l in lam])
    phihat = lambda x: np.array([np.sum(np.exp(2j * np.pi * y * t) * phi).real * dt for y in np.atleast_1d(x)])
    Mk = np.array([np.sum(phihat(lk - lam) / j) for lk in lam])
    print(f"   sup|F|={np.abs(F).max():.3f} (bound 1/(1-e^-eps)={1/(1-np.exp(-eps)):.1f});  min phi_hat on grid check: "
          f"{min(phihat(np.linspace(0, 40, 401))):.2e};  min_k k*M_k={np.min(j * Mk):.3f};  "
          f"min_k k*Re P_k={np.min(j * P.real):.3f};  max_k k*|P_k-M_k|={np.max(j * np.abs(P - Mk)):.3f}", flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    eps = float(sys.argv[2]) if len(sys.argv) > 2 else 0.1
    L = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    sets = {}
    sets['integers'] = np.arange(N, dtype=float)
    sets['dilation 1.97'] = 1.97 * np.arange(N)
    lam = [0.0]
    while len(lam) < N:
        lam.append(lam[-1] + (1.5 if (len(lam) & (len(lam) - 1)) == 0 else 1.0))
    sets['dyadic jumps 1/2'] = np.array(lam)
    sets['random gaps [1,1.5]'] = np.cumsum(np.concatenate([[0.0], rng.uniform(1, 1.5, N - 1)]))
    g = np.where(rng.random(N - 1) < 0.1, rng.uniform(1, 200, N - 1), 1.0)
    sets['clusters, big gaps'] = np.cumsum(np.concatenate([[0.0], g]))
    for name, l in sets.items():
        print(f"{name}: N={N}, eps={eps}, L={L}, span={l[-1]-l[0]:.1f}")
        run(l, L=L, eps=eps, logM=14 if l[-1] < 1000 else 16)
