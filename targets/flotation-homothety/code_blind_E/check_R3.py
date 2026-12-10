"""Numerical (non-rigorous) upper estimate of C_L(kappa) in R3: for pi-periodic G with spectrum in |k| > N0,
G = T_F (L_lam G) for every multiplier F with F(k) = 1/m_k on |k| > N0, so ||G|| <= ||T_F|| ||L G||, and
||T_F||_{C->C} = L^1-norm (normalised) of the kernel.  F = psi/m with a cosine ramp psi on [k_a, N0];
F = psi/cos(b0) + psi (1/m - 1/cos b0); the first part has norm <= (1 + ||(1-psi)^vee||_1)/cos b0 (exact finite
sum), the second is summed with a smooth de la Vallee Poussin taper at |k| ~ Kt (truncation is the only
non-rigorous step)."""
import numpy as np

def m_even(k, lam):
    b0 = np.arcsin(lam)
    return np.cos(b0) + (-1.0) ** (k // 2) * np.sin(k * b0) / (k * lam)

def kernel_L1(c):                      # c[n] = coefficient of e^{i n phi}, n >= 0, even symbol
    n = len(c); M = 1 << int(np.ceil(np.log2(8 * n)))
    a = np.zeros(M // 2 + 1); a[:n] = c
    K = np.fft.irfft(a, M) * M         # sum_n c_n e^{i n phi} with c_{-n} = c_n
    return np.mean(np.abs(K))

def CL_estimate(kap, lam, frac, Kt_mult=400):
    b0 = np.arcsin(lam); N0 = int(np.ceil(kap / lam))
    ka = frac * N0
    Kt = int(Kt_mult / lam)
    nmax = Kt                          # modes k = 2n, n <= nmax (taper reaches 0 at k = 2Kt)
    n = np.arange(nmax + 1); k = 2 * n
    psi = np.where(k <= ka, 0.0, np.where(k > N0, 1.0, 0.5 - 0.5 * np.cos(np.pi * (k - ka) / max(N0 - ka, 1e-9))))
    with np.errstate(divide='ignore', invalid='ignore'):
        mk = np.where(k == 0, 1.0, m_even(np.maximum(k, 1), lam))
    part1 = (1 + kernel_L1(1 - psi[: int(N0 // 2) + 2])) / np.cos(b0)
    taper = np.clip(2 - k / Kt, 0, 1)
    H = np.where(psi > 0, psi * (1 / mk - 1 / np.cos(b0)), 0.0) * taper
    part2 = kernel_L1(H)
    return part1 + part2, part1, part2, N0, np.max(np.abs(np.where(k > N0, 1 / mk, 0)))

if __name__ == "__main__":
    kap = 0.091
    print("kappa = %.3f, kappa^-2 = %.1f, claimed C_L(0.091) <= 4478.3" % (kap, kap ** -2))
    for lam in (np.sin(kap / 16), 0.004, 0.002):
        best = None
        for frac in (0.3, 0.5, 0.7, 0.85):
            tot, p1, p2, N0, mx = CL_estimate(kap, lam, frac)
            print("  lam=%.5f N0=%d ramp from %.2f N0: ||T_F|| ~ %.1f (delta part %.2f, rest %.1f); max_{|k|>N0} 1/|m_k| = %.1f"
                  % (lam, N0, frac, tot, p1, p2, mx), flush=True)
            best = tot if best is None else min(best, tot)
        print("  lam=%.5f: best estimate %.1f = %.1f kappa^-2" % (lam, best, best * kap ** 2), flush=True)
